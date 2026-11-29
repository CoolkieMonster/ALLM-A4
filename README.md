# Case Study 4 — Simulation Experiments and Analysis

The main deliverable is [`course/answer_template.md`](course/answer_template.md). This package contains the experiment configuration, runner, analysis script, task-decomposition prompts, and reproduced statistics/figures. The large `simulation/` and `logs/` directories are distributed separately and **have not been modified**. When applying the update to an older project, **replace** the old `analysis/` directory rather than merging old generated reports into it; keep `simulation/` and `logs/` untouched.

## Project layout

```text
project/
├── README.md
├── run.py
├── experiments.yaml
├── analyze.py
├── course/answer_template.md
├── prompts/task_decomp_v3_original.txt
├── prompts/task_decomp_v3_improved.txt
├── analysis/
│   ├── E1_persona.csv
│   ├── E2_models.csv
│   ├── E3_bias.csv
│   ├── E4_planning.csv
│   ├── evidence.csv
│   └── figures/{E2_valence.png,E3_valence.png}
├── simulation/                 # 11 complete run folders (existing raw results)
└── logs/                       # matching original execution logs
```

## Reproduce the analysis

Requires **Python 3.10+** and `matplotlib`. All other analysis dependencies use Python's standard library.

```bash
python -m pip install matplotlib
python analyze.py
```

Run those commands **from the project root**, with the original `simulation/` and `logs/` folders next to `analyze.py`. No Go installation, `.env`, API keys or model server is needed. The script discovers all 11 completed runs from `simulation/*/run_info.json`, checks controlled configuration settings, and regenerates the seven files in `analysis/`.

You can also analyze the raw ZIP without extracting it:

```bash
python analyze.py --input E1-4_output.zip
```

Use `--output path/to/folder` to direct regenerated artifacts elsewhere. Results are filtered to the common observation windows: E1 180 min, E2/E4 60 min, E3 1,440 min after 08:00. Saved overshoot is excluded from the analysis.

## What the outputs measure

| Output | Contents |
|---|---|
| `E1_persona.csv` | Bernard's three exact persona texts, distinct conversation counts and his speaking turns |
| `E2_models.csv` | Per-agent valence mean/SD/variance, dialogue counts and actual JSON-retry/log statistics |
| `E3_bias.csv` | Per-run/per-agent overall/event/thought/chat valence, Cohen's d, encoding expansion and evening-work screening |
| `E4_planning.csv` | Broad and detailed schedule-block measures, observed activities, interactions and valence |
| `evidence.csv` | Selected verbatim utterances, thoughts, retrieval-score examples and plan entries with traceable file paths |
| `figures/E2_valence.png` | Shared valence format; agent colors; Gemini solid/Qwen dashed; faint individual scores |
| `figures/E3_valence.png` | Same axes/colors, 3 biased-run averages, faint individual curves and ±1 run-level SD bands |

**Excerpt extraction:** Movement files repeatedly save the same chat transcript as agents move. The analyzer normalizes nonempty speaker/utterance pairs, hashes the complete ordered transcript and keeps the first occurrence of each exact transcript within the analysis window. It exports Bernard's turns from E1 and all observed E2 conversations, **without assigning a machine-generated hostility score**. For E3, it selects a few negative expanded thoughts, evening work-related candidates and logged retrieval-score examples; it selects representative E4 plan entries. Quotes in the answer sheet were manually inspected in their original context. The evidence CSV is an index, not an additional narrative report.

**Valence method:** Each plotted point first averages scored memory nodes **within one run and time bin**. E2 uses 10-minute bins and E3 uses hourly bins. E3's thick lines then average corresponding run-level bins across the three biased histories; the shading is ±1 SD of the available run-level means (at least two), not a 95% confidence interval. There is no interpolation across empty bins. Valence is model-assigned, and Cohen's d uses the pooled within-run SD of the two memory distributions.

**Evening-work screen:** Counts use original (pre-encoding) thought descriptions from 17:00–23:59, searching for workplace terms. They identify candidate references, not verified involuntary intrusions. The additional stored-text count in `E3_bias.csv` reveals the influence of sensory expansion on keyword matches.

## Saved experimental conditions

| Exercise | Conditions | Duration per condition |
|---|---|---:|
| E1 | P1 adjectives; P2 behavioral prose; P3 example dialogue | 180 min |
| E2 | Gemini 3.1 Flash-Lite; Qwen 3.5 9B (locally hosted) | 60 min |
| E3 | Three independently initialized biased histories; one unbiased Dolores control | 1,440 min |
| E4 | Original task decomposition; four new rules | 60 min |

`experiments.yaml` and the run-level `effective_config` record the same Gemini/Qwen text-model IDs and local `nomic-embed-text` embedding endpoint. All E3 runs use Bernard P3; bias changes apply only to Dolores. Some E2/E4 conditions share the same first-hour trajectory and must not be interpreted as separate replications. Intermediate backups are not required to reproduce the analyses.

## Simulation runner (only if new executions are needed)

`run.py` is retained to document the orchestration, naming and configuration of the experiments. **It requires the original course repository** (`simulation_server/`, `maze/`, `go.mod`, `simulation/base_cafe_spiral/`), Go 1.24.3+, `PyYAML`, `python-dotenv` and appropriate model endpoints/credentials. Those Go source files are not included in this lightweight update. Check that the saved local Qwen and embeddings endpoints are available before running again.

```bash
python -m pip install pyyaml python-dotenv
python run.py --exp 1 --stop_at 180 --full
```

`--exp` chooses an experiment, `--stop_at` is minutes after 08:00, and `--full` requests fresh executions. The runner produces per-condition folders; it is **not used** by `analyze.py`. The source simulation files and raw JSONL logs remain the authoritative evidence for the answer sheet.
