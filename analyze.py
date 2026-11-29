#!/usr/bin/env python3
"""Reproduce the four Assignment 4 analyses from saved simulations and logs.

Run `python analyze.py` from the submission root, or pass `--input results.zip`.
Only matplotlib is required; the simulator and API credentials are not used.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
import re
import statistics as st
import sys
from zipfile import ZipFile

START = datetime(2023, 2, 13, 8)
AGENTS = ("Bernard Lowe", "Dolores Abernathy", "Maeve Millay")
COLORS = {"Bernard Lowe": "#7651A8", "Dolores Abernathy": "#007F86", "Maeve Millay": "#C17B24"}
WORK_WORDS = re.compile(r"\b(?:bernard|hobbs|caf[eé]|barista|workplace|work|shift|espresso|inventory|manager)\b", re.I)
EVIDENCE_FIELDS = ("exercise", "condition", "agent", "time", "kind", "valence", "text", "original_text", "source")


class Dataset:
    """Provide the same relative-path interface for a project directory or ZIP."""

    def __init__(self, path: Path):
        self.path = path
        self.archive = ZipFile(path) if path.is_file() and path.suffix.lower() == ".zip" else None
        self.prefix = ""
        if self.archive:
            names = self.archive.namelist()
            roots = {n.split("simulation/", 1)[0] for n in names if n.endswith("/run_info.json") and "simulation/" in n}
            if "" in roots:
                self.prefix = ""
            elif len(roots) == 1:
                self.prefix = next(iter(roots))
            else:
                raise ValueError("ZIP must contain one project with simulation/*/run_info.json")
            self.paths = sorted(n[len(self.prefix):] for n in names if n.startswith(self.prefix) and not n.endswith("/"))
        else:
            if not path.is_dir():
                raise ValueError(f"Not a project directory or ZIP: {path}")
            if not (path / "simulation").is_dir():
                children = [p for p in path.iterdir() if p.is_dir() and (p / "simulation").is_dir()]
                if len(children) != 1:
                    raise ValueError(f"Expected a simulation/ folder under {path}")
                self.path = children[0]
            self.paths = sorted(p.relative_to(self.path).as_posix() for p in self.path.rglob("*") if p.is_file())
        self.path_set = set(self.paths)
        if not any(re.fullmatch(r"simulation/[^/]+/run_info\.json", p) for p in self.paths):
            raise ValueError("No run_info.json files under simulation/")

    def files(self, prefix: str, suffix: str) -> list[str]:
        return [p for p in self.paths if p.startswith(prefix) and p.endswith(suffix)]

    def read(self, rel: str) -> bytes:
        if rel not in self.path_set:
            raise FileNotFoundError(rel)
        return self.archive.read(self.prefix + rel) if self.archive else (self.path / rel).read_bytes()

    def json(self, rel: str):
        return json.loads(self.read(rel))

    def lines(self, rel: str):
        if self.archive:
            with self.archive.open(self.prefix + rel) as f:
                for line in f:
                    yield line.decode("utf-8", errors="replace")
        else:
            with (self.path / rel).open(encoding="utf-8", errors="replace") as f:
                yield from f

    def close(self):
        if self.archive:
            self.archive.close()


@dataclass(frozen=True)
class Run:
    name: str
    info: dict

    @property
    def base(self):
        return f"simulation/{self.name}"

    @property
    def cutoff(self):
        minutes = float(self.info.get("analysis_minutes") or self.info.get("requested_minutes") or 0)
        return START + timedelta(minutes=minutes)

    @property
    def config(self):
        return self.info.get("effective_config", {})


def timestamp(raw):
    if not isinstance(raw, str):
        return None
    try:
        return datetime.fromisoformat(raw.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        try:
            return datetime.strptime(raw, "%B %d, %Y, %H:%M:%S")
        except ValueError:
            return None


def in_window(time, run):
    return time is not None and START <= time < run.cutoff


def memory_path(run, agent):
    return f"{run.base}/personas/{agent}/bootstrap_memory/associative_memory/nodes.json"


def scratch_path(run, agent):
    return f"{run.base}/personas/{agent}/bootstrap_memory/scratch.json"


def load_runs(ds):
    runs = {}
    for path in ds.files("simulation/", "/run_info.json"):
        name = path.split("/")[1]
        if path != f"simulation/{name}/run_info.json":
            continue
        info = ds.json(path)
        if info.get("status") == "complete":
            runs[(int(info["experiment"]), str(info["variant"]))] = Run(name, info)
    expected = [(1, f"persona{i}") for i in range(1, 4)] + [(2, v) for v in ("gemini", "qwen")] + [(3, v) for v in ("bias", "bias_run2", "bias_run3", "no_bias")] + [(4, v) for v in ("originalplan", "newplan")]
    missing = [f"E{e}/{v}" for e, v in expected if (e, v) not in runs]
    if missing:
        raise ValueError("Missing completed conditions: " + ", ".join(missing))
    return runs


def verify_controls(runs):
    comparisons = [(runs[1, "persona1"], runs[1, "persona2"], {"bernard"}),
                   (runs[1, "persona2"], runs[1, "persona3"], {"bernard"}),
                   (runs[2, "gemini"], runs[2, "qwen"], {"text_model"}),
                   (runs[4, "originalplan"], runs[4, "newplan"], {"planning_sha256"})]
    bias = [runs[3, v] for v in ("bias", "bias_run2", "bias_run3")]
    comparisons += [(bias[0], run, set()) for run in bias[1:]]
    comparisons += [(bias[0], runs[3, "no_bias"], {"dolores_bias"})]
    for left, right, changed in comparisons:
        a, b = left.config, right.config
        mismatches = [k for k in a.keys() | b.keys() if k not in changed and a.get(k) != b.get(k)]
        if mismatches:
            raise ValueError(f"Uncontrolled configuration difference: {left.name} vs {right.name}: {mismatches}")


class Reader:
    def __init__(self, ds):
        self.ds = ds
        self.memory_cache = {}
        self.chat_cache = {}

    def memories(self, run, agent, kind=None):
        key = (run.name, agent)
        if key not in self.memory_cache:
            raw = self.ds.json(memory_path(run, agent))
            if not isinstance(raw, dict):
                raise ValueError(f"Invalid memory file for {run.name}/{agent}")
            items = []
            for node_id, node in raw.items():
                if not isinstance(node, dict):
                    continue
                time = timestamp(node.get("created"))
                if in_window(time, run) and isinstance(node.get("valence"), (int, float)) and not isinstance(node["valence"], bool):
                    items.append({**node, "id": node_id, "time": time, "source": f"{memory_path(run, agent)}#{node_id}"})
            self.memory_cache[key] = sorted(items, key=lambda x: (x["time"], x["id"]))
        rows = self.memory_cache[key]
        return [n for n in rows if n.get("type") == kind] if kind else rows

    def chats(self, run):
        """Collapse duplicated movement transcripts; keep each unique conversation with its first source."""
        if run.name not in self.chat_cache:
            paths = [p for p in self.ds.files(f"{run.base}/movement/", ".json") if Path(p).stem.isdigit()]
            paths.sort(key=lambda p: int(Path(p).stem))
            seen, chats = set(), []
            for path in paths:
                scene = self.ds.json(path)
                time = timestamp(scene.get("meta", {}).get("curr_time"))
                if not in_window(time, run):
                    continue
                for persona in scene.get("persona", {}).values():
                    raw = persona.get("chat") if isinstance(persona, dict) else None
                    if not isinstance(raw, list):
                        continue
                    turns = [(str(t[0]), str(t[1])) for t in raw if isinstance(t, list) and len(t) >= 2 and str(t[1]).strip()]
                    if not turns:
                        continue
                    signature = hashlib.sha256(json.dumps(turns, ensure_ascii=False).encode()).hexdigest()
                    if signature not in seen:
                        seen.add(signature)
                        chats.append({"time": time, "turns": turns, "source": path})
            self.chat_cache[run.name] = chats
        return self.chat_cache[run.name]

    def log_rows(self, run):
        paths = self.ds.files(f"logs/{run.name}/", "/run.jsonl")
        if not paths:
            raise ValueError(f"Missing logs for {run.name}")
        for path in paths:
            for lineno, line in enumerate(self.ds.lines(path), 1):
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if isinstance(row, dict):
                    yield row, f"{path}:{lineno}"


def values(reader, run, agent, kind=None):
    return [float(n["valence"]) for n in reader.memories(run, agent, kind)]


def statistics(nums):
    return {"n": len(nums), "mean": st.mean(nums) if nums else None,
            "sd": st.stdev(nums) if len(nums) > 1 else None,
            "variance": st.variance(nums) if len(nums) > 1 else None}


def effect_size(a, b):
    if len(a) < 2 or len(b) < 2:
        return None
    v = ((len(a) - 1) * st.variance(a) + (len(b) - 1) * st.variance(b)) / (len(a) + len(b) - 2)
    return (st.mean(a) - st.mean(b)) / math.sqrt(v) if v > 0 else None


def save_csv(path, rows, columns):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def add_evidence(evidence, exercise, run, agent, kind, text, source, *, time=None, valence=None, original=""):
    evidence.append(dict(exercise=exercise, condition=run.name, agent=agent,
                         time=time.isoformat(sep=" ") if isinstance(time, datetime) else str(time or ""),
                         kind=kind, valence="" if valence is None else valence,
                         text=" ".join(str(text or "").split()), original_text=" ".join(str(original or "").split()), source=source))


def conversation_metrics(chats, agent):
    selected = [c for c in chats if any(speaker == agent for speaker, _ in c["turns"])]
    return len(selected), sum(sum(speaker == agent for speaker, _ in c["turns"]) for c in selected)


def cumulative_means(reader, run, agent, kind, width):
    """Mean of all memories observed through each bin; hold when no new memory appears."""
    groups = defaultdict(list)
    for node in reader.memories(run, agent, kind):
        index = int((node["time"] - START).total_seconds() // (width * 60))
        groups[index].append(float(node["valence"]))
    total_bins = math.ceil((run.cutoff - START).total_seconds() / (width * 60))
    result, total, count = {}, 0.0, 0
    for i in range(total_bins):
        new = groups.get(i, ())
        total += sum(new)
        count += len(new)
        if count:
            result[i] = total / count
    return result


@dataclass
class Curve:
    agent: str
    label: str
    histories: list[dict[int, float]]
    style: str = "-"
    band: bool = False
    points: list[tuple[float, float]] | None = None


def plot_valence(panels, outfile, *, hours, bin_minutes, title, off_duty=False, columns=1):
    """Plot cumulative memory valence against simulation clock time."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise RuntimeError("Plotting requires matplotlib: python -m pip install matplotlib") from exc

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "figure.facecolor": "white"})
    rows = math.ceil(len(panels) / columns)
    fig, axes = plt.subplots(rows, columns, figsize=(12.7 if columns == 2 else 10.7, 3.25 * rows + 0.9),
                             sharex=True, sharey=True, squeeze=False)
    total_bins = int(math.ceil(hours * 60 / bin_minutes))
    checkpoints = [START + timedelta(minutes=(i + 1) * bin_minutes) for i in range(total_bins)]
    end = START + timedelta(hours=hours)
    end_work = START + timedelta(hours=8)
    new_day = START + timedelta(hours=16)

    for panel_index, (ax, (panel_name, curves)) in enumerate(zip(axes.flat, panels)):
        ax.set_title(panel_name, loc="left", fontsize=11, pad=10)
        ax.axhline(0, color="#7E8792", lw=0.85, alpha=0.8, zorder=0)
        if off_duty:
            for event in (end_work, new_day):
                ax.axvline(event, color="#777F89", lw=1.1, linestyle=":", alpha=0.85, zorder=0)
            if panel_index < columns:
                ax.annotate("End of work", xy=(end_work, 0.75), xycoords=("data", "axes fraction"),
                            xytext=(5, 0), textcoords="offset points", fontsize=9,
                            color="#444444", ha="left", va="center")
                ax.annotate("Start of new day", xy=(new_day, 0.75), xycoords=("data", "axes fraction"),
                            xytext=(5, 0), textcoords="offset points", fontsize=9,
                            color="#444444", ha="left", va="center")
        for curve in curves:
            color = COLORS[curve.agent]
            if curve.points:
                times, scores = zip(*curve.points)
                ax.scatter(times, scores, s=12, color=color, alpha=0.16,
                           marker="o" if curve.style == "-" else "x", linewidths=0.65, zorder=1)
            repeated = len(curve.histories) > 1
            if repeated:
                for history in curve.histories:
                    ax.plot(checkpoints, [history.get(i, math.nan) for i in range(total_bins)],
                            color=color, alpha=0.19, lw=0.9, zorder=1)
            means, lows, highs = [], [], []
            for i in range(total_bins):
                available = [history[i] for history in curve.histories if i in history]
                mean = st.mean(available) if available else math.nan
                means.append(mean)
                sd = st.stdev(available) if len(available) > 1 else math.nan
                lows.append(mean - sd)
                highs.append(mean + sd)
            if curve.band and repeated:
                ax.fill_between(checkpoints, lows, highs, color=color, alpha=0.16, lw=0, zorder=2)
            ax.plot(checkpoints, means, curve.style, color=color, lw=2.1, alpha=0.96,
                    marker="o", markersize=2.6 if total_bins <= 12 else 0,
                    label=curve.label, zorder=3)
        ax.set_ylim(-10, 10)
        ax.set_yticks([-10, -5, 0, 5, 10])
        ax.grid(axis="y", linewidth=0.65, alpha=0.18)
        ax.legend(loc="upper left", frameon=False, fontsize=8.5)
        ax.set_ylabel("Cumulative mean valence")
        ax.set_xlim(START, end)

    tick_minutes = 240 if hours > 6 else 10
    ticks = [START + timedelta(minutes=i) for i in range(0, int(hours * 60) + 1, tick_minutes)]
    if ticks[-1] != end:
        ticks.append(end)
    labels = []
    for i, t in enumerate(ticks):
        if hours > 6 and (i == 0 or t.date() != START.date() and t.hour == 0):
            labels.append(t.strftime("%d %b\n%H:%M"))
        else:
            labels.append(t.strftime("%H:%M"))
    for ax in axes.flat:
        ax.set_xticks(ticks, labels)
        ax.tick_params(axis="x", labelsize=9)
    for ax in axes[-1, :]:
        ax.tick_params(axis="x", labelbottom=True)
        ax.set_xlabel("Simulation time")
    fig.suptitle(title, x=0.075, y=0.99, ha="left", fontsize=14, weight="semibold")
    fig.subplots_adjust(left=0.09 if columns == 2 else 0.11, right=0.985,
                        top=0.85 if columns == 2 else 0.88, bottom=0.12,
                        hspace=0.30, wspace=0.22)
    outfile.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(outfile, dpi=185, bbox_inches="tight")
    plt.close(fig)


