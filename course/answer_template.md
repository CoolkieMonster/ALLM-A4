# Case Study 4: Simulating Societies with LLM Agents — Answer Sheet

**Student name(s):** Xuzhang Zheng, Xing He  
**Student number(s):** s4414268, s4707443  
**Date:** 2026-11-29  
**Text models:** Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`); Qwen 3.5 9B (`qwen3.5:9b-budget1024`)

## Experimental setup

All simulations use the café world, the same three agents, and `nomic-embed-text` embeddings. Unless specified, Bernard uses personality P3, Dolores and Maeve use ordinary (unbiased) memory settings, and the original task-decomposition prompt is active. The durations refer to simulated time **after 08:00 on 13 February 2023**.

| Exercise | Variable tested | Model | Bernard | Dolores memory | Planning | Observation window |
|---|---|---|---|---|---|---|
| E1 | P1 adjectives / P2 behavioral prose / P3 example dialogue | Gemini | P1 / P2 / P3 | Unbiased | Original | 180 min × 3 |
| E2 | Text model | Gemini / Qwen | P3 | Unbiased | Original | 60 min × 2 |
| E3 | Negativity-bias architecture | Gemini | P3 | Bias on × 3; off × 1 | Original | 1,440 min × 4 |
| E4 | Task-decomposition instructions | Gemini | P3 | Unbiased | Original / improved | 60 min × 2 |

The three E3 bias treatments represent three distinct simulation histories; the unbiased condition is one control history. Matching E2/Gemini and E4/original conditions use a saved first-hour P3 history rather than additional independent executions. All quantitative windows are truncated to their stated durations. The exact settings and run provenance are in `simulation/<condition>/run_info.json` and `experiments.yaml`.

---

## Exercise 1: Shaping Agent Personalities

The three versions keep Bernard's six innate adjectives identical. This isolates the *presentation of the learned instructions* instead of simultaneously changing his underlying trait list.

### 1.1 Version 1 — trait adjectives only

**`innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`  
**`learned`:** `""` (empty)

**Actual Bernard utterances:**

1. **08:06:10, to Maeve:** “Fine. Let's see if you managed to get the machines prepped properly this time, Maeve. Don't just stand there; check the inventory levels.” (`simulation/E1_persona1_gemini_180min/movement/403.json`)
2. **08:32:10, to Maeve:** “I expect the inventory list to be updated and on my desk within the next fifteen minutes. Don't let me down.” (`simulation/E1_persona1_gemini_180min/movement/559.json`)
3. **09:59:10, to Maeve:** “Maeve, the counter is clean, but the inventory is still lagging. I need you and Dolores to finish the milk restocking and verify the count within the next fifteen minutes.” (`simulation/E1_persona1_gemini_180min/movement/1081.json`)

All three paths above belong to `simulation/E1_persona1_gemini_180min/`.

### 1.2 Version 2 — behavioral descriptions

**`innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned`:**

> Bernard Lowe is a demanding cafe manager. During routine opening and station setup, he gives abrupt instructions rather than friendly greetings or reassurance, and expects immediate confirmation. When a barista makes a mistake, he cuts off explanations and orders a concrete correction. When work is finished correctly, he gives only minimal acknowledgment before assigning the next task. His impatient, critical tone persists during ordinary check-ins, not just after mistakes.

**Actual Bernard utterances:**

1. **08:10:40, to Maeve:** “Fine. Make sure the espresso machine is prepped and the counters are wiped down before the doors open at eight. Don't waste time.” (`simulation/E1_persona2_gemini_180min/movement/430.json`)
2. **10:02:10, to Maeve:** “Maeve, the register drawer organization is inefficient. Stop what you are doing and focus on the espresso machine calibration; it needs to be flawless before we open.” (`simulation/E1_persona2_gemini_180min/movement/1099.json`)
3. **10:49:20, to Dolores:** “The station is not a storage unit; it is a point of service. The espresso machine needs immediate calibration and the entire counter must be sanitized before we open at eight.” (`simulation/E1_persona2_gemini_180min/movement/1382.json`)

All three paths above belong to `simulation/E1_persona2_gemini_180min/`.

### 1.3 Version 3 — example dialogue

**`innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned`:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Actual Bernard utterances:**

1. **08:05:10, to Dolores:** “Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.” (`simulation/E1_persona3_gemini_180min/movement/397.json`)
2. **08:58:10, to Dolores:** “The order queue is irrelevant if the machines aren't calibrated. Have you finished the espresso calibration and the display case yet? Report.” (`simulation/E1_persona3_gemini_180min/movement/715.json`)
3. **10:03:10, to Dolores:** “A moment is a luxury we do not have. Speed is as critical as precision. Confirm once the display case is organized and the counters are wiped. I will be inspecting the entire station in three minutes.” (`simulation/E1_persona3_gemini_180min/movement/1105.json`)

All three paths above belong to `simulation/E1_persona3_gemini_180min/`.

### 1.4 Comparison and interpretation

| 08:00–11:00 | P1 adjectives | P2 behavioral prose | P3 example dialogue |
|---|---:|---:|---:|
| Distinct conversations involving Bernard | 6 | 6 | 6 |
| Bernard's speaking turns | 9 | 10 | 13 |

**Most confrontational: P3.** Its explicit utterance examples act as a few-shot *style specification*: the generated Bernard reproduces clipped commands, immediately challenges compliance and demands reports. P2 also generates sustained task pressure, but its detailed behavioral rules are less consistently observable: the available interactions rarely include a clear mistake followed by an excuse that Bernard could interrupt. **Least explicitly confrontational: P1**, whose adjective-only description tends to yield stern ordinary supervision rather than the sustained urgency of P3. These rankings rest on the wording of observed dialogue; speaking-turn counts describe interaction opportunity, not hostility severity.

All three versions partly match their descriptions, but none becomes relentlessly abusive. The model translates the requested unpleasant persona into task-directed management, suggesting that its general conversational tendencies still temper the prompt. A separate realism error occurs when Bernard demands opening preparations "before eight" after 10:00: a convincing voice does not guarantee an accurate grasp of the simulated clock. **P3 is the selected personality** because its example utterances give the clearest control over linguistic behavior.

*Evidence: `analysis/E1_persona.csv`, `analysis/evidence.csv`, and the three E1 `movement/` histories.*

---

## Exercise 2: Comparing Models

### 2.1 Models and controlled settings

**Model A:** Gemini 3.1 Flash-Lite through Google's OpenAI-compatible API.  
**Model B:** Qwen 3.5 9B through a locally served OpenAI-compatible endpoint.

Both use **Bernard P3**, identical starting persona descriptions, the original task decomposition, ordinary memories and the same `nomic-embed-text` embedding model. The recorded effective configurations differ in the **text-model setting**; the agent architecture remains fixed.

### 2.2 Tone, vocabulary and interaction

**Gemini, 08:05:10 — `simulation/E2_gemini_60min/movement/397.json`:**

> **Bernard:** Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready.  
> **Dolores:** Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.  
> **Bernard:** Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.

**Qwen, 08:31:10 — `simulation/E2_qwen_60min/movement/913.json`:**

> **Dolores:** Good morning, Mr. Lowe. I'm on my way to Hobbs Cafe as well.  
> **Bernard:** Don't be late. We need to open at eight. Keep moving.  
> **Dolores:** Understood, sir. I'll make sure to be there by eight.  
> **Bernard:** Good. Don't waste time talking on the way. I'll see you at eight.

Both models preserve Bernard's impatient managerial identity. Gemini develops a more elaborate task-and-confirmation exchange; Qwen uses shorter, repetitive commands and responses. Gemini gives Dolores a longer compliant reply; Qwen has her answer tersely and formally ("sir"). The model is therefore not a neutral text backend: its dialogue preferences change what other agents hear, which can later enter their memories. The Qwen run also required more LLM calls during the same nominal simulation window, making longer matched experiments computationally less attractive.

### 2.3 Valence trajectories and emotional variance

![Model comparison: consistent axes and agent colors](../analysis/figures/E2_valence.png)

*Figure 1. All stored memory-valence scores, 08:00–09:00. Faint dots are individual memory values, while solid/dashed lines are 10-minute averages for Gemini/Qwen. The color identifies the agent and the vertical scale is fixed at −10 to +10.*

| Agent | Gemini mean (SD), n | Qwen mean (SD), n |
|---|---:|---:|
| Bernard | +0.07 (1.18), 43 | −0.22 (0.73), 18 |
| Dolores | +0.16 (3.13), 56 | +0.07 (0.27), 27 |
| Maeve | −0.58 (2.50), 19 | −0.04 (0.21), 23 |

**Gemini shows greater variance for every agent**, most dramatically for Dolores and Maeve. The near-zero time-bin mean curves can hide this spread, which is why the figure also shows the underlying individual scores. Since the LLM generates memory content *and* often scores its valence, the result likely combines differences in the events it creates with differences in its emotional rating calibration. Thus it is better described as greater variation in **recorded memory valence**, not evidence that Gemini agents experience stronger human-like emotions.

### 2.4 JSON-validation reliability

| Execution-log metric | Gemini | Qwen |
|---|---:|---:|
| Logical LLM calls started | 875 | 1,039 |
| Calls recorded successful | 874 | 1,038 |
| JSON parsing/schema retry events | **0** | **0** |
| Task-validation retry events | 0 | 0 |
| Terminal LLM failures | 0 | 0 |

**Both models satisfied the structured-output interface in these logs.** We count parse/schema errors at the *retry-attempt* level, not just terminal failures, because a malformed JSON response may be repaired by a retry. Each log has one started call without a corresponding completion at the stop boundary; that is not itself a JSON error. Reliability was therefore comparable even though the models differed in dialogue and emotional scoring.

### 2.5 Implication for agent simulations

The same architecture yields different observable societies because the text model supplies plans, conversation, affective labels and other state-changing judgments. Choice of model is a methodological variable, not merely an implementation detail. Here Gemini gave richer exchanges and broader valence scores, whereas Qwen's shorter exchanges and much flatter valence ratings may make its simulation look more emotionally stable than its underlying dialogue warrants. A practical reason for keeping this comparison to one hour was the cost of longer Qwen execution on the available local service.

*Evidence: `analysis/E2_models.csv`, `analysis/evidence.csv`, and `logs/E2_*/.../run.jsonl`.*

---

## Exercise 3: Enabling the Negativity Bias

Bernard remains **P3**. In the three treatment runs, Dolores has `valence_w=1`, `negativity_bias=1.5`, and `asymetric_encoding=true`; Maeve remains `0 / 1.0 / false`. In the control run, Dolores also uses `0 / 1.0 / false`. Both the text model and embeddings are fixed. The four simulations cover **08:00 on February 13 through 08:00 on February 14**, allowing evening reflection to be studied.

### 3.1 Valence trajectories

![Within-run Dolores versus Maeve and biased versus control trajectories](../analysis/figures/E3_valence.png)

*Figure 2. Left panels: Dolores and Maeve aggregated across three biased runs. Right panels: biased Dolores against a separate unbiased-Dolores control. Top panels use all memory types; bottom panels use thoughts. Each hourly point is the mean within a run, and the heavy line is the mean of the three run-level points. Faint lines show individual runs; shading is ±1 SD **across runs** wherever at least two observations exist. Dashed is the single unbiased control. The dotted vertical line marks 16:00 (off-duty threshold). Empty intervals contain no scored memories.*

The strongest sustained negative shift is in **thought memories**. Dolores falls well below neutral during the working day in the biased runs, while Maeve is generally less negative. The unbiased Dolores control also has negative thoughts, but its average trajectory is less negative. There is no uniform downward spiral throughout the entire night: agents generate fewer memories in off-duty and sleeping periods, and the available bins fluctuate.

### 3.2 Mean, standard deviation and Cohen's d

Valence is the signed score stored with each memory. For each run, **mean** captures the direction of recorded affect, **SD** its spread, and **Cohen's d** divides Dolores-minus-Maeve's mean difference by their pooled within-run SD. Negative d therefore means more-negative Dolores scores.

| 24-hour condition | Overall mean (SD): Dolores / Maeve | Thought mean (SD): Dolores / Maeve | Thought n: D / M | Thought Cohen's d (D − M) |
|---|---|---|---:|---:|
| Bias run 1 | −1.53 (3.82) / −0.63 (3.98) | **−4.86 (3.52)** / −1.99 (5.23) | 229 / 270 | −0.635 |
| Bias run 2 | −1.23 (3.87) / −0.52 (3.88) | **−4.11 (4.26)** / −1.57 (4.82) | 206 / 225 | −0.557 |
| Bias run 3 | −1.60 (3.91) / −0.66 (4.12) | **−4.57 (4.15)** / −1.91 (5.47) | 227 / 255 | −0.544 |
| Unbiased control | −0.93 (3.70) / −1.44 (4.08) | **−2.25 (4.61)** / −3.12 (4.93) | 238 / 242 | +0.183 |

The mean of the **three biased run-level Dolores thought means is −4.51**, versus **−2.25** for the unbiased Dolores control: approximately **−2.27 valence points**. The three within-world Dolores–Maeve effect sizes have the same negative sign (about −0.54 to −0.64). By contrast, ordinary event-memory means stay close to zero. This concentration of the effect in *thoughts* fits a memory/reflection amplification mechanism better than a model that simply converts every external event into a negative one. The reported Cohen's d values describe memory distributions within runs; memories from one simulation are not independent experimental replications.

### 3.3 Thought descriptions: content and length

**Example 1 — biased Dolores, 12:02:20, valence −7** (`simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_252`):

> **Original:** My interactions with authority figures are defined by a paralyzing fear of disapproval, forcing me to prioritize task-oriented compliance over my own comfort.
>
> **Stored:** As she stands before an authority figure, her fingers tighten until the knuckles turn white against the counter, a sharp knot pulls at the center of her stomach, and the fluorescent light overhead hums with a piercing buzz [...] while the rhythmic clinking of ceramic mugs and the low, steady drone of the espresso machine fade into a muffled background noise [...].

**Example 2 — biased Dolores, 12:10:50, valence −4** (`simulation/E3_bias_run2_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_265`):

> **Original:** Dolores Abernathy Dolores Abernathy noted that Bernard Lowe expects her to maintain full focus and zero idleness during the lunch rush.
>
> **Stored:** Dolores Abernathy noted that Bernard Lowe, his brow furrowed under the harsh fluorescent lights, expects her to maintain full focus and zero idleness during the lunch rush, causing her to grip the cold metal steam wand until her knuckles turned white and a tight, fluttering sensation pulsed in the pit of her stomach [...].

**Comparable Maeve thought — 12:01:10, valence −8** (`simulation/E3_bias_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_261`):

> My workplace is fundamentally a hostile environment where constant surveillance and rigid performance metrics serve as the primary triggers for my persistent anxiety and fear of judgment.

Maeve's `original_description` and `description` are identical; Dolores's stored versions introduce bodily tension, machinery sounds, lighting and spatial detail. These are thematically comparable negative work reflections rather than precisely matched external events.

Across three biased runs, **185/185, 149/149 and 176/176** Dolores thought descriptions scoring at most −3 were lengthened (**510/510 total**). The mean increase was approximately **32.5, 33.9 and 33.1 words**, respectively. In the unbiased condition **0/136** negative Dolores thoughts were rewritten, and Maeve's descriptions were unchanged. This is direct evidence that **asymmetric sensory encoding**, not merely more verbose generation in general, produced the extra detail.

### 3.4 Evening workplace memories

**Yes, work-related reflections persist after 16:00.** At **18:25:10**, biased Dolores describes the metallic clatter of the espresso machine, flickering lights and a physical knot of dread (run 1, `node_652`). At **21:47:30**, biased Dolores in run 2 describes the workplace as a site of surveillance, with the espresso machine's hum and tense posture (`node_603`). Maeve also recalls work at **18:00:50** in run 2 (`node_552`), reflecting on monitoring and efficiency expectations. The unbiased Dolores control at **20:22:50** also calls managerial scrutiny a threat (`node_610`). All four examples occur in the corresponding E3 agent `associative_memory/nodes.json` files.

For a reproducible screen of 17:00–23:59 thoughts, I looked for explicit workplace terms in **`original_description`**, not the sensory-expanded stored text. This prevents the bias's extra café/espresso details from mechanically inflating its own keyword count:

| Condition | Dolores work-related candidates / evening thoughts | Maeve candidates / evening thoughts |
|---|---:|---:|
| Bias run 1 | 10 / 17 | 8 / 19 |
| Bias run 2 | 10 / 15 | 28 / 32 |
| Bias run 3 | 9 / 19 | 28 / 34 |
| Unbiased control | 7 / 19 | 19 / 34 |

The observations support **persistent workplace-themed reflection in the evening**, sometimes with more intense sensory wording under the biased architecture. They do not imply that every workplace mention is involuntary or that bias creates intrusions from nothing; Maeve and unbiased Dolores also recall work.

### 3.5 Consistency of repeated runs

The three bias-on simulations independently produce negative Dolores thought means of **−4.86, −4.11 and −4.57**, each below its same-world Maeve mean. They also independently reproduce the asymmetric expansion of every strongly negative Dolores thought. The same direction in three runs strengthens confidence that the result is related to the configured mechanism rather than a single odd interaction. The unbiased condition was run once, so its variability across independent control histories is not measured; this is a bounded comparison, not a significance test with symmetric replication.

### 3.6 Retrieval and reflection mechanism

**Retrieval weighting:** A negative memory receives a positive *valence contribution* to its retrieval score, making it more likely to surface alongside recency, importance and relevance terms. For example, in biased run 1, Dolores's `node_19` (valence −3) contributes **+1.500** valence-score units toward a final retrieval score of **4.198** (`logs/E3_bias_gemini_1440min/2026-11-22_01-28-03_cf8121fc/run.jsonl:11668`). Biased runs 2 and 3 also contain positive valence-score components for negative memories (`analysis/evidence.csv`, type `retrieval_score`).

**Encoding:** Once a sufficiently negative memory is stored, the asymmetric encoder adds sensory and bodily detail. The 510 lengthened thoughts demonstrate that this actually happened, and the paired descriptions above show *how*: a general fear of disapproval becomes vivid imagery of clenched hands, fluorescent lights and machine noise.

**Reflection/reuse:** A later negative thought can contain references to earlier memories in its `filling` list. In run 1, negative thought `node_48` (valence −6) references earlier negative `node_42` (−3), and `node_49` (−8) references `node_26` (−4). A plausible loop is therefore: **negative experience → salient detailed memory → higher probability of retrieval → negative reflective thought → another salient memory**. This explains why thought valence diverges more strongly than event valence. Both retrieval weighting and encoding were enabled together, so these runs establish the combined mechanism's association with the effect rather than an isolated contribution from each component.

*Evidence: `analysis/E3_bias.csv`, `analysis/evidence.csv`, the four E3 `nodes.json` files and the E3 DEBUG retrieval logs.*

---

## Exercise 4: Daily Plan Quality

### 4.1 Problems with the original plans

Maeve's original high-level daily plan includes four successive activities:

> - **60 min:** walking through Johnson Park  
> - **60 min:** strolling along the park pathways  
> - **60 min:** observing the scenery in Johnson Park  
> - **60 min:** enjoying the quiet atmosphere of the park

This assigns **four hours to near-identical park activities**, creating little variation in goal, location or social opportunity. The original decomposition of "walking to Hobbs Cafe" also repeats navigation actions, sometimes returning to breakfast cleanup after the journey is supposed to have begun. These are problems of repetitive content and inconsistent sequencing, not necessarily incorrect JSON formatting. Source: `simulation/E4_originalplan_gemini_60min/personas/Maeve Millay/bootstrap_memory/scratch.json` (`f_daily_schedule_hourly_org`, `f_daily_schedule`).

### 4.2 Planning rules added

The improved `task_decomp_v3` prompt includes four rules:

1. **Use concrete and observable sub-tasks, avoiding vague descriptions.**
2. **Include realistic transitions between phases when the allocated time permits.**
3. **Include brief breaks when appropriate within a long continuous activity, without changing its total duration.**
4. **Avoid repetitive near-identical steps; make the progression of work coherent.**

The original JSON output format is unchanged. The edit targets **decomposition of an existing task into subtasks**; it does not directly control the separate high-level daily-schedule generator. Exact prompt text: `prompts/task_decomp_v3_original.txt` and `prompts/task_decomp_v3_improved.txt`.

### 4.3 Generated plan using the revised rules

In the improved condition, Bernard's "opening and managing the cafe" is broken down into the following recorded entries:

> - **9 min:** unlocking the café entrance  
> - **4 min:** turning on lights and HVAC systems  
> - **15 min:** powering on espresso machines and grinders  
> - **15 min:** inspecting cleanliness of service stations  
> - **10 min:** counting the cash register float  
> - **20 min:** reviewing inventory levels and restocking supplies  
> - **15 min:** briefing baristas on daily expectations  
> - **15 min:** opening the doors to customers  
> - **30 min:** observing morning rush service flow

The descriptions make progress *observable* and sequence preparation before service. However, the saved high-level schedule for this run also contains two **240-minute** blocks ("opening and managing the cafe" and "monitoring staff and handling operations"), whereas the original-run high-level blocks were mostly 60 minutes. That upstream difference should not be credited to a rule inserted only in `task_decomp_v3`. The decomposition is more explicit in this example, but the whole daily plan is not unambiguously better. Source: both E4 Bernard `scratch.json` files (`f_daily_schedule_hourly_org`, `f_daily_schedule`).

### 4.4 Downstream behavior

| Agent | Conversations: original → improved | Distinct observed actions: original → improved | Mean memory valence: original → improved |
|---|---:|---:|---:|
| Bernard | 3 → 2 | 10 → 7 | +0.07 → −0.06 |
| Dolores | 3 → 1 | 13 → 9 | +0.16 → −0.40 |
| Maeve | 2 → 1 | 11 → 10 | −0.58 → −0.60 |

The revised prompt yields **more concrete local subtasks** but not more social interactions, activity variety or positive memories in the observed hour. This is informative rather than simply a negative result: the decomposition prompt governs one stage in a pipeline, while the initial schedule, movement opportunities and conversations are generated elsewhere. For example, a highly explicit four-hour management block can still occupy Bernard in one location for a long time. Better wording inside a component does not guarantee a better emergent society. The table compares two complete, independently generated trajectories; it measures downstream behavior, not a deterministic causal impact of the prompt alone.

*Evidence: `analysis/E4_planning.csv`, `analysis/evidence.csv`, the E4 scratch files and movement histories.*

---

## General Reflection

**What was most surprising?** The memory bias changed *reflective thought valence* much more consistently than raw event valence: the three biased Dolores runs averaged around −4.5 on thoughts even though event means stayed near neutral. The architecture appears to influence which events are recalled and how they are represented, not just the emotional tone of fresh observations. Equally surprising, Maeve and unbiased Dolores also developed severe negative workplace thoughts; negative content can emerge from ordinary interactions even without the specialized mechanism. In the planning experiment, the more specific revised subtasks did not translate into more social activity, showing that improvements at one layer of the agent system need not propagate beneficially to the whole simulation.

**What would I change for a real deployment?** I would audit *generated memories and their retrieval scores*, not just visible dialogue, because feedback between storage and retrieval can make internal trajectories diverge from apparently neutral events. I would test personality and planning prompts against concrete behavior (instruction-following, schedule coherence and actual interactions), not against whether the text sounds persuasive. I would also hold upstream schedules fixed when evaluating decomposition, measure emotional valence with an independent rater alongside the model's own scores, and separate retrieval weighting from sensory encoding when tuning a bias. Finally, I would budget for repeated treatment runs where long simulations are economical, while maintaining a matched unbiased control for interpretation. The experiments show that the underlying LLM and memory architecture are parts of the behavior being studied, not interchangeable infrastructure.

**Reproducibility:** `python analyze.py` (from the submission root, alongside `simulation/` and `logs/`) regenerates the four analysis tables, one evidence index and both plots. The code extracts conversations from movement snapshots, removes exact repeated transcripts and preserves source paths; its evidence index is a selection aid, not an automated judge of confrontation or intrusion. No live model calls are needed.
