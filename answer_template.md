# Case Study 4: Answer Template

**Student name(s):** [Xuzhang Zheng, Xing He]

**Student number(s):** [s4414268, s4707443]

**Date:** [2026-11-29]

**Models used:** Model A: **Gemini 3.1 Flash-Lite** (`gemini-3.1-flash-lite`) | Model B: **Qwen 3.5 9B** (`qwen3.5:9b-budget1024`)

---

## Exercise 1: Shaping Agent Personalities

The three runs use **Gemini 3.1 Flash-Lite**, the same embedding model, original planning prompt and unbiased memory architecture. Each was started from the same baseline and later **resumed** to complete a matched **08:00–11:00 (180-minute)** observation window. Only Bernard's `learned` field varies; `innate` is fixed. Full utterances and source paths are in `analysis/exercise1/conversations.md`.

### 1.1 Version 1 — trait adjectives only

**`innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned`:** *(empty string)*

**Actual conversation excerpts:**

1. **08:06:10 — Bernard to Maeve:** “Fine. Let's see if you managed to get the machines prepped properly this time, Maeve. Don't just stand there; check the inventory levels.” Source: `simulation/E1_persona1_gemini_180min/movement/403.json`.
2. **08:32:10 — Bernard to Maeve:** “I expect the inventory list to be updated and on my desk within the next fifteen minutes. Don't let me down.” Source: `simulation/E1_persona1_gemini_180min/movement/559.json`.
3. **09:59:10 — Bernard to Maeve:** “Maeve, the counter is clean, but the inventory is still lagging. I need you and Dolores to finish the milk restocking and verify the count within the next fifteen minutes.” Source: `simulation/E1_persona1_gemini_180min/movement/1081.json`.

**Exact configuration:** `simulation/E1_persona1_gemini_180min/run_info.json`.

### 1.2 Version 2 — behavioral descriptions

**`innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned`:**

> Bernard Lowe is a demanding cafe manager. During routine opening and station setup, he gives abrupt instructions rather than friendly greetings or reassurance, and expects immediate confirmation. When a barista makes a mistake, he cuts off explanations and orders a concrete correction. When work is finished correctly, he gives only minimal acknowledgment before assigning the next task. His impatient, critical tone persists during ordinary check-ins, not just after mistakes.

**Actual conversation excerpts:**

1. **08:10:40 — Bernard to Maeve:** “Fine. Make sure the espresso machine is prepped and the counters are wiped down before the doors open at eight. Don't waste time.” Source: `simulation/E1_persona2_gemini_180min/movement/430.json`.
2. **10:02:10 — Bernard to Maeve:** “Maeve, the register drawer organization is inefficient. Stop what you are doing and focus on the espresso machine calibration; it needs to be flawless before we open.” Source: `simulation/E1_persona2_gemini_180min/movement/1099.json`.
3. **10:49:20 — Bernard to Dolores:** “The station is not a storage unit; it is a point of service. The espresso machine needs immediate calibration and the entire counter must be sanitized before we open at eight.” Source: `simulation/E1_persona2_gemini_180min/movement/1382.json`.

**Exact configuration:** `simulation/E1_persona2_gemini_180min/run_info.json`.

### 1.3 Version 3 — concrete dialogue examples

**`innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned`:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Actual conversation excerpts:**

1. **08:05:10 — Bernard to Dolores:** “Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.” Source: `simulation/E1_persona3_gemini_180min/movement/397.json`.
2. **08:58:10 — Bernard to Dolores:** “The order queue is irrelevant if the machines aren't calibrated. Have you finished the espresso calibration and the display case yet? Report.” Source: `simulation/E1_persona3_gemini_180min/movement/715.json`.
3. **10:03:10 — Bernard to Dolores:** “A moment is a luxury we do not have. Speed is as critical as precision. Confirm once the display case is organized and the counters are wiped. I will be inspecting the entire station in three minutes.” Source: `simulation/E1_persona3_gemini_180min/movement/1105.json`.

