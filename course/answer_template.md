# Case Study 4: Answer Template

**Student name(s):** Xuzhang Zheng, Xing He  
**Student number(s):** s4414268, s4707443  
**Date:** 2026-11-29  
**Models used:** Model A: Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`) | Model B: Qwen 3.5 9B (`qwen3.5:9b-budget1024`)

### Experimental setup

All simulations use the same café world, three agents, and `nomic-embed-text` embeddings. **Bold entries** mark the component varied in each exercise; all other settings are held fixed within the comparison.

| Exercise | Text model | Bernard personality | Dolores memory | Task decomposition | Simulation time |
|---|---|---|---|---|---|
| E1 | Gemini | **P1 / P2 / P3** | Unbiased | Original | 00:00–11:00 (×3) |
| E2 | **Gemini / Qwen** | P3 | Unbiased | Original | 00:00–09:00 (×2) |
| E3 | Gemini | P3 | **Bias on (×3) / off (×1)** | Original | 00:00–08:00 (+1 day; ×4) |
| E4 | Gemini | P3 | Unbiased | **Original / revised** | 00:00–09:00 (×2) |

All clocks start on **13 February 2023**. The café observation period starts at **08:00**; results use 08:00–11:00 for E1, 08:00–09:00 for E2/E4, and 08:00 on 13 February to 08:00 on 14 February for E3. The simulation may advance slightly beyond a target time before stopping. E2/Gemini and E4/original reuse the matching first hour of E1/P3; E3 has three separate biased histories and one unbiased control history. Exact configurations and provenance are recorded in `experiments.yaml` and the run folders' `run_info.json` files.

---

## Exercise 1: Shaping Agent Personalities

The three versions keep Bernard's `innate` adjectives identical, isolating the effect of how his `learned` instructions are presented.

### 1.1 Version 1

**Prompting style used:** Trait adjectives only.

**`innate` field:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned` field:** Empty (`""`).

**Sample conversation excerpts (2–3):**

1. **08:06:10, to Maeve:** “Fine. Let's see if you managed to get the machines prepped properly this time, Maeve. Don't just stand there; check the inventory levels.” (`simulation/E1_persona1_gemini_180min/movement/403.json`)
2. **08:32:10, to Maeve:** “I expect the inventory list to be updated and on my desk within the next fifteen minutes. Don't let me down.” (`simulation/E1_persona1_gemini_180min/movement/559.json`)
3. **09:59:10, to Maeve:** “Maeve, the counter is clean, but the inventory is still lagging. I need you and Dolores to finish the milk restocking and verify the count within the next fifteen minutes.” (`simulation/E1_persona1_gemini_180min/movement/1081.json`)

### 1.2 Version 2

**Prompting style used:** Full behavioral descriptions with situational rules.

**`innate` field:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned` field:**

> Bernard Lowe is a demanding cafe manager. During routine opening and station setup, he gives abrupt instructions rather than friendly greetings or reassurance, and expects immediate confirmation. When a barista makes a mistake, he cuts off explanations and orders a concrete correction. When work is finished correctly, he gives only minimal acknowledgment before assigning the next task. His impatient, critical tone persists during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

1. **08:10:40, to Maeve:** “Fine. Make sure the espresso machine is prepped and the counters are wiped down before the doors open at eight. Don't waste time.” (`simulation/E1_persona2_gemini_180min/movement/430.json`)
2. **10:02:10, to Maeve:** “Maeve, the register drawer organization is inefficient. Stop what you are doing and focus on the espresso machine calibration; it needs to be flawless before we open.” (`simulation/E1_persona2_gemini_180min/movement/1099.json`)
3. **10:49:20, to Dolores:** “The station is not a storage unit; it is a point of service. The espresso machine needs immediate calibration and the entire counter must be sanitized before we open at eight.” (`simulation/E1_persona2_gemini_180min/movement/1382.json`)

### 1.3 Version 3

**Prompting style used:** Concrete example dialogue (few-shot style).

**`innate` field:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned` field:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

