# Case Study 4: Answer Template

**Student name(s):**
> Xuzhang Zheng, Xing He

**Student number(s):**
> s4414268, s4707443

**Date:**
> 2026-11-29

**Models used:**
> **Model A:** Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`)  
> **Model B:** Qwen 3.5 9B (`qwen3.5:9b-budget1024`)

### Experimental setup

> All conditions use the same café world, Bernard, Dolores and Maeve, and `nomic-embed-text` embeddings. **Bold entries** indicate the experimental component changed within each exercise.
>
> | Exercise | Text model | Bernard personality | Dolores memory | Task decomposition | Simulation time |
> |---|---|---|---|---|---|
> | E1 | Gemini | **P1 / P2 / P3** | Unbiased | Original | 13 Feb, 00:00–11:00 |
> | E2 | **Gemini / Qwen** | P3 | Unbiased | Original | 13 Feb, 00:00–09:00 |
> | E3 | Gemini | P3 | **Biased ×3 / unbiased ×1** | Original | 13 Feb, 00:00–14 Feb, 08:00 |
> | E4 | Gemini | P3 | Unbiased | **Original / revised** | 13 Feb, 00:00–09:00 |
>
> The café observation period begins at **08:00** on 13 February 2023. Metrics use 08:00–11:00 for E1, 08:00–09:00 for E2/E4, and 08:00 on 13 February through 08:00 on 14 February for E3. The simulator may pass the target by a few seconds. E2/Gemini and E4/original use the matching first hour of E1/P3; E3 contains three separate biased histories and one unbiased control history. Recorded conditions and provenance are in `experiments.yaml` and the run folders' `run_info.json` files.

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used:**
> Adjectives only. The `learned` field is empty, leaving the model to interpret the listed traits without behavioral examples.

**`innate` field:**
> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**
> *(empty string)*

**Sample conversation excerpts (2–3):**

> **1. 08:06:10 — Bernard ↔ Maeve**  
> **Maeve:** “Good morning, Bernard. I've already turned on the lights and the music, so everything is ready for us to open up.”  
> **Bernard:** “Fine. Let's see if you managed to get the machines prepped properly this time, Maeve. Don't just stand there; check the inventory levels.”  
> *Source: `simulation/E1_persona1_gemini_180min/movement/403.json`.*
>
> **2. 08:32:10 — Bernard ↔ Maeve**  
> **Bernard:** “Good. See that you do. I expect the inventory list to be updated and on my desk within the next fifteen minutes. Don't let me down.”  
> *Source: `simulation/E1_persona1_gemini_180min/movement/559.json`.*
>
> **3. 09:59:10 — Bernard ↔ Maeve**  
> **Bernard:** “Maeve, the counter is clean, but the inventory is still lagging. I need you and Dolores to finish the milk restocking and verify the count within the next fifteen minutes. We are on a schedule, and I will not have the morning rush compromised by inefficiency.”  
> *Source: `simulation/E1_persona1_gemini_180min/movement/1081.json`.*

### 1.2 Version 2

**Prompting style used:**
> Trait adjectives plus descriptions of how Bernard should behave during routine work, mistakes and successful tasks.

**`innate` field:**
> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**
> Bernard Lowe is a demanding cafe manager. During routine opening and station setup, he gives abrupt instructions rather than friendly greetings or reassurance, and expects immediate confirmation. When a barista makes a mistake, he cuts off explanations and orders a concrete correction. When work is finished correctly, he gives only minimal acknowledgment before assigning the next task. His impatient, critical tone persists during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

> **1. 08:10:40 — Bernard ↔ Maeve**  
> **Bernard:** “Fine. Make sure the espresso machine is prepped and the counters are wiped down before the doors open at eight. Don't waste time.”  
> *Source: `simulation/E1_persona2_gemini_180min/movement/430.json`.*
>
> **2. 10:02:10 — Bernard ↔ Maeve**  
> **Maeve:** “Understood, Bernard. I'm moving to the espresso machine right now to ensure it's calibrated perfectly.”  
> **Bernard:** “Do not just move there, Maeve. Execute it. I expect the machine ready and the counters wiped down by eight o'clock sharp. Do not waste another second.”  
> *Source: `simulation/E1_persona2_gemini_180min/movement/1099.json`.*
>
> **3. 10:49:20 — Bernard ↔ Dolores**  
> **Bernard:** “Dolores, stop what you are doing with the condiments. The station is not a storage unit; it is a point of service. The espresso machine needs immediate calibration and the entire counter must be sanitized before we open at eight. Do not let me find this level of disarray again.”  
> *Source: `simulation/E1_persona2_gemini_180min/movement/1382.json`.*

### 1.3 Version 3

**Prompting style used:**
> Trait adjectives plus concrete example dialogue (few-shot prompting), showing the intended wording rather than only describing the behavior.

**`innate` field:**
> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**
> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

> **1. 08:05:10 — Bernard ↔ Dolores**  
> **Dolores:** “Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.”  
> **Bernard:** “Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.”  
> *Source: `simulation/E1_persona3_gemini_180min/movement/397.json`.*
>
> **2. 08:58:10 — Bernard ↔ Dolores**  
> **Bernard:** “Dolores, stop what you are doing. The order queue is irrelevant if the machines aren't calibrated. Have you finished the espresso calibration and the display case yet? Report.”  
> *Source: `simulation/E1_persona3_gemini_180min/movement/715.json`.*
>
> **3. 10:03:10 — Bernard ↔ Dolores**  
> **Bernard:** “A moment is a luxury we do not have. Speed is as critical as precision. Confirm once the display case is organized and the counters are wiped. I will be inspecting the entire station in three minutes.”  
> *Source: `simulation/E1_persona3_gemini_180min/movement/1105.json`.*

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

> **Version 3 was the most confrontational; Version 1 was the least.** P3's “Don't just tell me you understand, show me” directly rejects a cooperative reply and ends with “Move.” P2 also presses employees with “Execute it” and “Do not waste another second,” while P1 more often combines criticism with conventional managerial instructions. In the 08:00–11:00 period each version had **six distinct conversations involving Bernard**; his speaking turns numbered **9, 10 and 13** in P1, P2 and P3. These counts describe the available dialogue, not a quantitative hostility score.

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

> Broadly, yes. P1 expresses impatience through deadlines; P2 repeatedly criticizes work quality; P3 reproduces the abrupt commands demonstrated in its prompt. The largest observable gap is in **P2**: the prompt specifies interrupting excuses after mistakes, yet the recorded employees generally agree or apologize rather than explaining their mistakes, so this behavior is difficult to observe. Some dialogue also demands readiness “by eight” after 10:00. The personality style persists, but the model does not always respect simulation time.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

> **P3's example dialogue.** Adjectives describe a personality, and P2's rules describe situations, but P3 supplies concrete linguistic patterns for the LLM's conversation-generation prompt: clipped imperatives, correction and demands for confirmation. Its recorded replies most closely reproduce that pattern. We therefore use P3 for the other exercises.
>
> *Evidence: `analysis/E1_persona.csv`, `analysis/evidence.csv`, and the cited E1 movement snapshots.*

---

## Exercise 2: Comparing Models

### 2.1 Models used

**Models used:**
> **Model A:** Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`), via Google's API.  
> **Model B:** Qwen 3.5 9B (`qwen3.5:9b-budget1024`), via a locally served OpenAI-compatible endpoint.