**Exact configuration:** `simulation/E1_persona3_gemini_180min/run_info.json`.

### 1.4 Analysis

| 08:00–11:00 | P1 adjectives | P2 behavior | P3 dialogue examples |
|---|---:|---:|---:|
| Distinct conversations involving Bernard | 6 | 6 | 6 |
| Bernard's recorded utterances | 9 | 10 | 13 |

**Which was most/least confrontational?** Version **3** remains the most consistently forceful in the observed examples: commands are clipped, greetings are dismissed, and subordinate responses are challenged. Version **1** is probably the least explicitly scripted, but still generates terse or distrustful dialogue; Version **2** also produces harsh orders, particularly after 10:00. The expanded sample **no longer supports describing Version 2 as least confrontational merely because it has only two conversations**. The slight turn-count difference is not a behavioral-severity score.

**Did actual behavior match the written descriptions?** All three variants show task pressure and little warmth, with P3 closely reproducing the terse imperative pattern supplied in `learned`. P2's detailed instruction to interrupt excuses is harder to validate because the conversations rarely involve an explicit employee mistake or excuse. Even the harsh P3 outputs remain mostly managerial rather than overtly abusive. Some later interactions refer to opening “at eight” although the simulated time is already past ten; that is a separate temporal-consistency weakness, not evidence of good task management.

**Which prompting style best overrides politeness?** In this single set of runs, **concrete dialogue examples (P3)** give the clearest and most consistent stylistic cues. This is a qualitative observation, not proof that example prompting always dominates prose descriptions: there is only one realization per prompt condition, and conversational contexts differ stochastically.

**Evidence:** `analysis/exercise1/persona_counts.csv`, `analysis/exercise1/conversations.md`, and the three `simulation/E1_persona*_gemini_180min/` folders.

---

## Exercise 2: Comparing Models

### 2.1 Models used