1. **08:05:10, to Dolores:** “Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.” (`simulation/E1_persona3_gemini_180min/movement/397.json`)
2. **08:58:10, to Dolores:** “The order queue is irrelevant if the machines aren't calibrated. Have you finished the espresso calibration and the display case yet? Report.” (`simulation/E1_persona3_gemini_180min/movement/715.json`)
3. **10:03:10, to Dolores:** “A moment is a luxury we do not have. Speed is as critical as precision. Confirm once the display case is organized and the counters are wiped. I will be inspecting the entire station in three minutes.” (`simulation/E1_persona3_gemini_180min/movement/1105.json`)

### 1.4 Analysis

| 08:00–11:00 | P1 adjectives | P2 behavioral prose | P3 example dialogue |
|---|---:|---:|---:|
| Distinct conversations involving Bernard | 6 | 6 | 6 |
| Bernard's speaking turns | 9 | 10 | 13 |

**Which version produced the most confrontational Bernard? Which produced the least?**

**P3 is most confrontational:** Bernard challenges compliance, gives clipped imperatives, and demands immediate reports. **P1 is least explicitly confrontational:** he is stern but often gives ordinary supervisory instructions. P2 lies between them, with repeated criticism of work quality. The turn counts provide context, not a numerical hostility score.

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

All versions broadly match the requested impatience, but the model often expresses hostility as task pressure instead of outright rudeness. P2's instruction to interrupt excuses is hard to observe because few recorded exchanges involve a clear excuse following a mistake. There are also clock errors, such as demands to prepare for an 08:00 opening after 10:00; persona consistency does not guarantee temporal consistency.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

**P3.** Its sample utterances give the model a concrete linguistic pattern—short commands, corrective language and demands for confirmation—rather than merely naming traits. This appears to overcome the model's default cooperative style more effectively than adjectives or abstract behavioral rules. We therefore use P3 in the subsequent exercises.

*Evidence: `analysis/E1_persona.csv`, `analysis/evidence.csv`, and the three E1 `movement/` histories.*

---

## Exercise 2: Comparing Models

### 2.1 Models used

- **Model A:** Gemini 3.1 Flash-Lite, accessed through Google's API.
- **Model B:** Qwen 3.5 9B, accessed through a locally served OpenAI-compatible endpoint.

**Which Bernard personality did you use (from Exercise 1)?** **P3 — concrete example dialogue.** Both conditions use the same agents, persona prompts, original task decomposition, unbiased memory settings and `nomic-embed-text` embeddings; only the text model changes.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

**Model A excerpt — Gemini, 08:05:10** (`simulation/E2_gemini_60min/movement/397.json`):

> **Bernard:** Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready.  
> **Dolores:** Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.  
> **Bernard:** Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.

**Model B excerpt — Qwen, 08:31:10** (`simulation/E2_qwen_60min/movement/913.json`):

> **Dolores:** Good morning, Mr. Lowe. I'm on my way to Hobbs Cafe as well.  
> **Bernard:** Don't be late. We need to open at eight. Keep moving.  
> **Dolores:** Understood, sir. I'll make sure to be there by eight.  
> **Bernard:** Good. Don't waste time talking on the way. I'll see you at eight.

**Your analysis:** Both models preserve Bernard's impatient tone. Gemini produces a longer exchange around specific tasks and confirmation; Qwen uses shorter, repetitive commands, while Dolores replies more formally (“sir”). Because these conversations enter the agents' subsequent context, the text model changes not only style but also the material available for future memories and decisions.

### 2.3 Valence comparison

![Model comparison of cumulative memory valence](../analysis/figures/E2_valence.png)

*Figure 1. The curves are cumulative means of stored memory-valence scores at successive simulated clock times (08:00–09:00); dots show individual scores. Colors identify agents, while line style identifies the text model. The fixed valence scale is −10 to +10.*

| Agent | Gemini mean (SD), n | Qwen mean (SD), n |
|---|---:|---:|
| Bernard | +0.07 (1.18), 43 | −0.22 (0.73), 18 |
| Dolores | +0.16 (3.13), 56 | +0.07 (0.27), 27 |
| Maeve | −0.58 (2.50), 19 | −0.04 (0.21), 23 |

**Which model produces more emotional variance?**

**Gemini**, for all three agents, particularly Dolores and Maeve. Qwen's recorded valence values cluster close to zero. This can reflect both the different events generated and different valence-scoring tendencies of the models; it measures variability in **stored memory scores**, not human-like emotional intensity. The individual points and SDs reveal variation that cumulative means alone can obscure.

