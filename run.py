#!/usr/bin/env python3
"""Assignment 4 experiment runner: flat, self-describing simulation folders.

Usage: python run.py --exp {1,2,3,4} --stop_at MINUTES [--full]
Place beside experiments.yaml, go.mod and simulation/base_cafe_spiral/.
Does not alter the pristine baseline or the repository's Go sources.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

try:
    import yaml
    from dotenv import dotenv_values
except ImportError as exc:
    raise SystemExit("Install dependencies: python -m pip install PyYAML python-dotenv") from exc

ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "experiments.yaml"
BASELINE = ROOT / "simulation" / "base_cafe_spiral"
PROMPT_REL = Path("simulation_server/llm/openai/v5/task_decomp_v3/prompt.txt")
CLOCK_FORMAT = "%B %d, %Y, %H:%M:%S"
DATE_FORMAT = "%B %d, %Y"
PERSONAS = ("Bernard Lowe", "Dolores Abernathy", "Maeve Millay")
POLL_SECONDS = 0.5
LOG = logging.getLogger("a4.runner")
SAFE_NAME = re.compile(r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$")


class RunnerError(RuntimeError):
    """Configuration, build, or execution failed; retains diagnostic output."""


@dataclass(frozen=True)
class Condition:
    exp: int
    variant: str
    persona: str
    model: str
    model_slug: str
    embedding: str
    bias: str
    planning: str
    effective: dict[str, Any]
    fingerprint: str

    def label(self, stop_at: float) -> str:
        """Examples: E1_persona1_gemini_90min, E2_gptoss_90min."""
        minutes = (str(int(stop_at)) if float(stop_at).is_integer()
                   else f"{stop_at:g}".replace(".", "p"))
        pieces = [f"E{self.exp}", self.variant]
        if self.exp != 2:
            pieces.append(self.model_slug)
        return "_".join(pieces + [f"{minutes}min"])


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise RunnerError(f"Not a JSON object: {path}")
    return value


def write_json_atomic(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def sha256_tree(path: Path, root: Path | None = None) -> str:
    if not path.is_dir():
        raise RunnerError(f"Missing directory: {path}")
    root = root or path
    digest = hashlib.sha256()
    for item in sorted(p for p in path.rglob("*") if p.is_file()):
        digest.update(item.relative_to(root).as_posix().encode())
        digest.update(b"\0")
        digest.update(item.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def source_hash() -> str:
    digest = hashlib.sha256(sha256_tree(ROOT / "simulation_server").encode())
    for name in ("go.mod", "go.sum"):
        item = ROOT / name
        if not item.is_file():
            raise RunnerError(f"Missing Go module file: {item}")
        digest.update(name.encode() + b"\0" + item.read_bytes())
    return digest.hexdigest()


def load_config() -> dict[str, Any]:
    if not CONFIG_PATH.is_file():
        raise RunnerError(f"Missing {CONFIG_PATH}")
    data = yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise RunnerError("experiments.yaml must contain a YAML mapping")
    for field in ("defaults", "models", "embeddings", "personas", "biases", "planning", "experiments"):
        if not isinstance(data.get(field), dict):
            raise RunnerError(f"Missing or invalid YAML mapping: {field}")
    if not (ROOT / PROMPT_REL).is_file():
        raise RunnerError(f"Missing prompt: {ROOT / PROMPT_REL}")
    if not BASELINE.is_dir():
        raise RunnerError(f"Missing pristine simulation: {BASELINE}")
    return data


def starting_time() -> datetime:
    meta = read_json(BASELINE / "reverie" / "meta.json")
    current = datetime.strptime(meta["curr_time"], CLOCK_FORMAT)
    if meta.get("step") != 0 or current.hour != 0 or current.minute != 0:
        raise RunnerError("base_cafe_spiral is not pristine (must start at step 0, midnight)")
    day = datetime.strptime(meta["start_date"], DATE_FORMAT)
    if current.date() != day.date():
        raise RunnerError("Baseline start_date and curr_time disagree")
    for name in PERSONAS:
        if not (BASELINE / "personas" / name / "bootstrap_memory" / "scratch.json").is_file():
            raise RunnerError(f"Baseline persona missing: {name}")
    return day.replace(hour=8)


def prompt_text(cfg: dict[str, Any], label: str) -> str:
    original = (ROOT / PROMPT_REL).read_text(encoding="utf-8")
    spec = cfg["planning"].get(label)
    if not isinstance(spec, dict) or not isinstance(spec.get("rules"), list):
        raise RunnerError(f"Planning {label!r} must define a rules list")
    rules = spec["rules"]
    if label == "original":
        if rules:
            raise RunnerError("The original planning prompt may not contain additional rules")
        return original
    if not 3 <= len(rules) <= 5:
        raise RunnerError(f"Planning {label!r} needs 3–5 rules (course guide Ex4)")
    cleaned = []
    for rule in rules:
        if (not isinstance(rule, str) or not rule.strip() or "\n" in rule or
                "{{" in rule or "}}" in rule):
            raise RunnerError("Planning rules must be single-line text without Go-template expressions")
        cleaned.append(rule.strip())
    marker = "### OUTPUT FORMAT"
    if original.count(marker) != 1:
        raise RunnerError("Unexpected Go prompt layout; cannot safely insert planning rules")
    inserted = "**Additional plan-quality rules:**\n" + "\n".join(
        f"{i}.  {rule}" for i, rule in enumerate(cleaned, start=7)
    ) + "\n\n"
    return original.replace(marker, inserted + marker, 1)


def conditions_for_experiment(cfg: dict[str, Any], exp: int) -> list[Condition]:
    data = cfg["experiments"].get(exp, cfg["experiments"].get(str(exp)))
    if not isinstance(data, dict) or not isinstance(data.get("variants"), dict):
        raise RunnerError(f"Exercise {exp} must have a variants mapping")
    base_hash = sha256_tree(BASELINE)
    maze_hash = sha256_tree(ROOT / "maze")
    code_hash = source_hash()
    result = []
    for variant, overrides in data["variants"].items():
        if not isinstance(variant, str) or not SAFE_NAME.fullmatch(variant):
            raise RunnerError(f"Invalid variant label {variant!r}; use lower-case words/numbers/underscores")
        if not isinstance(overrides, dict):
            raise RunnerError(f"Overrides for {variant} must be a mapping")
        allowed = {"bernard_persona", "model", "embedding", "dolores_bias", "planning"}
        if set(overrides) - allowed:
            raise RunnerError(f"Unsupported override keys in {variant}: {set(overrides) - allowed}")
        if exp == 1:
            persona = overrides.get("bernard_persona")
        else:
            if "bernard_persona" in overrides:
                raise RunnerError(f"E{exp} uses selected_bernard_persona; do not override per variant")
            persona = cfg.get("selected_bernard_persona")
            if not persona:
                raise RunnerError("Set selected_bernard_persona: p1/p2/p3 after reviewing Exercise 1")
        if not isinstance(persona, str) or persona not in cfg["personas"]:
            raise RunnerError(f"Invalid Bernard persona {persona!r}")
        persona_spec = cfg["personas"][persona]
        if (not isinstance(persona_spec, dict) or
            any(not isinstance(persona_spec.get(k), str) for k in ("innate", "learned"))):
            raise RunnerError(f"Persona {persona} needs 'innate' and 'learned' strings")
        setting = {**cfg["defaults"], **overrides}
        model, embed = setting.get("model"), setting.get("embedding")
        bias, planning = setting.get("dolores_bias"), setting.get("planning")
        for section, alias in (("models", model), ("embeddings", embed),
                               ("biases", bias), ("planning", planning)):
            if not isinstance(alias, str) or alias not in cfg[section]:
                raise RunnerError(f"Invalid {section} selection: {alias!r}")
        model_spec, embed_spec = cfg["models"][model], cfg["embeddings"][embed]
        for section, spec in (("models", model_spec), ("embeddings", embed_spec)):
            if not isinstance(spec, dict) or any(
                not isinstance(spec.get(k), str) or not spec[k].strip()
                for k in ("id", "url", "key_env")
            ):
                raise RunnerError(f"{section} entry needs nonempty id/url/key_env")
        slug = model_spec.get("slug")
        if not isinstance(slug, str) or not SAFE_NAME.fullmatch(slug):
            raise RunnerError(f"Model {model} needs a safe slug such as gemini or qwen")
        if exp == 2 and variant != slug:
            raise RunnerError(f"Exercise 2 variant name must equal model slug {slug!r}, not {variant!r}")
        bias_values = cfg["biases"][bias]
        required_bias = {"valence_w", "negativity_bias", "asymetric_encoding"}
        if not isinstance(bias_values, dict) or set(bias_values) != required_bias:
            raise RunnerError(f"Bias {bias}: expected fields {sorted(required_bias)}")
        if (type(bias_values["asymetric_encoding"]) is not bool or
            any(type(bias_values[k]) not in (int, float) or not math.isfinite(bias_values[k])
                for k in ("valence_w", "negativity_bias"))):
            raise RunnerError(f"Invalid values for memory bias {bias}")
        prompt = prompt_text(cfg, planning)
        effective = {
            "bernard": {k: persona_spec[k] for k in ("innate", "learned")},
            "text_model": {k: model_spec[k] for k in ("id", "url")},
            "embedding_model": {k: embed_spec[k] for k in ("id", "url")},
            "dolores_bias": dict(bias_values),
            "planning_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
            "baseline_sha256": base_hash, "maze_sha256": maze_hash,
            "go_source_sha256": code_hash,
        }
        fingerprint = hashlib.sha256(json.dumps(effective, sort_keys=True).encode()).hexdigest()
        result.append(Condition(exp, variant, persona, model, slug, embed, bias,
                                planning, effective, fingerprint))
    if not result:
        raise RunnerError(f"Exercise {exp} has no variants")
    labels = [c.variant if exp != 2 else c.model_slug for c in result]
    if len(set(labels)) != len(labels):
        raise RunnerError(f"Exercise {exp} has duplicate output labels")
    return result


def simulation_folder(name: str) -> Path:
    return ROOT / "simulation" / name


def log_folder(name: str) -> Path:
    return ROOT / "logs" / name


def backup_folder(name: str) -> Path:
    return ROOT / "backups" / name


def unique_name(stem: str) -> str:
    """Only add _re02, _re03, ... if a folder of this name already exists."""
    n = 1
    while True:
        name = stem if n == 1 else f"{stem}_re{n:02}"
        if not any(folder(name).exists() for folder in (simulation_folder, log_folder, backup_folder)):
            return name
        n += 1


def clock_minutes(sim: Path, start: datetime) -> float | None:
    try:
        curr = datetime.strptime(read_json(sim / "reverie" / "meta.json")["curr_time"], CLOCK_FORMAT)
    except (OSError, KeyError, ValueError, TypeError, json.JSONDecodeError):
        return None
    return (curr - start).total_seconds() / 60.0


def check_artifacts(name: str, start: datetime) -> float | None:
    """Require a readable completed checkpoint and structured Go log."""
    sim = simulation_folder(name)
    try:
        meta = read_json(sim / "reverie" / "meta.json")
        step = meta["step"]
        if type(step) is not int or step < 1:
            return None
        read_json(sim / "environment" / f"{step}.json")
        movement = read_json(sim / "movement" / f"{step - 1}.json")
        if not isinstance(movement.get("persona"), dict):
            return None
        for person in PERSONAS:
            root = sim / "personas" / person / "bootstrap_memory"
            read_json(root / "scratch.json")
            read_json(root / "associative_memory" / "nodes.json")
            read_json(root / "associative_memory" / "embeddings.json")
        if not any(f.stat().st_size > 0 for f in log_folder(name).glob("*/run.jsonl")):
            return None
        return clock_minutes(sim, start)
    except (OSError, KeyError, ValueError, TypeError, json.JSONDecodeError):
        return None


def existing_completed(cond: Condition, start: datetime) -> list[tuple[str, float, dict[str, Any]]]:
    """Only trust runs previously produced by this runner; do not infer legacy metadata."""
    entries = []
    for candidate in sorted((ROOT / "simulation").glob("E[1-4]_*")):
        if not candidate.is_dir():
            continue
        name = candidate.name
        try:
            info = read_json(candidate / "run_info.json")
            if info.get("status") != "complete" or info.get("fingerprint") != cond.fingerprint:
                continue
            actual = check_artifacts(name, start)
            if actual is None:
                continue
            entries.append((name, actual, info))
        except (OSError, ValueError, RunnerError, json.JSONDecodeError):
            continue
    return entries


def reusable_run(cond: Condition, stop_at: float, start: datetime) -> tuple[str, float, bool] | None:
    """Prefer completed same-experiment runs, otherwise compatible Exercise 1."""
    eligible = []
    stem = cond.label(stop_at)
    for name, duration, info in existing_completed(cond, start):
        source_exp = info.get("experiment")
        if source_exp != cond.exp and not (cond.exp in (2, 4) and source_exp == 1):
            continue
        if duration + 1e-6 >= stop_at:
            exact_condition = (source_exp == cond.exp)
            already_named = name == stem or name.startswith(stem + "_re")
            priority = (0 if exact_condition and already_named else
                        1 if exact_condition else 2)
            eligible.append((priority, duration, name, exact_condition and already_named))
        else:
            LOG.warning("Existing %s lasted %.2f min; %s needs %.2f. Cannot reuse it.",
                        name, duration, stem, stop_at)
    if not eligible:
        return None
    _, duration, source, skip = min(eligible)
    if duration > stop_at + 1 / 60:
        LOG.warning("Source %s lasted %.2f min; requested %.2f min. "
                    "Copy retains full state; analysis MUST filter to the requested time window.",
                    source, duration, stop_at)
    return source, duration, skip


def snapshot(cond: Condition, stop_at: float, name: str) -> dict[str, Any]:
    return {
        "name": name, "experiment": cond.exp, "variant": cond.variant,
        "bernard_persona": cond.persona, "model": cond.model,
        "model_slug": cond.model_slug, "embedding": cond.embedding,
        "dolores_bias": cond.bias, "planning": cond.planning,
        "requested_minutes": stop_at, "fingerprint": cond.fingerprint,
        "effective_config": cond.effective,
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }


def copy_reused(cond: Condition, source: str, actual: float, stop_at: float, dest: str) -> None:
    LOG.info("REUSE: %s -> %s (no API requests)", source, dest)
    shutil.copytree(simulation_folder(source), simulation_folder(dest))
    try:
        shutil.copytree(log_folder(source), log_folder(dest))
        info = snapshot(cond, stop_at, dest)
        info.update({
            "status": "complete", "mode": "reused", "source": source,
            "source_actual_minutes": actual, "actual_minutes": actual,
            "analysis_minutes": stop_at,
            "duration_warning": actual > stop_at + 1 / 60,
        })
        write_json_atomic(simulation_folder(dest) / "run_info.json", info)
    except Exception:
        shutil.rmtree(simulation_folder(dest), ignore_errors=True)
        shutil.rmtree(log_folder(dest), ignore_errors=True)
        raise


def export_prompt(cfg: dict[str, Any], cond: Condition) -> None:
    if cond.exp == 4:
        dst = ROOT / "prompts" / f"task_decomp_v3_{cond.planning}.txt"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(prompt_text(cfg, cond.planning), encoding="utf-8")


def build_binary(cfg: dict[str, Any], cond: Condition) -> Path:
    """Use a disposable Go source copy to keep the repository prompt pristine."""
    prompt = prompt_text(cfg, cond.planning)
    digest = hashlib.sha256((cond.effective["go_source_sha256"] + prompt).encode()).hexdigest()[:12]
    suffix = ".exe" if os.name == "nt" else ""
    output = ROOT / "builds" / f"simulation_{cond.planning}_{digest}{suffix}"
    if output.is_file() and output.stat().st_size > 0:
        return output
    output.parent.mkdir(parents=True, exist_ok=True)
    LOG.info("Building Go binary for plan %s (first use only)", cond.planning)
    with tempfile.TemporaryDirectory(prefix="a4_build_") as temp:
        tempdir = Path(temp)
        shutil.copytree(ROOT / "simulation_server", tempdir / "simulation_server")
        for name in ("go.mod", "go.sum"):
            shutil.copy2(ROOT / name, tempdir / name)
        relative = PROMPT_REL.relative_to("simulation_server")
        (tempdir / "simulation_server" / relative).write_text(prompt, encoding="utf-8")
        target = output.with_name(output.name + f".{os.getpid()}.part")
        try:
            process = subprocess.run(
                ["go", "build", "-o", str(target), "./simulation_server"],
                cwd=tempdir, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, errors="replace", check=False,
            )
            if process.returncode:
                raise RunnerError("Go compilation failed; check Go >= 1.24.3 and module downloads:\n"
                                  + process.stdout[-4000:])
            target.replace(output)
        except FileNotFoundError as exc:
            raise RunnerError("Go executable not found (requires Go >= 1.24.3)") from exc
        finally:
            target.unlink(missing_ok=True)
    return output


def process_env(cfg: dict[str, Any], cond: Condition, name: str) -> dict[str, str]:
    env = dict(os.environ)
    dotenv_path = ROOT / ".env"
    if dotenv_path.exists():
        for key, value in dotenv_values(dotenv_path).items():
            if value is not None:
                env.setdefault(key, value)
    text_model, embedding = cfg["models"][cond.model], cfg["embeddings"][cond.embedding]
    for key in (text_model["key_env"], embedding["key_env"]):
        if not env.get(key, "").strip():
            raise RunnerError(f"Missing API key variable {key}; configure .env or your shell")
    env.update({
        "SIMULATION_DIR": str(ROOT / "simulation"), "SIMULATION_NAME": name,
        "MAZE_DIR": str(ROOT / "maze"),
        "SIMULATION_MAZE": read_json(BASELINE / "reverie/meta.json")["maze_name"],
        "LOG_DIR": str(ROOT / "logs"), "BACKUP_DIR": str(ROOT / "backups"),
        "TEXT_MODEL_URL": text_model["url"], "TEXT_MODEL_LLM": text_model["id"],
        "TEXT_MODEL_KEY": env[text_model["key_env"]],
        "EMBEDDING_URL": embedding["url"], "EMBEDDING_MODEL": embedding["id"],
        "EMBEDDING_KEY": env[embedding["key_env"]],
        "LOG_TO_FILE": "true", "LOG_LEVEL": "INFO",
        "LOG_LEVEL_FILE": "DEBUG" if cond.exp == 3 else "INFO",
        "BACKUP_INTERVAL": "0",
    })
    return env


def prepare_simulation(cond: Condition, stop_at: float, name: str, baseline_bias: dict[str, Any]) -> None:
    sim = simulation_folder(name)
    shutil.copytree(BASELINE, sim)
    try:
        for person in ("Dolores Abernathy", "Maeve Millay"):
            original = read_json(BASELINE / "personas" / person / "bootstrap_memory/scratch.json")
            if any(original.get(k) != v for k, v in baseline_bias.items()):
                raise RunnerError(f"Pristine {person} bias differs from YAML baseline")
        bernard_file = sim / "personas/Bernard Lowe/bootstrap_memory/scratch.json"
        dolores_file = sim / "personas/Dolores Abernathy/bootstrap_memory/scratch.json"
        bernard, dolores = read_json(bernard_file), read_json(dolores_file)
        bernard.update(cond.effective["bernard"])
        dolores.update(cond.effective["dolores_bias"])
        write_json_atomic(bernard_file, bernard)
        write_json_atomic(dolores_file, dolores)
        info = snapshot(cond, stop_at, name)
        info.update({"status": "prepared", "mode": "executed"})
        write_json_atomic(sim / "run_info.json", info)
    except Exception:
        shutil.rmtree(sim, ignore_errors=True)
        raise


class LLMLogMonitor:
    """Tail new JSONL bytes; abort a stream of API failures before quota is wasted."""

    def __init__(self) -> None:
        self._offset: dict[Path, int] = {}
        self._partial: dict[Path, bytes] = {}
        self.successes = 0
        self.failures = 0
        self.retries = 0
        self.consecutive_failures = 0
        self.fatal_error = False

    def poll(self, logs_dir: Path) -> None:
        for filename in sorted(logs_dir.glob("*/run.jsonl")):
            position = self._offset.get(filename, 0)
            with filename.open("rb") as stream:
                stream.seek(position)
                new = stream.read()
                self._offset[filename] = stream.tell()
            if not new:
                continue
            parts = (self._partial.get(filename, b"") + new).split(b"\n")
            self._partial[filename] = parts.pop()
            for line in parts:
                try:
                    event = json.loads(line)
                except (ValueError, TypeError):
                    continue
                msg = event.get("msg") if isinstance(event, dict) else None
                if msg == "llm_call_ok":
                    self.successes += 1
                    self.consecutive_failures = 0
                elif msg == "llm_call_fail":
                    self.failures += 1
                    self.consecutive_failures += 1
                    reason = str(event.get("err", "")).lower()
                    if ("402" in reason and "payment" in reason or
                            "401" in reason and ("unauthorized" in reason or "invalid api" in reason)):
                        self.fatal_error = True
                elif msg == "llm_retry":
                    self.retries += 1

    def summary(self) -> dict[str, int]:
        return {"llm_call_ok": self.successes, "llm_call_fail": self.failures,
                "llm_retry": self.retries}


def interrupt_process(proc: subprocess.Popen[Any]) -> None:
    if proc.poll() is not None:
        return
    if os.name == "nt":
        proc.terminate()
    else:
        proc.send_signal(signal.SIGINT)
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait(timeout=10)


def execute_simulation(binary: Path, env: dict[str, str], name: str, stop_at: float,
                       start: datetime, stall_timeout: float,
                       max_consecutive_llm_failures: int) -> tuple[float, dict[str, int]]:
    """Stop at a persisted checkpoint or abort stalled/failed LLM runs."""
    sim, logs = simulation_folder(name), log_folder(name)
    logs.mkdir(parents=True, exist_ok=False)
    metadata_file = sim / "run_info.json"
    info = read_json(metadata_file)
    info.update({"status": "running", "started_at": datetime.now().astimezone().isoformat(timespec="seconds")})
    write_json_atomic(metadata_file, info)
    health = LLMLogMonitor()
    last_step = read_json(sim / "reverie/meta.json")["step"]
    last_progress = time.monotonic()
    stopped_at_target = False
    proc: subprocess.Popen[Any] | None = None
    with (logs / "runner_console.log").open("w", encoding="utf-8") as console:
        try:
            proc = subprocess.Popen([str(binary)], cwd=ROOT, env=env,
                                    stdout=console, stderr=subprocess.STDOUT)
            LOG.info("START %s (pid=%d); target 08:00 + %.1f min", name, proc.pid, stop_at)
            last_reported = -1
            while True:
                health.poll(logs)
                if health.fatal_error:
                    raise RunnerError("Provider returned a permanent payment/authentication error (401/402)")
                if health.consecutive_failures >= max_consecutive_llm_failures:
                    raise RunnerError(f"{health.consecutive_failures} consecutive failed LLM calls; aborting run")
                clock = clock_minutes(sim, start)
                try:
                    step = read_json(sim / "reverie/meta.json")["step"]
                    if isinstance(step, int) and step > last_step:
                        last_step, last_progress = step, time.monotonic()
                except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError):
                    pass
                if clock is not None and clock >= stop_at - 1e-6:
                    stopped_at_target = True
                    interrupt_process(proc)
                    break
                if proc.poll() is not None:
                    break
                if time.monotonic() - last_progress > stall_timeout:
                    raise RunnerError(f"No completed step for {stall_timeout / 60:g} wall-clock minutes")
                if clock is not None and clock >= 0 and int(clock // 10) > last_reported:
                    last_reported = int(clock // 10)
                    LOG.info("%s: %.1f simulated minutes after 08:00", name, clock)
                time.sleep(POLL_SECONDS)
        except KeyboardInterrupt:
            if proc is not None:
                interrupt_process(proc)
            info.update({"status": "interrupted", "reason": "user pressed Ctrl+C"})
            write_json_atomic(metadata_file, info)
            raise
        except Exception:
            if proc is not None:
                interrupt_process(proc)
            raise
    health.poll(logs)
    if health.fatal_error or health.consecutive_failures >= max_consecutive_llm_failures:
        raise RunnerError("Provider failure threshold reached in final Go log")
    actual = check_artifacts(name, start)
    if actual is None:
        raise RunnerError(f"Incomplete/corrupt saved checkpoint or missing run.jsonl; inspect logs/{name}")
    if actual + 1e-6 < stop_at:
        raise RunnerError(f"Simulation stopped early at {actual:.2f} min, target {stop_at:.2f}")
    if not stopped_at_target and proc is not None and proc.returncode not in (0, None):
        raise RunnerError(f"Go server ended unexpectedly (exit code {proc.returncode})")
    if actual > stop_at + 1 / 60:
        LOG.warning("Overshot %s by %.2f simulated minutes; filter analysis to desired window",
                    name, actual - stop_at)
    return actual, health.summary()


def run_condition(cfg: dict[str, Any], cond: Condition, stop_at: float, full: bool,
                  start: datetime) -> str:
    export_prompt(cfg, cond)
    stem = cond.label(stop_at)
    if not full:
        reuse = reusable_run(cond, stop_at, start)
        if reuse:
            source, actual, same_condition_named = reuse
            if same_condition_named:
                LOG.info("SKIP %s: completed matching run exists (%.2f min)", source, actual)
                return source
            name = unique_name(stem)
            copy_reused(cond, source, actual, stop_at, name)
            return name

    environment = process_env(cfg, cond, "placeholder")
    executable = build_binary(cfg, cond)
    name = unique_name(stem)
    environment["SIMULATION_NAME"] = name
    prepare_simulation(cond, stop_at, name, cfg["biases"]["baseline"])
    try:
        runtime = cfg.get("runtime", {})
        if not isinstance(runtime, dict):
            raise RunnerError("runtime must be a mapping")
        stall_timeout = runtime.get("stall_timeout_seconds", 1800)
        threshold = runtime.get("max_consecutive_llm_failures", 8)
        if type(stall_timeout) not in (int, float) or not math.isfinite(stall_timeout) or stall_timeout <= 0:
            raise RunnerError("runtime.stall_timeout_seconds must be positive")
        if type(threshold) is not int or threshold < 1:
            raise RunnerError("runtime.max_consecutive_llm_failures must be a positive integer")
        actual, health = execute_simulation(executable, environment, name, stop_at,
                                            start, stall_timeout, threshold)
        info = read_json(simulation_folder(name) / "run_info.json")
        info.update({
            "status": "complete", "actual_minutes": actual, "analysis_minutes": stop_at,
            "llm_health": health,
            "completed_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        })
        write_json_atomic(simulation_folder(name) / "run_info.json", info)
        LOG.info("COMPLETE %s (%.2f simulated minutes)", name, actual)
        return name
    except KeyboardInterrupt:
        LOG.warning("Interrupted %s; partially saved state/logs retained", name)
        raise
    except Exception as exc:
        info_path = simulation_folder(name) / "run_info.json"
        if info_path.exists():
            info = read_json(info_path)
            info.update({"status": "failed", "reason": str(exc)})
            write_json_atomic(info_path, info)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description="Run A4 simulations in flat, descriptive directories")
    parser.add_argument("--exp", required=True, type=int, choices=(1, 2, 3, 4), help="Exercise number")
    parser.add_argument("--stop_at", required=True, type=float,
                        help="Simulated minutes after 08:00; e.g. 90 targets 09:30")
    parser.add_argument("--full", action="store_true", help="Force fresh runs; disable reuse")
    args = parser.parse_args()
    if not math.isfinite(args.stop_at) or not 0 < args.stop_at <= 2160:
        parser.error("--stop_at must be a finite number in (0, 2160]")
    logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
    try:
        cfg = load_config()
        start = starting_time()
        conditions = conditions_for_experiment(cfg, args.exp)
        LOG.info("Exercise %d: %d condition(s), stop at 08:00 + %g min, full=%s",
                 args.exp, len(conditions), args.stop_at, args.full)
        if args.stop_at < 30:
            LOG.warning("Less than 30 simulated minutes is a smoke test, not an assignment-complete run")
        if args.exp == 3 and args.stop_at < 240:
            LOG.warning("Exercise 3: running 4–6 hours is recommended to observe longer-term effects")
        for cond in conditions:
            run_condition(cfg, cond, args.stop_at, args.full, start)
        LOG.info("Done. Simulation state and execution logs are in flat folders under simulation/ and logs/.")
        return 0
    except RunnerError as exc:
        LOG.error("%s", exc)
        return 1
    except KeyboardInterrupt:
        LOG.warning("Runner interrupted")
        return 130
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, yaml.YAMLError) as exc:
        LOG.error("Configuration/file error: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