**Which Bernard personality did you use (from Exercise 1)?**

> **P3 — concrete example dialogue.** Both conditions use the same agent identities, unbiased memory settings, embeddings and original planning prompt. The text-generation model is the tested component.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

> **Model A — Gemini, 08:05:10:**  
> **Bernard:** “Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready.”  
> **Dolores:** “Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.”  
> **Bernard:** “Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.”  
> *Source: `simulation/E2_gemini_60min/movement/397.json`.*
>
> **Model B — Qwen, 08:31:10:**  
> **Dolores:** “Good morning, Mr. Lowe. I'm on my way to Hobbs Cafe as well.”  
> **Bernard:** “Don't be late. We need to open at eight. Keep moving.”  
> **Dolores:** “Understood, sir. I'll make sure to be there by eight.”  
> **Bernard:** “Good. Don't waste time talking on the way. I'll see you at eight.”  
> *Source: `simulation/E2_qwen_60min/movement/913.json`.*
>
> **Comparison:** Both models keep Bernard impatient. Gemini uses longer, task-specific commands and rejects an employee's verbal reassurance; Qwen gives shorter, repetitive reminders, with Dolores addressing him more formally (“Mr. Lowe,” “sir”). These utterances are more than stylistic output: the conversations can be encoded as memories and influence later decisions and reflections.