### 2.4 JSON validation failures

| | Model A: Gemini | Model B: Qwen |
|---|---:|---:|
| Total LLM calls started | 875 | 1,039 |
| Failed JSON/schema validations | 0 | 0 |
| Failure rate | **0%** | **0%** |

**What does this tell you about using different models in agent simulations?**

Both models generated structured outputs without any recorded JSON/schema retry events or terminal failures. Their logs contain 874 and 1,038 completed successful calls, respectively; one unfinished call in each log reflects the simulation's stop boundary, not a validation error. Valid JSON therefore does not imply equivalent behavior: model choice still changes dialogue and emotional scoring.

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

The language model is part of the simulator's behavioral mechanism: it determines dialogue, plans and memory-related judgments. The resulting social trajectories and scored valence can therefore differ even when prompts and architecture are fixed. The Qwen run also used more calls to cover one hour, making longer local-model comparisons less economical in the available computing setup.

*Evidence: `analysis/E2_models.csv`, `analysis/evidence.csv`, and the two E2 execution logs.*

---

## Exercise 3: Enabling the Negativity Bias

The treatment changes two mechanisms: **valence-weighted retrieval**, which gives negative memories greater retrieval priority, and **asymmetric sensory encoding**, which expands stored descriptions of sufficiently negative memories (valence ≤ −3). Dolores has `valence_w=1`, `negativity_bias=1.5`, and `asymetric_encoding=true` in the three treatment runs. Maeve remains unbiased (`0`, `1.0`, `false`); the separate unbiased Dolores control uses the same standard settings.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

**P3. `innate`:** `harsh, impatient, blunt, critical, dismissive, unimpressed`

**`learned`:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

### 3.1 Valence trajectories

![Dolores–Maeve and biased–unbiased valence comparison](../analysis/figures/E3_valence.png)

*Figure 2. Top: all memory types; bottom: thoughts. Left: Dolores versus Maeve in three biased runs. Right: biased Dolores versus one unbiased Dolores control. Each point is the cumulative mean within its run at the simulated time shown. Heavy lines are averages across the three biased histories; the shaded region is ±1 SD across those histories; faded lines show individual runs. The dashed curve is the unbiased control. Vertical markers indicate the 16:00 end of work and 00:00 start of the next day. Flat segments indicate periods with no newly scored memories.*

The strongest contrast appears in **thought valence**. Biased Dolores remains markedly more negative than Maeve within the treatment runs and than unbiased Dolores across the day. The curves represent accumulating memory tone, not an instantaneous mood; nighttime plateaus reflect sparse memory creation.

### 3.2 Descriptive statistics

The memory's signed valence measures recorded positive/negative tone; its **mean** measures direction, **SD** measures dispersion, and **Cohen's d** standardizes the Dolores–Maeve mean difference by their pooled SD. The table uses biased run 1; the three-run comparison follows in §3.5.

| Agent (biased run 1) | Overall valence, mean (SD) | Thought valence, mean (SD) |
|---|---:|---:|
| Dolores (neg. bias) | −1.53 (3.82) | **−4.86 (3.52)** |
| Maeve (control) | −0.63 (3.98) | −1.99 (5.23) |

**Cohen's d:** Overall **−0.228**; events **+0.028**; thoughts **−0.635** (Dolores minus Maeve).

**Interpretation (small / medium / large effect):** The thought effect is **medium**, toward more-negative Dolores memories, whereas the overall effect is small and the event effect negligible. This concentration in reflective thoughts fits a bias acting through remembered and reinterpreted experiences rather than simply making every new event negative.

### 3.3 Thought description comparison

**Dolores example thought (negative memory)** — biased run 1, 12:02:20, valence −7 (`simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_252`):

> **Original:** My interactions with authority figures are defined by a paralyzing fear of disapproval, forcing me to prioritize task-oriented compliance over my own comfort.
>
> **Stored:** As she stands before an authority figure, her fingers tighten until the knuckles turn white against the counter, a sharp knot pulls at the center of her stomach, and the fluorescent light overhead hums with a piercing buzz [...] while the rhythmic clinking of ceramic mugs and the low, steady drone of the espresso machine fade into a muffled background noise [...].