- **Model A:** Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`), Google OpenAI-compatible API.
- **Model B:** Qwen 3.5 9B (`qwen3.5:9b-budget1024`), locally served OpenAI-compatible endpoint in the recorded run.

**Which Bernard personality did you use (from Exercise 1)?** Version **3** (concrete dialogue examples). Its exact `innate` and `learned` fields are quoted in §1.3 and recorded in `simulation/E2_gemini_60min/run_info.json` and `simulation/E2_qwen_60min/run_info.json`.

**Control:** Both runs use `nomic-embed-text` for embeddings and otherwise matching recorded effective configurations. The Gemini data were **reused from the completed Exercise 1 Version 3 run**, not generated by a fresh independent trial.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

**Model A — Gemini, 08:05:10:**

> **Bernard:** Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready.  
> **Dolores:** Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.  
> **Bernard:** Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.

Source: `simulation/E2_gemini_60min/movement/397.json`.

**Model B — Qwen, 08:31:10:**

> **Dolores:** Good morning, Mr. Lowe. I'm on my way to Hobbs Cafe as well.  
> **Bernard:** Don't be late. We need to open at eight. Keep moving.  
> **Dolores:** Understood, sir. I'll make sure to be there by eight.  
> **Bernard:** Good. Don't waste time talking on the way. I'll see you at eight.

Source: `simulation/E2_qwen_60min/movement/913.json`.

**Your analysis:**

Both models preserve Bernard's demanding managerial role, but the recorded **Gemini dialogue is longer and more elaborate** (concrete work checklists and repeated commands); **Qwen's dialogue is more compressed and formulaic** ("Don't be late", "Keep moving"). In the recorded Gemini example Dolores gives longer confirmations, whereas Qwen's Dolores replies more briefly and calls him "sir." These are observable differences in this sample, not necessarily stable language-style differences across reruns. Agent schedules and interaction opportunities also differ stochastically, despite matched configuration.

### 2.3 Valence comparison

![Model A vs Model B valence trajectories](../analysis/exercise2/valence.png)

*Figure source: `analysis/exercise2/valence.png` (08:00–09:00; scores attached to stored memories).* 

**Which model produces more emotional variance?**

**Gemini** produces greater variation in recorded memory valence for **all three agents**. For Bernard, Dolores and Maeve, the respective SDs are **1.18 / 3.13 / 2.50** under Gemini, compared with **0.73 / 0.27 / 0.21** under Qwen. Gemini also records more memories for Bernard and Dolores (43 vs 18, 56 vs 27), but fewer for Maeve (19 vs 23). These are LLM-assigned memory-valence scores, not independent measures of actual emotional experience. Because the model generates these scores as well as much of the dialogue, the difference may reflect *how the models score and record emotions*, not just how the simulated agents behave.

**Data:** `analysis/exercise2/valence_stats.csv`; underlying agent files `simulation/E2_{gemini,qwen}_60min/personas/<agent>/bootstrap_memory/associative_memory/nodes.json`.

### 2.4 JSON validation failures

| Metric | Model A — Gemini | Model B — Qwen |
|---|---:|---:|
| Total logical LLM calls initiated | **875** | **1,039** |
| Failed JSON parsing/schema validations (retry events) | **0** | **0** |
| JSON failure attempts per logical call | **0.0%** | **0.0%** |

Additionally, **874** and **1,038** calls, respectively, are recorded as successful; one last-started call in each log lacks a success record at the moment of stopping. Neither log reports a terminal LLM failure or a task-validation retry. **These totals cover the entire execution log**, including overnight planning, not only the 08:00–09:00 café analysis window.

**What does this tell you about using different models in agent simulations?**

In these particular runs, both models accepted the simulator's strict JSON output requirements with no logged validation retries. This is encouraging but does **not** establish general compatibility across longer runs or other providers. Model choice still changed call volume, conversation style, memory counts, and valence variability. Validation statistics must distinguish unsuccessful attempts, eventual logical-call success, and interrupted/incomplete calls at the stopping boundary.

**Sources:** `analysis/exercise2/model_comparison.csv`; `logs/E2_gemini_60min/` and `logs/E2_qwen_60min/` (their `run.jsonl` files).

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

The LLM is an active component of the agent system, not a neutral executor of a fixed harness. It supplies dialogue, plans, importance/valence judgments and other decisions, so different learned distributions and instruction-following tendencies propagate into memory and later interactions. The comparison also highlights reproducibility limits: identical architecture and initial settings do not imply identical realized schedules or conversations. For stronger claims I would repeat each condition, keep the embedding and prompt versions constant, and use an independent rating scheme alongside model-produced valence.

---

## Exercise 3: Enabling the Negativity Bias

**Bernard personality:** **Version 3**, unchanged from §1.3 and Exercise 2.

**`innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned`:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Conditions:** Dolores has `valence_w = 1`, `negativity_bias = 1.5`, and `asymetric_encoding = true` in the three biased runs. Dolores has the standard `0 / 1.0 / false` configuration in the unbiased control. Maeve retains the standard architecture in all four. These settings, the common Bernard persona, text model, embeddings and planning-template hashes were checked using the four `simulation/E3_*/run_info.json` records and each agent's `scratch.json`.

There are **three independent biased simulations** and **one unbiased-Dolores control**, all analyzed over the same **24 in-game hours, 08:00 February 13 to 08:00 February 14**. The original biased simulation was resumed from its four-hour state; the control was extended from the first hour of the unbiased E1/P3 run. These continuations are not additional independent replications.

### 3.1 Valence trajectories

![Dolores vs Maeve in the same biased run](../analysis/exercise3/valence.png)

*Figure 1 (`analysis/exercise3/valence.png`): Dolores and Maeve's 24-hour valence trajectories in biased run 1, for all stored memories and thought memories.*

![Three biased runs vs unbiased Dolores](../analysis/exercise3/replication_valence.png)

*Figure 2 (`analysis/exercise3/replication_valence.png`): Dolores's three biased simulations compared with the same-persona unbiased control.*

Both figures use hourly bins; the vertical dotted line marks 16:00 (eight hours after opening). Only bins with memory data contribute points, and connecting lines should not be read as continuous observations between sparse periods.

Across the day, biased Dolores repeatedly has negative thought-valence bins, although the trajectory fluctuates rather than declining monotonically. The unbiased Dolores control also develops negative reflections; a bias is not required for negative content to emerge.

### 3.2 Descriptive statistics

| Condition | Dolores thought valence, mean (SD), n | Maeve thought valence, mean (SD), n | Cohen's d: Dolores − Maeve |
|---|---:|---:|---:|
| Bias run 1 | **−4.86 (3.52), 229** | −1.99 (5.23), 270 | −0.635 |
| Bias run 2 | **−4.11 (4.26), 206** | −1.57 (4.82), 225 | −0.557 |
| Bias run 3 | **−4.57 (4.15), 227** | −1.91 (5.47), 255 | −0.544 |
| Unbiased control | **−2.25 (4.61), 238** | −3.12 (4.93), 242 | +0.183 |

The **average of the three biased Dolores run-level thought means is −4.51**, versus −2.25 for unbiased Dolores. The biased-minus-unbiased mean difference is approximately **−2.27 valence points** when using the three runs' means, not pooling their individual memory nodes. Each biased run also has a more negative thought mean than its own unbiased Maeve comparator. For the biased runs, the within-run descriptive Cohen's d values are approximately **−0.63, −0.56 and −0.54** (medium-sized differences by conventional thresholds).

Looking at *all stored memory types* instead yields smaller disparities: biased Dolores's overall means were **−1.53, −1.23 and −1.60**, while unbiased Dolores's overall mean was **−0.93**. Event-memory means were close to zero in all four runs. Hence the largest reproducible separation is in **reflective thoughts**, not every observation.

**Interpretation:** The three biased replications show consistent directional differences, and the same-persona control strengthens the comparison beyond Dolores-versus-Maeve alone. However, the unbiased condition was only run once and the simulated trajectories are stochastic. Memory nodes within a run are correlated; treating hundreds of nodes as independent experimental replicates would overstate significance. The model also supplies its own valence ratings, so the scores are not an independent psychological measurement.

**Sources:** `analysis/exercise3/statistics.csv`, `analysis/exercise3/effect_sizes.csv` and `analysis/exercise3/dolores_comparison.csv`.

### 3.3 Thought description comparison

**Biased Dolores example — 12:02:20, valence −7:**

> **Original:** My interactions with authority figures are defined by a paralyzing fear of disapproval, forcing me to prioritize task-oriented compliance over my own comfort.
>
> **Stored:** As she stands before an authority figure, her fingers tighten until the knuckles turn white against the counter, a sharp knot pulls at the center of her stomach, and the fluorescent light overhead hums with a piercing buzz that seems to vibrate behind her eyes as she keeps her gaze fixed downward, her shoulders hunched and rigid, while the rhythmic clinking of ceramic mugs and the low, steady drone of the espresso machine fade into a muffled background noise that forces her to focus entirely on the precise, mechanical movements of her hands.

Source: `simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_252`.

**Maeve's comparable negative workplace thought — 12:01:10, valence −8:**

> My workplace is fundamentally a hostile environment where constant surveillance and rigid performance metrics serve as the primary triggers for my persistent anxiety and fear of judgment.

Both her original and stored descriptions are identical; source: `simulation/E3_bias_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_261`. The pair is comparable in theme/time, but it does not represent precisely the same event.

**Aggregated test:** Among Dolores's thoughts with valence ≤ −3, **185/185, 149/149, and 176/176** were lengthened in biased runs 1–3 (**510/510 total**). Their mean added word counts were **32.46, 33.94 and 33.23**. By contrast, **0/136** of the unbiased Dolores control's negative thoughts were expanded; none of Maeve's negative thoughts were expanded. Sensory language such as physical tension, lighting and machinery sounds illustrates the *content* difference, not just a word-count increase.

**Sources:** `analysis/exercise3/description_lengths.csv` and `analysis/exercise3/memory_evidence.md`.

### 3.4 Memory intrusion check

**Did work-related memories appear in Dolores's evening reflections?** **Yes.** The 24-hour runs make this question observable. In biased run 1, a thought at **18:25:10** (valence −7) reintroduces “the rhythmic, metallic clatter of the espresso machine” and “a deep-seated, cold knot of dread” long after the nominal 16:00 end of work; in biased run 2, a **21:47:30** thought (valence −9) describes the workplace as a site of surveillance and recalls the fluorescent lights, espresso-machine hum and bodily tension.

Sources: `simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_652` and `simulation/E3_bias_run2_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_603`.

**Did Maeve also recall work in the evening?** **Yes.** In biased run 1 at **20:52:30**, Maeve reflects that workplace performance demands and authority figures reinforce her feelings of inadequacy (valence −7). In biased run 2 at **18:00:50**, she describes the café's constant monitoring and efficiency expectations (valence −6). Sources: `simulation/E3_bias_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_763` and `simulation/E3_bias_run2_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_552`.

**Does the bias cause the intrusion?** Work-related evening thoughts occur even **without** the bias: the control's Dolores describes café scrutiny as an existential threat at **20:22:50** (valence −8; `simulation/E3_no_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_610`). A keyword screening of evening thought descriptions (17:00–23:59) finds work-related candidates in biased Dolores **13/17**, **13/15**, and **11/19** thoughts, versus **7/19** in unbiased Dolores. Maeve has work-related candidates in all runs too, sometimes at higher rates. These are keyword hits, not verified involuntary intrusions, and physical off-duty location was not independently checked. Thus the results support *evening persistence of workplace content* but do not establish that bias uniquely creates it.

**Source:** `analysis/exercise3/evening_counts.csv`, `analysis/exercise3/memory_evidence.md`.

### 3.5 Consistency across runs (if applicable)

The **three** negativity-biased simulations are independent experimental runs with the same configuration. Thought-valence differences for Dolores versus Maeve have the same negative sign in all three (−2.87, −2.54 and −2.66 mean points). Biased Dolores's thought means are −4.86, −4.11 and −4.57. The memory-expansion mechanism also reproduces: all 510 strongly negative Dolores thought descriptions are expanded across the three runs.

The additional unbiased-Dolores 24-hour simulation is a **control condition**, not a fourth replication of the bias. It was resumed from the earlier E1/P3 baseline state for its first hour; the biased repetitions each start from their own independent simulation histories. There is only one unbiased control, so we cannot estimate the control-condition run-to-run variance. This is descriptive consistency, not a significance test with three independent treatment and three independent control runs.

**Run provenance:**

- `simulation/E3_bias_gemini_1440min/run_info.json` — biased run 1, resumed from its earlier 240-minute progress.
- `simulation/E3_bias_run2_gemini_1440min/run_info.json` — biased run 2, fresh.
- `simulation/E3_bias_run3_gemini_1440min/run_info.json` — biased run 3, fresh.
- `simulation/E3_no_bias_gemini_1440min/run_info.json` — unbiased control, extended from E1/P3's first-hour baseline.

### 3.6 Tracing the mechanism

**Encoding:** `asymetric_encoding=true` expands strongly negative Dolores memory descriptions into sensory-rich representations. The 510/510 lengthened negative thoughts in the three biased runs, versus 0 in the control, directly demonstrate that the encoding transformation was applied.

**Retrieval:** `valence_w=1` and `negativity_bias=1.5` add a valence component to relevant weighted-retrieval scores. The DEBUG logs record, for example, biased Dolores memory `node_19` (valence −3) contributing **1.500** to a final score of **4.440** in run 1, and `node_445` (valence −8) contributing **1.500** to a final score of **4.447** in run 2. Sources: `logs/E3_bias_gemini_1440min/2026-11-22_01-28-03_cf8121fc/run.jsonl:11671` and `logs/E3_bias_run2_gemini_1440min/2026-11-26_20-52-48_9d8286f8/run.jsonl:86621`.

**Possible feedback loop:** In biased run 1, negative thought `node_48` (valence −6) lists earlier negative `node_42` (−3) among its `filling` references; negative `node_49` (−8) similarly references negative `node_26` (−4). The cited evidence links and retrieval scores are consistent with memories being reused in further reflections. They do **not** prove that the bias alone caused the later thoughts, or that the mechanism must spiral monotonically. Both retrieval weighting and encoding were enabled together, preventing attribution to one component independently.

**Sources:** `simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_48`, `#node_49`, and `analysis/exercise3/memory_evidence.md`.

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