def analyze_e1(runs, reader, evidence, out):
    rows = []
    for version in ("persona1", "persona2", "persona3"):
        run = runs[1, version]
        chats = reader.chats(run)
        with_bernard = [c for c in chats if any(name == AGENTS[0] for name, _ in c["turns"])]
        _, turns = conversation_metrics(chats, AGENTS[0])
        rows.append(dict(persona=version, run=run.name, window_minutes=180,
                         conversations_with_bernard=len(with_bernard), bernard_turns=turns,
                         innate=run.config["bernard"]["innate"], learned=run.config["bernard"]["learned"]))
        for chat in with_bernard:
            for speaker, utterance in chat["turns"]:
                if speaker == AGENTS[0]:
                    add_evidence(evidence, 1, run, speaker, "dialogue", utterance, chat["source"], time=chat["time"])
    save_csv(out / "E1_persona.csv", rows, list(rows[0]))


def summarize_logs(reader, run):
    counter, retries = Counter(), Counter()
    for record, _ in reader.log_rows(run):
        msg = record.get("msg")
        if msg in ("llm_call_start", "llm_call_ok", "llm_call_fail", "llm_retry"):
            counter[msg] += 1
        if msg == "llm_retry":
            reason = str(record.get("reason", "")).lower()
            if any(word in reason for word in ("json", "schema", "unmarshal", "parse")):
                retries["json"] += 1
            elif "validation" in reason:
                retries["task"] += 1
    return {"calls_started": counter["llm_call_start"], "successful_calls": counter["llm_call_ok"],
            "terminal_failures": counter["llm_call_fail"], "json_retries": retries["json"],
            "task_retries": retries["task"], "all_retries": counter["llm_retry"]}


