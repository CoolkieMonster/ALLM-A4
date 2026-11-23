# Assignment 4 — Analysis output index

Input: `/mnt/data/E1-E4_outputs.zip`

## Raw run inventory

See `run_inventory.csv` for model, analyzed duration, actual duration, source, and reuse metadata.

## Exercise 1 — Bernard personas

- `exercise1/persona_counts.csv`
- `exercise1/conversations.md`

## Exercise 2 — Model comparison

- `exercise2/model_comparison.csv`
- `exercise2/valence_stats.csv`
- `exercise2/valence.png`
- `exercise2/conversations.md`

## Exercise 3 — Negativity bias

- `exercise3/statistics.csv`
- `exercise3/effect_sizes.csv`
- `exercise3/description_lengths.csv`
- `exercise3/valence.png`
- `exercise3/memory_evidence.md`

## Exercise 4 — Planning quality

- `exercise4/downstream.csv`
- `exercise4/planning_comparison.md`

## Limits and final-answer tasks

- All dialogue counts deduplicate identical repeated movement transcripts.
- Valence and dialogues are restricted to each run's configured analysis window from 08:00; validation logs cover the whole run, including pre-opening planning.
- Reused E2 Gemini and E4 original runs are not independent replications.
- Human review is required to classify confrontation, compare thematic/sensory content, explain causality and write the general reflection.
- The raw simulation and log folders remain untouched; every excerpt records its source path.
