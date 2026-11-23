# Case Study 4: Answer Template — v1 (evidence-backed draft)

**Student name(s):** [Fill in]

**Student number(s):** [Fill in]

**Date:** [Fill in on submission]

**Models used:** Model A: **Gemini 3.1 Flash-Lite** (`gemini-3.1-flash-lite`) | Model B: **Qwen 3.5 9B** (`qwen3.5:9b-budget1024`)

> **Draft status:** This is a first version completed from `E1-E4_outputs.zip` and the reproduced outputs of `analyze.py`. Review and personalize the interpretation before submission. Unless stated otherwise, Exercise 1/2/4 observations cover **08:00–09:00 simulated time**, Exercise 3 **08:00–12:00**. The model logs include pre-opening LLM calls. Both models in Exercise 2 use the `nomic-embed-text` embedding model via the same local endpoint. The Gemini condition in Exercise 2 and the original-plan condition in Exercise 4 are copies of `E1_persona3_gemini_60min`, not independent simulation replications.

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used:** Short trait adjectives only.

**`innate` field:**

> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**

> *(empty string)*

**Sample conversation excerpts (2–3):**

1. **08:06:10, Bernard ↔ Maeve:**
   > **Maeve:** Good morning, Bernard. I've already turned on the lights and the music, so everything is ready for us to open up.  
   > **Bernard:** Fine. Let's see if you managed to get the machines prepped properly this time, Maeve. Don't just stand there; check the inventory levels.

2. **08:32:10, Bernard ↔ Maeve:**
   > **Bernard:** Maeve, stop what you're doing for a moment. I need you to verify the current inventory levels and ensure the milk supply is fully restocked before the morning rush begins. We cannot afford any delays today.  
   > **Maeve:** Of course, Bernard. I'm on it right now. I'll make sure everything is fully stocked and ready before the first customers arrive.  
   > **Bernard:** Good. See that you do. I expect the inventory list to be updated and on my desk within the next fifteen minutes. Don't let me down.

3. **08:51:10, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, you're just in time. We're behind schedule. I need you to get behind the counter immediately and assist Maeve with the inventory and milk restocking. We cannot afford any delays before the morning rush.  
   > **Dolores:** Understood, Bernard. I'll get right to it and assist Maeve with the milk inventory immediately.

**Sources:** `simulation/E1_persona1_gemini_60min/run_info.json`; `simulation/E1_persona1_gemini_60min/movement/403.json`, `559.json`, `673.json` (file paths under `E1-E4_outputs.zip`). Full deduplicated selection: `analysis/exercise1/conversations.md`.

### 1.2 Version 2

**Prompting style used:** Behavioral descriptions in prose, without example quotations.

**`innate` field:**

> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**

> Bernard Lowe is a demanding cafe manager. During routine opening and station setup, he gives abrupt instructions rather than friendly greetings or reassurance, and expects immediate confirmation. When a barista makes a mistake, he cuts off explanations and orders a concrete correction. When work is finished correctly, he gives only minimal acknowledgment before assigning the next task. His impatient, critical tone persists during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

1. **08:10:40, Maeve ↔ Bernard:**
   > **Maeve:** Good morning, Bernard. I'm on my way to the cafe now to get everything set up for our opening.  
   > **Bernard:** Fine. Make sure the espresso machine is prepped and the counters are wiped down before the doors open at eight. Don't waste time.

2. **08:17:30, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, pick up the pace. We have a lot to get ready before eight o'clock and I expect the cafe to be fully operational the moment we unlock those doors.  
   > **Dolores:** I understand, Bernard. I'm moving as quickly as I can and I'll be ready to start the setup the moment we arrive.  
   > **Bernard:** Good. See that you are. I expect the station to be prepped without delay once we're inside.

**Evidence limitation:** Only **two distinct Bernard conversations** occur in the matched hour; additional distinct conversations should not be invented to reach three excerpts.