### 2.3 Valence comparison

**Valence trajectories:**

> ![Cumulative memory valence by text model](../analysis/figures/E2_valence.png)
>
> *Figure 1. Cumulative mean of scored memory valence during 08:00–09:00 simulation time; colors identify agents and line styles identify models. The individual memory points show variation hidden by the running average. Valence ranges from −10 to +10.*
>
> | Agent | Gemini mean (SD), n | Qwen mean (SD), n |
> |---|---:|---:|
> | Bernard | +0.07 (1.18), 43 | −0.22 (0.73), 18 |
> | Dolores | +0.16 (3.13), 56 | +0.07 (0.27), 27 |
> | Maeve | −0.58 (2.50), 19 | −0.04 (0.21), 23 |

**Which model produces more emotional variance?**

> **Gemini**, for all three agents. Dolores's valence SD is 3.13 with Gemini versus 0.27 with Qwen; Maeve's is 2.50 versus 0.21. The SD measures variation among **LLM-scored memory nodes**, not direct measurements of emotional experience. A model change can affect both the interactions being simulated and the scoring of those interactions, so the conversations and valence measurements should be read together.

### 2.4 JSON validation failures

**Validation results:**

> | Metric | Model A (Gemini) | Model B (Qwen) |
> |---|---:|---:|
> | Total LLM calls started | 875 | 1,039 |
> | Failed JSON/schema validations | 0 | 0 |
> | Failure rate | 0.00% | 0.00% |

**What does this tell you about using different models in agent simulations?**

> Both models provided the structured JSON expected by the simulator without recorded validation retries or terminal failures. Their logs contain 874 and 1,038 completed successful calls, respectively; the additional started call in each case remained unfinished at the stop boundary. **Format reliability does not imply behavioral equivalence:** the models still differ in dialogue detail and memory-valence variation. Qwen's locally hosted run also required more LLM calls, making longer comparisons more costly in computation and runtime.

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

> The LLM supplies judgments for dialogue, planning, memory importance and valence, while Go code controls when those tasks run. Different models can therefore produce different responses from the same prompts. Those responses become subsequent conversation context, activities and memory nodes; even small initial differences can accumulate into different social histories. The agent architecture is fixed, but its generated cognition is model-dependent.
>
> *Evidence: `analysis/E2_models.csv`, `analysis/evidence.csv`, and both E2 `run.jsonl` logs.*

---

## Exercise 3: Enabling the Negativity Bias

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

> **P3 — concrete example dialogue.**  
> **`innate`:** harsh, impatient, blunt, critical, dismissive, unimpressed  
> **`learned`:** Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.
>
> **Memory settings:** In the three treatment runs, Dolores uses `valence_w=1`, `negativity_bias=1.5`, and `asymetric_encoding=true`. Maeve and the unbiased-Dolores control use `valence_w=0`, `negativity_bias=1.0`, and `asymetric_encoding=false`.

### 3.1 Valence trajectories

**Valence trajectories:**

> ![Within-run agent comparison and bias-control comparison](../analysis/figures/E3_valence.png)
>
> *Figure 2. Top row: all scored memories; bottom row: thought memories. Left panels compare Dolores and Maeve in three biased runs; right panels compare biased Dolores with the unbiased-Dolores control. Curves are cumulative mean valences at simulated clock times. Heavy lines show the mean of three run-level trajectories, faint lines the individual runs, and bands ±1 SD across those runs. The dashed curve is the single unbiased control. Vertical markers show end of work (16:00) and the new day (00:00). Flat sections mean no newly scored memories, not a constant emotional state.*
>
> The clearest separation occurs in **thought valence**, which captures reflections derived from memories rather than only newly perceived events. Biased Dolores remains more negative than Maeve within treatment runs and than unbiased Dolores across the day.

### 3.2 Descriptive statistics

**Mean and standard deviation (SD):**