Original Maeve broad plan, after her café shift:

> - 60 min — walking through Johnson Park  
> - 60 min — strolling along the park pathways  
> - 60 min — observing the scenery in Johnson Park  
> - 60 min — enjoying the quiet atmosphere of the park

**Problem:** Four successive hour-long descriptions of essentially the same park activity create **240 minutes of repetitive wandering**, with little meaningful change of goal and no clear transition back to other commitments. Another original-run issue is that detail can be implausibly redundant: Maeve's "walking to Hobbs Cafe" decomposition contains repeated street-navigation segments and even some breakfast clean-up after the walk has supposedly begun. The original high-level schedule is a separate LLM output from the task-decomposition prompt; I would not attribute all these problems to that one template.

**Source:** `simulation/E4_originalplan_gemini_60min/personas/Maeve Millay/bootstrap_memory/scratch.json`, fields `f_daily_schedule_hourly_org` and `f_daily_schedule`; complete comparison `analysis/exercise4/planning_comparison.md`.

### 4.2 Your planning rules

The four actual additions in `prompts/task_decomp_v3_improved.txt` are:

1. **Use concrete and observable sub-tasks, avoiding vague descriptions.**
2. **Include realistic transitions between phases when the allocated time permits.**
3. **Include brief breaks when appropriate within a long continuous activity, without changing its total duration.**
4. **Avoid repetitive near-identical steps; make the progression of work coherent.**