**Sources:** `simulation/E1_persona2_gemini_60min/run_info.json`; `simulation/E1_persona2_gemini_60min/movement/430.json`, `471.json`; `analysis/exercise1/conversations.md`.

### 1.3 Version 3

**Prompting style used:** Concrete dialogue examples specifying the same broad managerial behaviors as Version 2.

**`innate` field:**

> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

1. **08:05:10, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready.  
   > **Dolores:** Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.  
   > **Bernard:** Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.

2. **08:20:00, Maeve ↔ Bernard:**
   > **Maeve:** Good morning, Bernard. I'm just heading into the cafe now to get everything ready for our shift.  
   > **Bernard:** Good. Don't waste time on pleasantries. Get inside, check the station, and make sure everything is calibrated and ready for 8:00 sharp. I'll be there in a moment to inspect it myself.

3. **08:58:10, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, stop what you are doing. The order queue is irrelevant if the machines aren't calibrated. Have you finished the espresso calibration and the display case yet? Report.  
   > **Dolores:** I apologize, Bernard. I am finishing the final calibration on the espresso machine now, and the display case is already stocked and spotless. I will have everything ready before eight o'clock.  
   > **Bernard:** Fine. See that you do. I expect the counters wiped and the beans restocked immediately after. Don't waste another second.

**Sources:** `simulation/E1_persona3_gemini_60min/run_info.json`; `simulation/E1_persona3_gemini_60min/movement/397.json`, `486.json`, `715.json`; `analysis/exercise1/conversations.md`.

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

In this one-hour sample, **Version 3** shows the clearest *persistent* confrontation: Bernard starts interactions with imperatives, interrupts routine politeness, insists on immediate proof of work and repeats terse commands. Version 2 supplies the **least forceful recorded evidence**, although it also has the smallest sample (two conversations, three Bernard utterances), so I cannot confidently rank the underlying personalities from these runs alone. Version 1 is notably more abrasive than a neutral manager despite using only adjectives, sometimes adding distrust ("this time") and pressure ("Don't let me down"). In the matched 08:00–09:00 interval, Bernard has **4 / 2 / 3 distinct conversations** and **7 / 3 / 7 speaking turns** for Versions 1 / 2 / 3. Conversation frequency is not a confrontation score.

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

There is recognizable alignment across all three variants: he demands quick action, prioritizes preparation and offers little warmth. Version 3 is closest to its intended phrasing ("Check the station now"; "Fine. Keep moving"). The gap is clearest in **Version 2**, whose prompt specifies interrupting excuses, critical reactions to mistakes, and minimal praise, but the recorded dialogue mostly shows routine deadline-setting without a genuine mistake or interrupted explanation. Even Version 3 remains largely operational rather than openly insulting; the generated conversations often return to practical café tasks and compliant replies. This is also a limitation of the observed situations, not only of the model's adherence.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

**Concrete dialogue examples (Version 3)** were the most effective *in the available sample*: they specify the verbal form of the intended style, not merely its abstract label. The adjectives-only baseline also generated sharp commands, so the comparison is not absolute. Instruction-tuned models often favor cooperative, socially acceptable dialogue; specific examples can make a conflicting fictional role easier to enact while still leaving a gap between an abrasive persona description and actual hostile behavior. This aligns with the course guide's observation that generative agents can be "overly cooperative." The conclusion is **suggestive**, not a general proof from only three runs.

**Data:** `analysis/exercise1/persona_counts.csv` and `analysis/exercise1/conversations.md`.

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

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

**Version 3** from §1.3:

**`innate`:**

> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned`:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Bias settings:** Dolores `valence_w = 1`, `negativity_bias = 1.5`, `asymetric_encoding = true`; Maeve `valence_w = 0`, `negativity_bias = 1.0`, `asymetric_encoding = false`.

**Configuration paths:** `simulation/E3_bias_gemini_240min/personas/{Dolores Abernathy,Maeve Millay}/bootstrap_memory/scratch.json`.

### 3.1 Valence trajectories

![Dolores vs Maeve valence trajectories](../analysis/exercise3/valence.png)

*Figure source: `analysis/exercise3/valence.png` (08:00–12:00; stored memory valence).* The plotted memory scores are discrete, model-produced measures, so the curves are descriptive rather than clinical psychological measurements.

### 3.2 Descriptive statistics

| Agent | Overall valence, mean (sample SD), n | Thought valence, mean (sample SD), n |
|---|---:|---:|
| **Dolores (negative bias)** | **−1.84 (3.68), n=220** | **−4.68 (3.55), n=74** |
| **Maeve (control)** | **−0.76 (3.91), n=242** | **−0.80 (5.33), n=87** |

**Cohen's d (Dolores minus Maeve):** Overall **−0.284**; **thoughts −0.842**. For additional context, **events +0.131** and chats −0.080.

**Interpretation (small / medium / large effect):** By conventional descriptive benchmarks, the overall difference is **small**, while the difference for *thought memories* is **large**, with Dolores's stored thoughts substantially more negative. In contrast, event memory scores have a small difference in the opposite direction (Dolores −0.377 versus Maeve −0.743). The stronger thought effect is consistent with differences in reflective processing, but **does not establish that the architectural bias alone caused the difference**: Dolores and Maeve also have different base personas and the memories within a single simulation are correlated.

**Sources:** `analysis/exercise3/statistics.csv`, `analysis/exercise3/effect_sizes.csv`.

### 3.3 Thought description comparison

**Dolores example thought (negative memory; 11:35:50, valence −4):**

> **Original (16 words):** Dolores Abernathy Dolores Abernathy noted that Bernard Lowe expects a full inventory report within three minutes.
>
> **Stored after asymmetric encoding (71 words):** Dolores Abernathy felt a sharp, cold knot tighten in the pit of her stomach as she watched Bernard Lowe tap his watch face with a rhythmic, metallic click, his steady gaze pinning her to the spot while the hum of the cafe refrigerator seemed to grow deafeningly loud against the sudden heat rising into her cheeks and the slight tremor in her fingertips as she gripped the edge of the counter.

Source: `simulation/E3_bias_gemini_240min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_214`.

**Maeve example thought (similar work-pressure theme; 11:18:20, valence −7):**

> My workplace is a high-pressure environment characterized by constant surveillance, which is the primary driver of my anxiety and fear of judgment.

This is both Maeve's original and stored text (**22 words**); source: `simulation/E3_bias_gemini_240min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_217`.

**Is Dolores's description longer and more sensorially detailed?**

**Yes, for these examples and in aggregate.** Dolores's stored description adds bodily sensations (tight stomach, shaking fingertips), visual focus, the sound of a watch and refrigerator, and warmth in her cheeks; Maeve's text is an abstract summary of pressure and fear. Among all negative thought records with valence ≤ −3, **62/62 Dolores thoughts were expanded**, increasing from an average **25.24 to 56.92 words** (+31.68), whereas **0/46 Maeve thoughts were expanded** (20.87 words both before and after). The examples are comparable by *theme and nearby time*, not guaranteed to concern the same external event. The word-count result alone would not establish sensory detail, which is why the quoted language matters.

**Sources:** `analysis/exercise3/description_lengths.csv`; `analysis/exercise3/memory_evidence.md` (also contains two additional evidence pairs).

### 3.4 Memory intrusion check

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

> **Simulation was too short to observe off-duty reflections.** The recorded experiment stopped at about 12:00, before work ended (approximately 16:00).

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

> **Simulation was too short to observe off-duty reflections.**

**Is there a difference between the two agents?**

The available record does not permit an evening comparison. Midday negative thoughts exist for both agents, but they cannot substitute for off-duty memory-intrusion evidence.

### 3.5 Consistency across runs (if applicable)

| Run | Dolores overall mean valence | Maeve overall mean valence | Cohen's d (overall) |
|---|---:|---:|---:|
| Run 1 | −1.84 | −0.76 | −0.284 |
| Run 2 | Not run | Not run | — |
| Run 3 | Not run | Not run | — |

Only **one completed independent E3 simulation** is in the supplied results. Reused baseline folders in other exercises do not count as replications. An additional successful E3 run would be required to assess consistency.

### 3.6 Tracing the mechanism

The memory bias has **two distinct interventions**. First, for sufficiently negative material, asymmetric encoding expands a compact description into a detailed bodily/sensory memory; the word-count and example comparison above directly show that this occurred. Second, valence-weighted retrieval makes negative memories more competitive alongside recency, importance and relevance. In Dolores's DEBUG retrieval logs, for example:

- At **08:15:10**, negative memory `node_19` (valence −3) has a **1.500 valence contribution** and final retrieval score **4.440**.
- At **11:33:10**, negative memory `node_95` (valence −8) has **1.500 valence contribution** and final score **4.251**.

The stored thought graph also shows a possible reinforcement path: negative `node_42` (09:00, valence −3) is referenced by later negative `node_48` (09:02, valence −6). Similarly, `node_26` (08:16, valence −4) is referenced by `node_49` (09:02, valence −8), which describes increasingly anxious reactions to Bernard. In such a system, an emotionally charged event can be expanded and preferentially retrieved, contribute to a negative reflection, and be written back into memory as a new negative node that can enter future retrieval. This is a **plausible feedback mechanism consistent with the recorded score components and links**. The logs do not prove that any specific reflection would not have been generated without the bias; that would require a matched counterfactual or repeated trials.

**Source paths:** `logs/E3_bias_gemini_240min/2026-11-22_01-28-03_cf8121fc/run.jsonl` (retrieval entries near lines 11671 and 44525), plus `simulation/E3_bias_gemini_240min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_48` and `#node_49`; see `analysis/exercise3/memory_evidence.md`.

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
5. *(No fifth rule was added.)*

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