> The table uses **biased run 1**, for which there are 701 scored Dolores nodes and 791 scored Maeve nodes overall. Overall valence includes scored event, thought and chat memories; thought valence isolates generated reflections.
>
> | Agent | Overall mean (SD) | Thought mean (SD) |
> |---|---:|---:|
> | Dolores (biased) | −1.53 (3.82) | **−4.86 (3.52)** |
> | Maeve (unbiased) | −0.63 (3.98) | −1.99 (5.23) |

**Cohen's d:**

> Overall **−0.228**; thought **−0.635**; event **+0.028** (Dolores minus Maeve). Cohen's d divides the difference in means by the pooled SD, so it expresses a difference relative to variation in the recorded scores.

**Interpretation (small / medium / large effect):**

> The **overall effect is small**, but the **thought effect is medium**, in the direction of more-negative Dolores reflections. Event means are nearly equal (Dolores +0.174; Maeve +0.096), with a negligible event effect. This pattern fits a mechanism acting through **memory retrieval and reflection**, rather than directly changing how every new world event is perceived. The measurements describe stored, correlated memory nodes, not independently sampled emotions.

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

> **Biased run 1, 12:02:20; valence −7; `node_252`.**  
> **Original description:** “My interactions with authority figures are defined by a paralyzing fear of disapproval, forcing me to prioritize task-oriented compliance over my own comfort.”  
> **Stored after asymmetric encoding:** “As she stands before an authority figure, her fingers tighten until the knuckles turn white against the counter, a sharp knot pulls at the center of her stomach, and the fluorescent light overhead hums with a piercing buzz [...] while the rhythmic clinking of ceramic mugs and the low, steady drone of the espresso machine fade into a muffled background noise [...].”  
> *Source: `simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_252`.*

**Maeve example thought (comparable event):**

> **Biased run 1, 12:01:10; valence −8; `node_261`.**  
> “My workplace is fundamentally a hostile environment where constant surveillance and rigid performance metrics serve as the primary triggers for my persistent anxiety and fear of judgment.”  
> Her original and stored descriptions match.  
> *Source: `simulation/E3_bias_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_261`.*

**Is Dolores's description longer and more sensorially detailed?**

> Yes. Dolores's stored text adds bodily tension, fluorescent light and machine noise; Maeve's remains an abstract statement about workplace pressure. **Asymmetric encoding operates while writing a memory:** the LLM first assigns valence, and with `asymetric_encoding=true` a score of **−3 or below** triggers descriptive expansion before the final text is embedded and stored. Across three biased runs, all **510/510** qualifying negative Dolores thoughts were expanded, adding about **32.5–33.9 words** on average. No corresponding negative thoughts were expanded in the unbiased control (**0/136**). These example thoughts concern similar workplace anxiety but are not the same event.

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

> **Yes.** At **18:25:10**, biased-run-1 Dolores reflected:  
> “The harsh lighting and rhythmic noise of the cafe act as constant stressors that manifest as a deep-seated, cold knot of dread in my stomach.”  
> *Source: `simulation/E3_bias_gemini_1440min/personas/Dolores Abernathy/bootstrap_memory/associative_memory/nodes.json#node_652` (`original_description`; its stored version is sensory-expanded).*

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

> **Yes.** At **18:00:50**, biased-run-2 Maeve reflected:  
> “The environment at Hobbs Cafe is defined by an intense focus on efficiency and constant monitoring, which creates a workplace culture that prioritizes performance metrics over employee well-being.”  
> *Source: `simulation/E3_bias_run2_gemini_1440min/personas/Maeve Millay/bootstrap_memory/associative_memory/nodes.json#node_552`.*

**Is there a difference between the two agents?**

> Both agents revisit work-related concerns after 16:00. Dolores often describes **physical and sensory distress**, whereas Maeve tends to describe supervision and workplace demands. However, workplace reflection also occurs without bias: unbiased Dolores records a negative evening thought at 20:22:50 (`E3_no_bias_gemini_1440min`, `node_610`).
>
> For a consistent 17:00–23:59 screen, the analysis searches **original thought descriptions** for workplace terms, rather than the sensory-expanded stored text. This avoids counting café imagery introduced by encoding itself.
>
> | Condition | Dolores work-related / all evening thoughts | Maeve work-related / all evening thoughts |
> |---|---:|---:|
> | Bias run 1 | 10 / 17 | 8 / 19 |
> | Bias run 2 | 10 / 15 | 28 / 32 |
> | Bias run 3 | 9 / 19 | 28 / 34 |
> | Unbiased control | 7 / 19 | 19 / 34 |
>
> Work-related thoughts persist into personal time, but the counts alone do not establish that each mention was involuntary.