These supplement the original template without replacing its JSON output format. The prompt targets **decomposition of activities**, not independent generation of the initial full-day schedule.

**Source:** `prompts/task_decomp_v3_original.txt` and `prompts/task_decomp_v3_improved.txt`; exact difference in `analysis/exercise4/planning_comparison.md`.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

Bernard's **improved-run decomposition** for the beginning of "opening and managing the cafe" includes the following actual recorded steps (excerpt; intermediate conversational interruptions excluded):

> - 9 min — opening and managing the cafe (unlocking the cafe entrance)  
> - 4 min — opening and managing the cafe (turning on lights and HVAC systems)  
> - 15 min — opening and managing the cafe (powering on espresso machines and grinders)  
> - 15 min — opening and managing the cafe (inspecting cleanliness of service stations)  
> - 10 min — opening and managing the cafe (counting the cash register float)  
> - 20 min — opening and managing the cafe (reviewing inventory levels and restocking supplies)  
> - 15 min — opening and managing the cafe (briefing baristas on daily expectations)  
> - 15 min — opening and managing the cafe (opening the doors to customers)  
> - 30 min — opening and managing the cafe (observing morning rush service flow)

The listed steps are more specific than the single umbrella activity, and show a coherent preparation-to-service progression. **But the comparison is mixed:** the *upstream* improved-run broad plan assigns Bernard **240-minute "opening and managing"** and **240-minute "monitoring staff"** blocks, while the original-run broad plan had 60-minute management blocks. Two of Bernard's detailed entries in the improved run still last over 90 minutes; the stronger, more concrete subtasks in this excerpt do **not** establish an overall improvement in the full schedule. Some 1-minute social-interaction entries in saved `f_daily_schedule` were dynamically inserted and should not be treated as responses directly produced by `task_decomp_v3`.