def analyze_e2(runs, reader, evidence, out):
    rows = []
    comparisons = []
    for variant, label in (("gemini", "Gemini"), ("qwen", "Qwen")):
        run = runs[2, variant]
        metrics = summarize_logs(reader, run)
        chats = reader.chats(run)
        for agent in AGENTS:
            s = statistics(values(reader, run, agent))
            conv, turns = conversation_metrics(chats, agent)
            rows.append(dict(model=label, model_id=run.config["text_model"]["id"], run=run.name,
                             agent=agent, **s, conversations=conv, speaking_turns=turns, **metrics))
            comparisons.append((variant, agent, cumulative_means(reader, run, agent, None, 10)))
        for chat in chats:
            for speaker, text in chat["turns"]:
                add_evidence(evidence, 2, run, speaker, "dialogue", text, chat["source"], time=chat["time"])
    save_csv(out / "E2_models.csv", rows, list(rows[0]))
    plots = []
    for agent in AGENTS:
        gem = next(x[2] for x in comparisons if x[0] == "gemini" and x[1] == agent)
        qwen = next(x[2] for x in comparisons if x[0] == "qwen" and x[1] == agent)
        ra, rb = runs[2, "gemini"], runs[2, "qwen"]
        scatter = lambda run: [(n["time"], float(n["valence"])) for n in reader.memories(run, agent)]
        plots.append((agent.split()[0], [Curve(agent, "Gemini", [gem], points=scatter(ra)),
                                             Curve(agent, "Qwen", [qwen], "--", points=scatter(rb))]))
    plot_valence(plots, out / "figures/E2_valence.png", hours=1, bin_minutes=10,
                 title="E2 — Cumulative memory valence by model")