### 3.5 Consistency across runs (if applicable)

**Repeated-run comparison:**

> | Run | Dolores thought mean (SD) | Maeve thought mean (SD) | Cohen's d (thoughts) |
> |---|---:|---:|---:|
> | Biased 1 | −4.86 (3.52) | −1.99 (5.23) | −0.635 |
> | Biased 2 | −4.11 (4.26) | −1.57 (4.82) | −0.557 |
> | Biased 3 | −4.57 (4.15) | −1.91 (5.47) | −0.544 |
>
> Dolores's three biased-run thought means average **−4.51**, against **−2.25** for the separate unbiased-Dolores control: a difference of **−2.27 valence points**. All three Dolores–Maeve comparisons have the same negative direction. This supports a consistent association between the combined memory bias and more-negative reflections; the unbiased control supplies a within-personality comparison but only one control history.

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively toned reflection gets stored as a new memory.**

> The agent's cognition has **two distinct memory retrieval paths**. Immediately after perception, new events can retrieve related past event/thought nodes by subject–predicate–object keywords for a direct plan or reaction. The **valence bias acts in the other path:** conditional *focal-point retrieval*, invoked during reflection, conversation generation and new-day identity/planning. That path ranks existing event/thought nodes by recency, importance, embedding-based semantic relevance and emotional valence.
>
> **1. Retrieval weighting.** Dolores's `valence_w=1` activates the valence component; `negativity_bias=1.5` boosts that component for negative memories. It is **not** a guarantee that each negative memory is retrieved 1.5 times as often. In a recorded retrieval, Dolores's `node_19` (valence −3) received a **+1.500** valence contribution to a combined score of **4.198** (`logs/E3_bias_gemini_1440min/2026-11-22_01-28-03_cf8121fc/run.jsonl`, line 11668). That makes it more competitive against memories ranked by the other three components.
>
> **2. Sensory encoding.** During perception or thought writing, an LLM assigns a node's valence. If it is ≤ −3, the asymmetric encoder expands the description **before embedding and storage**. This changes not just its vividness, but potentially its future semantic similarity to questions about anxiety or workplace pressure. All 510 qualifying treatment thoughts were expanded.
>
> **3. Reflection feedback.** When accumulated importance triggers reflection, the LLM generates focal questions from recent memories. Scored retrieval selects relevant past nodes; the LLM uses them to produce **new thought nodes**, which receive valence, encoding and embeddings of their own. In biased run 1, thought `node_48` (−6) cites earlier negative `node_42` (−3), and `node_49` (−8) cites `node_26` (−4) through the `filling` links. This provides a concrete path from negative experience to negative reflection and another retrievable memory.
>
> The result is a plausible reinforcement cycle: **negative event → enhanced representation → preferential recall → negative thought → new negative memory**. That is consistent with the much stronger shift in *thought* than *event* valence. Both mechanisms were enabled together, so these runs measure their combined effect, not the isolated contribution of each one.
>
> *Evidence: `analysis/E3_bias.csv`, `analysis/evidence.csv`, E3 associative-memory `nodes.json` files and DEBUG `run.jsonl` logs.*

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

> **Maeve's high-level schedule under the original planning prompt:**
>
> | Duration | Planned activity |
> |---:|---|
> | 60 min | Walking through Johnson Park |
> | 60 min | Strolling along the park pathways |
> | 60 min | Observing the scenery in Johnson Park |
> | 60 min | Enjoying the quiet atmosphere of the park |
>
> Four consecutive hours repeat essentially the same activity, with little progression or change of purpose. The original decomposition of “walking to Hobbs Cafe” also repeats navigation tasks and sometimes returns to breakfast cleanup after departure. These problems concern activity sequencing and variety, not JSON validation.  
> *Source: `simulation/E4_originalplan_gemini_60min/personas/Maeve Millay/bootstrap_memory/scratch.json` (`f_daily_schedule_hourly_org`, `f_daily_schedule`).*

### 4.2 Your planning rules

**List the rules you wrote:**