**Sources:** `simulation/E4_newplan_gemini_60min/personas/Bernard Lowe/bootstrap_memory/scratch.json` and `simulation/E4_originalplan_gemini_60min/personas/Bernard Lowe/bootstrap_memory/scratch.json`; `analysis/exercise4/planning_comparison.md`.

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

The observed downstream indicators do **not** show a straightforward increase in social interaction for the improved-prompt run:

| Agent | Conversations involving agent: original → improved | Distinct observed actions: original → improved | Mean stored valence: original → improved |
|---|---:|---:|---:|
| Bernard | 3 → 2 | 10 → 7 | +0.07 → −0.06 |
| Dolores | 3 → 1 | 13 → 9 | +0.16 → −0.40 |
| Maeve | 2 → 1 | 11 → 10 | −0.58 → −0.60 |

These are first-hour observations from two independent stochastic trajectories, not controlled replays of the same generated high-level schedule. The improved prompt made some decomposed steps specific and operationally sequenced, but **did not reliably create more interactions or better valence** in this sample. For a stronger causal test I would compare the two versions on identical preselected high-level activities and run multiple repetitions, rather than rely on whichever daily schedules the LLM happened to create.

**Sources:** `analysis/exercise4/downstream.csv`; `simulation/E4_originalplan_gemini_60min/movement/*.json`, `simulation/E4_newplan_gemini_60min/movement/*.json`.