**Maeve example thought (comparable event)** — 12:01:10, valence −8 (`simulation/E3_bias_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_261`):

> My workplace is fundamentally a hostile environment where constant surveillance and rigid performance metrics serve as the primary triggers for my persistent anxiety and fear of judgment.

**Is Dolores's description longer and more sensorially detailed?**

Yes. Her rewritten thought includes muscle tension, fluorescent light and machine noise; Maeve's description remains unchanged. Across the three treatment runs, **510/510** Dolores thoughts with valence ≤ −3 were lengthened, by about **32.5–33.9 words** on average. In unbiased Dolores, **0/136** corresponding thoughts were rewritten. This directly reflects the asymmetric encoder's threshold and behavior, even though the two example thoughts are not exactly the same event.

### 3.4 Memory intrusion check

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

**Yes.** At 18:25:10 in biased run 1, Dolores recorded:

> “The harsh lighting and rhythmic noise of the cafe act as constant stressors that manifest as a deep-seated, cold knot of dread in my stomach.”

Source: `simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_652` (`original_description`; its stored version is sensory-expanded).

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

**Yes.** At 18:00:50 in biased run 2, Maeve recorded:

> “The environment at Hobbs Cafe is defined by an intense focus on efficiency and constant monitoring, which creates a workplace culture that prioritizes performance metrics over employee well-being.”

Source: `simulation/E3_bias_run2_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_552`.

**Is there a difference between the two agents?**

Both recall workplace stress after 16:00. Dolores's biased version adds more vivid bodily and sensory details, but workplace recall is not unique to her: even unbiased Dolores has a negative 20:22:50 reflection (`E3_no_bias_gemini_1440min`, `node_610`). For a reproducible 17:00–23:59 screen, work-related candidates are identified from **original** thought text, avoiding false increases caused by the encoder's added café imagery:

| Condition | Dolores work-related / evening thoughts | Maeve work-related / evening thoughts |
|---|---:|---:|
| Bias run 1 | 10 / 17 | 8 / 19 |
| Bias run 2 | 10 / 15 | 28 / 32 |
| Bias run 3 | 9 / 19 | 28 / 34 |
| Unbiased control | 7 / 19 | 19 / 34 |

This supports persistence of work-related reflection, not a claim that every mention represents an involuntary intrusion.

### 3.5 Consistency across runs (if applicable)

| Run | Dolores thought valence, mean (SD) | Maeve thought valence, mean (SD) | Cohen's d (thoughts) |
|---|---:|---:|---:|
| Bias run 1 | −4.86 (3.52) | −1.99 (5.23) | −0.635 |
| Bias run 2 | −4.11 (4.26) | −1.57 (4.82) | −0.557 |
| Bias run 3 | −4.57 (4.15) | −1.91 (5.47) | −0.544 |

The three biased-run Dolores means average **−4.51**, versus **−2.25** for the separate unbiased-Dolores control (a **−2.27-point** difference). All three Dolores–Maeve effects have the same negative direction. This supports a repeatable combined-bias effect on reflective thoughts; the unbiased condition was tested once, so it has no across-run variability estimate.

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed?**

**Retrieval:** A memory with negative valence receives a bonus under the biased score. For example, Dolores's `node_19` (valence −3) contributes **+1.500** valence-score units to a final retrieval score of **4.198** (`logs/E3_bias_gemini_1440min/2026-11-22_01-28-03_cf8121fc/run.jsonl:11668`). This makes negative material more competitive with memories scored by recency, relevance and importance.

**Encoding:** Once a negative memory is stored, sensory expansion makes that representation more vivid. All 510 qualifying treatment thoughts were expanded, including the example in §3.3.

**Reflection:** New negative thoughts can cite earlier negative memories in their `filling` links: in run 1, `node_48` (−6) cites `node_42` (−3), while `node_49` (−8) cites `node_26` (−4). Together these observations suggest a feedback mechanism: **negative memory → preferential retrieval → negative reflection → newly stored negative memory**. This fits the pronounced thought-valence shift. Retrieval weighting and encoding were enabled together, so their individual contributions are not separately estimated.

*Evidence: `analysis/E3_bias.csv`, `analysis/evidence.csv`, the E3 `nodes.json` files, and DEBUG retrieval logs.*

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