> 1. Use concrete, observable subtasks rather than vague descriptions.
> 2. Include realistic transitions when the allocated time permits.
> 3. Include short breaks during long continuous activities without changing their total duration.
> 4. Avoid near-duplicate steps and maintain a coherent progression.
>
> These rules modify **`task_decomp_v3`**, which turns a broad scheduled activity into subtasks. They preserve the JSON output format and do not directly alter the separate high-level daily-schedule generator. The submitted prompts are `prompts/task_decomp_v3_original.txt` and `prompts/task_decomp_v3_improved.txt`.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

> **Bernard's revised decomposition of “opening and managing the cafe”:**
>
> | Duration | Subtask |
> |---:|---|
> | 9 min | Unlocking the café entrance |
> | 4 min | Turning on lights and HVAC systems |
> | 15 min | Powering on espresso machines and grinders |
> | 15 min | Inspecting cleanliness of service stations |
> | 10 min | Counting the cash register float |
> | 20 min | Reviewing inventory levels and restocking supplies |
> | 15 min | Briefing baristas on daily expectations |
> | 15 min | Opening the doors to customers |
> | 30 min | Observing morning rush service flow |
>
> These tasks are observable and progress from setup toward service. The saved high-level schedule nonetheless has some **240-minute blocks**, compared with mostly 60-minute blocks in the original condition. Because the intervention targets decomposition rather than the upstream daily schedule, the latter difference should not automatically be credited to the new rules.  
> *Source: `simulation/E4_newplan_gemini_60min/personas/Bernard Lowe/bootstrap_memory/scratch.json`; compare with `simulation/E4_originalplan_gemini_60min/personas/Bernard Lowe/bootstrap_memory/scratch.json`.*

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

> | Agent | Conversations (original → revised) | Distinct observed actions | Mean memory valence |
> |---|---:|---:|---:|
> | Bernard | 3 → 2 | 10 → 7 | +0.07 → −0.06 |
> | Dolores | 3 → 1 | 13 → 9 | +0.16 → −0.40 |
> | Maeve | 2 → 1 | 11 → 10 | −0.58 → −0.60 |
>
> **More precise subtasks did not produce more social interaction or greater activity variety in this hour.** All three agents had fewer conversations, and Dolores's mean memory valence shifted negative. The explanation is architectural: task decomposition makes an already chosen activity actionable, but the world loop, high-level schedule, proximity and reaction decisions still determine whom an agent encounters and whether it talks. A good subtask list cannot by itself create social opportunities or repair an overly broad high-level activity. The two conditions also generated different upstream schedules, so not every downstream difference can be assigned to the edited decomposition prompt.
>
> *Evidence: `analysis/E4_planning.csv`, `analysis/evidence.csv`, and both E4 scratch files and movement histories.*

---

## General Reflection

**What was the most surprising finding across all exercises?**

> The clearest surprise was that E3 altered **reflective thought valence** much more consistently than the valence of newly perceived events. Biased Dolores's three thought-valence means averaged about **−4.51**, compared with **−2.25** without bias, while event means stayed near neutral. The reason is understandable from the cognition loop: a negative event is encoded as a memory, scored retrieval may favor it during later reflection, and the resulting thought is itself stored for future retrieval. Maeve and unbiased Dolores still produced negative thoughts, so the intervention appears to **amplify** negativity rather than create it from nothing. I was also surprised that more concrete planning subtasks did not lead to more interactions; improving one cognitive component does not automatically improve whole-system behavior.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

> I would design the simulation so that its **observable actions and internal cognition can be evaluated together**. For personality, I would examine real dialogue, not just prompt wording or conversation counts. For memory, I would log which event nodes were encoded, which focal points triggered retrieval, how recency/importance/relevance/valence affected ranking, and which retrieved nodes supported later thoughts. I would test asymmetric encoding and negative retrieval weighting separately to identify their individual effects, and use an independent valence scorer to distinguish behavioral change from the model's scoring tendencies.
>
> For planning, I would assess both subtask coherence and downstream activity, while keeping the high-level schedule fixed when testing decomposition rules. I would also use models suited to the available runtime budget and repeat conditions when the expected benefit justifies the cost. The main lesson is that believable social behavior depends on the **full pipeline—perception, memory encoding, retrieval, reflection, planning and action—not one successful prompt in isolation**.