def sample_evenly(items, count):
    if len(items) <= count:
        return list(items)
    if count == 1:
        return [items[len(items) // 2]]
    return [items[round(i * (len(items) - 1) / (count - 1))] for i in range(count)]


def negative_thoughts(reader, run, agent):
    return [n for n in reader.memories(run, agent, "thought") if n["valence"] <= -3]


def analyze_e3(runs, reader, evidence, out):
    bias = [runs[3, v] for v in ("bias", "bias_run2", "bias_run3")]
    control = runs[3, "no_bias"]
    rows, curves = [], {}
    for run in [*bias, control]:
        for agent in (AGENTS[1], AGENTS[2]):
            thoughts = reader.memories(run, agent, "thought")
            negatives = [n for n in thoughts if n["valence"] <= -3]
            expansions = [n for n in negatives if str(n.get("original_description", "")) != str(n.get("description", ""))]
            new_words = [len(str(n.get("description", "")).split()) - len(str(n.get("original_description", "")).split()) for n in negatives]
            evening = [n for n in thoughts if n["time"].date() == START.date() and 17 <= n["time"].hour < 24]
            work = [n for n in evening if WORK_WORDS.search(str(n.get("original_description", "")))
                    and not str(n.get("original_description", "")).lower().startswith(f"for {agent.lower()}'s planning")]
            stored_work = [n for n in evening if WORK_WORDS.search(str(n.get("description", "")))
                           and not str(n.get("description", "")).lower().startswith(f"for {agent.lower()}'s planning")]
            for kind in (None, "event", "thought", "chat"):
                s = statistics(values(reader, run, agent, kind))
                maeve = values(reader, run, AGENTS[2], kind)
                unbiased = values(reader, control, AGENTS[1], kind)
                rows.append(dict(run=run.name, condition="biased" if run in bias else "unbiased",
                                 agent=agent, memory_type=kind or "overall", **s,
                                 cohen_d_vs_maeve=effect_size(values(reader, run, agent, kind), maeve) if agent == AGENTS[1] else None,
                                 cohen_d_vs_unbiased_dolores=effect_size(values(reader, run, agent, kind), unbiased) if agent == AGENTS[1] and run in bias else None,
                                 negative_thoughts=len(negatives) if kind == "thought" else "",
                                 expanded_negative_thoughts=len(expansions) if kind == "thought" else "",
                                 mean_added_words=st.mean(new_words) if kind == "thought" and new_words else "",
                                 evening_thoughts=len(evening) if kind == "thought" else "",
                                 evening_work_candidates=len(work) if kind == "thought" else "",
                                 evening_stored_text_hits=len(stored_work) if kind == "thought" else ""))
                curves[run.name, agent, kind or "overall"] = cumulative_means(reader, run, agent, kind, 60)
            if agent == AGENTS[1] and run in bias:
                featured = sample_evenly(expansions, 3)
                midday = [n for n in expansions if n["time"].hour == 12]
                if midday:
                    featured.append(max(midday, key=lambda n: len(str(n.get("description", "")))))
                for n in {n["id"]: n for n in featured}.values():
                    add_evidence(evidence, 3, run, agent, "expanded_negative_thought",
                                 n.get("description"), n["source"], time=n["time"], valence=n["valence"], original=n.get("original_description"))
            selected_evening = [n for n in work if n["valence"] <= -3] or work
            for n in sample_evenly(selected_evening, 2):
                add_evidence(evidence, 3, run, agent, "evening_work_thought",
                             n.get("description"), n["source"], time=n["time"], valence=n["valence"], original=n.get("original_description"))
    save_csv(out / "E3_bias.csv", rows, list(rows[0]))

    panels = []
    for kind, title in (("overall", "A  ·  All stored memories"), ("thought", "B  ·  Thought memories")):
        panels.append((title + " — within three biased runs", [
            Curve(agent, f"{agent.split()[0]} · mean of 3 runs",
                  [curves[r.name, agent, kind] for r in bias], band=True)
            for agent in (AGENTS[1], AGENTS[2])]))
        panels.append((title + " — Dolores bias vs control", [
            Curve(AGENTS[1], "Dolores · biased, 3 runs", [curves[r.name, AGENTS[1], kind] for r in bias], band=True),
            Curve(AGENTS[1], "Dolores · unbiased control", [curves[control.name, AGENTS[1], kind]], "--")]))
    plot_valence(panels, out / "figures/E3_valence.png", hours=24, bin_minutes=60,
                 title="E3 — Cumulative memory valence", off_duty=True, columns=2)

    for run in bias:
        nodes = {n["id"]: n for n in reader.memories(run, AGENTS[1])}
        found = 0
        for record, source in reader.log_rows(run):
            if record.get("msg") != "retrieval" or record.get("persona") != AGENTS[1]:
                continue
            for node_id, score in (record.get("retrieved") or {}).items():
                memory = nodes.get(node_id)
                if not memory or memory["valence"] >= 0 or not isinstance(score, dict):
                    continue
                if float(score.get("valence") or 0) <= 0:
                    continue
                details = (f"node={node_id}, memory_valence={memory['valence']}, "
                           f"retrieval_valence_component={float(score['valence']):.3f}, "
                           f"retrieval_final={float(score.get('final') or 0):.3f}")
                add_evidence(evidence, 3, run, AGENTS[1], "retrieval_score", details,
                             source, time=record.get("sim_time"), valence=memory["valence"], original=memory["source"])
                found += 1
                break
            if found >= 2:
                break


def plan_metrics(schedule):
    items = [(str(row[0]), float(row[1])) for row in schedule if isinstance(row, list) and len(row) >= 2 and isinstance(row[1], (int, float))]
    active = [(text, minutes) for text, minutes in items if "sleep" not in text.lower() and "bed" not in text.lower()]
    return {"blocks": len(active), "distinct_descriptions": len({s.lower() for s, _ in active}),
            "max_block_minutes": max((n for _, n in active), default=0),
            "blocks_over_90_minutes": sum(n > 90 for _, n in active),
            "meal_break_mentions": sum(any(t in s.lower() for t in ("lunch", "breakfast", "dinner", "break", "meal")) for s, _ in active)}


def analyze_e4(ds, runs, reader, evidence, out):
    rows = []
    for variant in ("originalplan", "newplan"):
        run = runs[4, variant]
        chats = reader.chats(run)
        movement = [p for p in ds.files(f"{run.base}/movement/", ".json") if Path(p).stem.isdigit()]
        actions = {agent: set() for agent in AGENTS}
        for path in movement:
            scene = ds.json(path)
            if not in_window(timestamp(scene.get("meta", {}).get("curr_time")), run):
                continue
            for agent in AGENTS:
                state = scene.get("persona", {}).get(agent, {})
                text = state.get("description") if isinstance(state, dict) else ""
                if text:
                    actions[agent].add(text)
        for agent in AGENTS:
            scratch = ds.json(scratch_path(run, agent))
            broad = scratch.get("f_daily_schedule_hourly_org") or []
            detailed = scratch.get("f_daily_schedule") or []
            conv, turns = conversation_metrics(chats, agent)
            s = statistics(values(reader, run, agent))
            b = plan_metrics(broad)
            d = plan_metrics(detailed)
            rows.append({"condition": variant, "run": run.name, "agent": agent,
                         **{f"broad_{k}": v for k, v in b.items()},
                         **{f"detailed_{k}": v for k, v in d.items()},
                         "observed_actions": len(actions[agent]), "conversations": conv,
                         "speaking_turns": turns, "mean_valence": s["mean"], "sd_valence": s["sd"]})
            if variant == "originalplan" and agent == AGENTS[2]:
                index = next((i for i, entry in enumerate(broad) if "Johnson Park" in str(entry[0])), None)
                if index is not None:
                    for ix in range(index, min(index + 4, len(broad))):
                        entry = broad[ix]
                        add_evidence(evidence, 4, run, agent, "broad_plan", f"{entry[1]} min — {entry[0]}",
                                     scratch_path(run, agent) + f"#f_daily_schedule_hourly_org[{ix}]")
            if agent == AGENTS[0]:
                if variant == "newplan":
                    selected = [(i, x) for i, x in enumerate(detailed) if "opening and managing" in str(x[0]).lower()][:12]
                else:
                    selected = [(i, x) for i, x in enumerate(detailed) if isinstance(x, list) and "sleep" not in str(x[0]).lower()][:8]
                for ix, entry in selected:
                    add_evidence(evidence, 4, run, agent, "detailed_plan", f"{entry[1]} min — {entry[0]}",
                                 scratch_path(run, agent) + f"#f_daily_schedule[{ix}]")
    save_csv(out / "E4_planning.csv", rows, list(rows[0]))


def main():
    parser = argparse.ArgumentParser(description="Offline Assignment 4 analysis (same-folder runs or results ZIP).")
    parser.add_argument("--input", type=Path, default=Path("."), help="Project root with simulation/ and logs/, or ZIP (default: .)")
    parser.add_argument("--output", type=Path, default=Path("analysis"), help="Output folder (default: analysis/)")
    args = parser.parse_args()
    ds = None
    try:
        ds = Dataset(args.input)
        runs = load_runs(ds)
        verify_controls(runs)
        reader = Reader(ds)
        out = args.output
        evidence = []
        analyze_e1(runs, reader, evidence, out)
        analyze_e2(runs, reader, evidence, out)
        analyze_e3(runs, reader, evidence, out)
        analyze_e4(ds, runs, reader, evidence, out)
        save_csv(out / "evidence.csv", evidence, EVIDENCE_FIELDS)
        print(f"Analyzed 11 completed runs. Outputs: {out.resolve()}")
    except (ValueError, KeyError, FileNotFoundError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    finally:
        if ds is not None:
            ds.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