Maeve's original high-level schedule lists four successive one-hour blocks:

> - **60 min:** walking through Johnson Park  
> - **60 min:** strolling along the park pathways  
> - **60 min:** observing the scenery in Johnson Park  
> - **60 min:** enjoying the quiet atmosphere of the park

**Problem:** Four hours of near-identical park activities create little variation in purpose or opportunity for interaction. The original decomposition of “walking to Hobbs Cafe” also repeats navigation tasks and sometimes returns to breakfast cleanup after departure. These reflect weak sequencing and redundant content, not JSON validation errors. Source: `simulation/E4_originalplan_gemini_60min/personas/Maeve Millay/bootstrap_memory/scratch.json` (`f_daily_schedule_hourly_org`, `f_daily_schedule`).

### 4.2 Your planning rules

List the rules you wrote:

1. Use concrete, observable subtasks rather than vague descriptions.
2. Include realistic transitions when the allocated time permits.
3. Include short breaks during long continuous activities without changing their total duration.
4. Avoid near-duplicate steps and maintain a coherent progression.

The modification applies to `task_decomp_v3`; it preserves the JSON output format and does not directly change the separate high-level daily-schedule generator. Exact prompt comparison: `prompts/task_decomp_v3_original.txt` and `prompts/task_decomp_v3_improved.txt`.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

Bernard's revised decomposition of “opening and managing the cafe” includes:

> - **9 min:** unlocking the café entrance  
> - **4 min:** turning on lights and HVAC systems  
> - **15 min:** powering on espresso machines and grinders  
> - **15 min:** inspecting cleanliness of service stations  
> - **10 min:** counting the cash register float  
> - **20 min:** reviewing inventory levels and restocking supplies  
> - **15 min:** briefing baristas on daily expectations  
> - **15 min:** opening the doors to customers  
> - **30 min:** observing morning rush service flow

The revised subtasks are specific, observable and sequenced from setup to service. However, the saved high-level plan also contains **240-minute** blocks, unlike the mostly 60-minute original plan. Since the edit targeted decomposition, that upstream schedule difference is not necessarily a consequence of the new rules. Source: both E4 Bernard `scratch.json` files.

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

| Agent | Conversations (original → revised) | Distinct observed actions | Mean memory valence |
|---|---:|---:|---:|
| Bernard | 3 → 2 | 10 → 7 | +0.07 → −0.06 |
| Dolores | 3 → 1 | 13 → 9 | +0.16 → −0.40 |
| Maeve | 2 → 1 | 11 → 10 | −0.58 → −0.60 |

The new rules produce more concrete local tasks, but **not more conversations, activity variety or positive memory valence** during the measured hour. Decomposition governs only part of the agent's planning pipeline: a precise subtask list cannot repair a long, repetitive high-level activity block or independently create social opportunities. The two trajectories also differ in generated upstream schedules, so the downstream contrast should not be attributed entirely to the prompt change.

*Evidence: `analysis/E4_planning.csv`, `analysis/evidence.csv`, and both E4 scratch files and movement histories.*

---

## General Reflection

**What was the most surprising finding across all exercises?**

The negativity bias affected **reflective thought valence** much more consistently than event valence: biased Dolores averaged about −4.5 on thoughts across three runs even though event means stayed near neutral. Maeve and unbiased Dolores could also develop strongly negative thoughts, which suggests the bias amplifies an existing tendency rather than creating all negativity. A second surprise was that the more specific planning decomposition did not generate more interactions. Improving one internal component does not necessarily improve the simulated society as a whole.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

I would audit stored memories and retrieval scores alongside visible dialogue, because feedback in memory can shape behavior over many hours. I would test personality prompts against observed speech, hold upstream schedules fixed when evaluating decomposition, and separate retrieval weighting from sensory encoding to measure their individual effects. I would also calibrate valence using an independent scorer and budget for repeated runs where feasible. These experiments show that the model and memory architecture are part of the phenomenon being measured, not interchangeable infrastructure.

*Reproducibility:* Running `python analyze.py` from the project root (beside `simulation/` and `logs/`) regenerates the analysis CSVs and figures. The script deduplicates recorded conversation snapshots, preserves source references and selects candidate excerpts for human interpretation; it does not automatically judge hostility or memory intrusion.