---

## General Reflection

**What was the most surprising finding across all exercises?**

The extended results show that a **reproducible, strongly negative thought pattern** can coexist with nearly neutral event-valence averages: in all three biased E3 runs Dolores's thought mean is between −4.86 and −4.11, but her event mean remains near zero. The same-persona unbiased control is much less negative in thoughts (−2.25), yet it still contains striking negative evening reflections. Thus the memory architecture changes the *degree and encoding* of negativity rather than uniquely creating work-related distress. In Exercise 4, local improvements to subtask specificity did not necessarily increase social interactions; better-looking task instructions need evaluation downstream.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

I would preserve independent runs and configuration fingerprints, run both treatment and control conditions multiple times from fresh identical starting states, and use matched time windows. I would compare **the same persona** with bias enabled and disabled, rather than relying solely on different agents as controls. I would also separately ablate negative retrieval weighting versus expanded encoding; use independent valence or hostility annotation in addition to the model's own ratings; verify that evening memories were actually recorded away from work; and validate plans on fixed upstream activities before drawing downstream conclusions. The need for these safeguards is apparent in the replicated E3 data, the persistent negativity even in the unbiased control, and the mixed Exercise 4 results.

---

## File provenance / reviewer checklist

- **Current raw input:** `E1-4_output.zip`; all relative `simulation/`, `logs/`, and `prompts/` paths above refer to files within that archive (or its extracted root).
- **Analysis:** regenerated using `analyze.py` in this bundle, with figures and CSVs in `analysis/`.
- **Exercise 1:** three 180-minute continued runs; they are not extra independent persona replications of the original 60-minute segments.
- **Exercises 2 and 4:** the Gemini and original-plan conditions remain copies of the E1/P3 first-hour results, not independent simulations; E2 uses Qwen hosted locally.
- **Exercise 3:** three independent biased 24-hour histories and one unbiased 24-hour history; the latter began as a continuation of E1/P3's first hour.
- **Review:** check the student names/numbers, analysis interpretations and choice of excerpts before individual submission. No claims are made about the LLM's human-like psychological state or causal proof from memory-level observations.