The most surprising contrast is that the negativity-bias intervention created a **large difference in negative reflective thoughts** (thought-valence d ≈ −0.84, and 62/62 negative Dolores thoughts expanded) without a similarly large effect on **all memories** (overall d ≈ −0.28; event d ≈ +0.13). This shows why inspecting memory type and the causal mechanism is more informative than citing one overall average. I was also surprised that adding sensible planning rules did not automatically improve the simulated day: the improved-run Bernard schedule included 240-minute blocks and fewer recorded conversations. Both findings caution against assuming that local prompt or memory improvements necessarily produce globally improved social behavior.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

I would separate the model, memory and planning interventions with stronger controls. Specifically, I would (1) repeat each condition with fixed starting state and documented model/embedding versions; (2) use the *same underlying persona* with bias switched on versus off when estimating the causal effect of memory architecture; (3) evaluate dialogue and valence with an independent rubric or annotator instead of relying only on the tested LLM's own scoring; (4) test task-decomposition prompts on fixed activity inputs and validate timing, transitions and break constraints mechanically; and (5) preserve retrieval logs, model-failure records and configuration fingerprints. These measures follow directly from the observed differences in dialogue, memory scores, description expansion and the mixed plan-quality results.

---

## File provenance / reviewer checklist

- **Input:** `E1-E4_outputs.zip`. All paths beginning `simulation/`, `logs/`, or `prompts/` above refer to files *inside this input ZIP* (or its extracted folder).
- **Analysis:** generated with `analyze.py`; `analysis/` in this bundle contains exact reproduced results from that input, including both PNG figures.
- **Simulation reuse:** `E2_gemini_60min` and `E4_originalplan_gemini_60min` were copied from the `E1_persona3_gemini_60min` run; these are not independent trials.
- **Review before submitting:** supply student name, student number and submission date; verify the first-person judgments and excerpt selection; add any reflections from your own review. The archive has no off-duty Exercise 3 run, so none is claimed.
