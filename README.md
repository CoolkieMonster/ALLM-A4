# Assignment 4 — LLM Agent Simulation Experiments

## 1. About this submission

This README describes how the four experiments were configured, executed, and analyzed. The completed answers are in [`course/answer_template.md`](course/answer_template.md). The saved simulations and logs provide the underlying evidence; `analyze.py` reproduces the statistics and figures.

```text
ALLM_A4/
├── README.md
├── run.py
├── experiments.yaml
├── analyze.py
├── course/
│   └── answer_template.md
├── prompts/
│   ├── task_decomp_v3_original.txt
│   └── task_decomp_v3_improved.txt
├── analysis/
│   ├── E1_persona.csv
│   ├── E2_models.csv
│   ├── E3_bias.csv
│   ├── E4_planning.csv
│   ├── evidence.csv
│   └── figures/
│       ├── E2_valence.png
│       └── E3_valence.png
├── simulation/                  # 11 saved experiment folders
└── logs/                        # corresponding execution logs
```

## 2. Experiment execution — `run.py`

`run.py` reads `experiments.yaml`, prepares each condition from the same baseline simulation, applies the specified persona, model, memory-bias or planning settings, and records the results under `simulation/` and `logs/`. Each run's `run_info.json` records its effective configuration and execution provenance.

| Exercise | Component changed | Recorded conditions | Simulation clock |
|---|---|---|---|
| E1 | **Bernard's personality prompt** | P1: adjectives; P2: behavioral instructions; P3: dialogue examples | Feb 13, 00:00–11:00 |
| E2 | **Text model** | Gemini 3.1 Flash-Lite vs. Qwen 3.5 9B; Bernard P3 | Feb 13, 00:00–09:00 |
| E3 | **Dolores's memory bias** | Three biased runs and one unbiased control; Bernard P3 | Feb 13, 00:00–Feb 14, 08:00 |
| E4 | **Task-decomposition prompt** | Original prompt vs. four added planning rules; Bernard P3 | Feb 13, 00:00–09:00 |

Common settings are defined in `experiments.yaml`: Gemini uses Google's API, Qwen uses a locally served endpoint, and all conditions use locally served `nomic-embed-text` embeddings. In E1, Bernard's `innate` adjectives remain identical; only his `learned` instructions vary. In E3, biased Dolores uses `valence_w=1`, `negativity_bias=1.5`, and `asymetric_encoding=true`; the control uses `0`, `1.0`, and `false`. Maeve remains unbiased. E4's added rules are preserved in `prompts/task_decomp_v3_improved.txt`.

The simulator starts at midnight. **`--stop_at` counts simulated minutes after 08:00**, when the analysis period begins. For example, the E1 target is 180 minutes after 08:00:

```bash
python run.py --exp 1 --stop_at 180 --full
```

`--exp` selects an exercise and its configured variants; `--full` forces new executions instead of reusing compatible completed runs. The saved E2/Gemini and E4/original conditions reuse the compatible E1/P3 first hour; the E3 biased repetitions are separate histories. Resumed or reused conditions are identified in `run_info.json` and are not counted as independent repetitions.

Running new simulations requires the original course Go simulator, Python packages `PyYAML` and `python-dotenv`, and working model endpoints/credentials. **None are needed to analyze the saved results.**

## 3. Reproducing the analysis — `analyze.py`

From the submission root, with the existing `simulation/` and `logs/` directories in place:

```bash
python -m pip install matplotlib
python analyze.py
```

The analyzer requires Python 3.10+ and `matplotlib`; it makes no LLM calls. It discovers all 11 conditions from `simulation/*/run_info.json`, checks configuration consistency, reads saved memories, movement snapshots and execution logs, and regenerates the seven files in `analysis/`.

- **`E1_persona.csv`** — Bernard's conversation and speaking-turn counts, alongside the exact persona texts.
- **`E2_models.csv`** — model-wise dialogue, valence and structured-output reliability measures.
- **`E3_bias.csv`** — memory valence, effect sizes, encoding expansion and evening-work thought counts for all four E3 histories.
- **`E4_planning.csv`** — schedule, activity and interaction measures for both planning conditions.
- **`evidence.csv`** — selected dialogue, memory, retrieval and planning excerpts with original source paths. Repeated movement snapshots are deduplicated by matching the full ordered conversation; no automatic hostility rating is assigned.
- **`figures/E2_valence.png` and `figures/E3_valence.png`** — cumulative mean memory valence against simulation clock time. Agent colors and the −10 to +10 scale are consistent; E3 shows faint individual repeats and a ±1 SD band across the three biased run-level means.

The analysis uses matching periods starting at 08:00: **3 hours for E1, 1 hour for E2/E4, and 24 hours for E3**. It excludes any saved steps beyond the target cutoff. Figures and tables are referenced from the answer sheet; the original simulation files remain the source of truth.
