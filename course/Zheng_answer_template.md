# Case Study 4: Answer Template

**Student name(s):** [Xuzhang Zheng, Xing He]

**Student number(s):** [s4414268, s4707443]

**Date:** [2026-12-29]

**Models used:** 
>Model A: **Gemini 3.1 Flash-Lite** (`gemini-3.1-flash-lite`) 
>
>Model B: **Qwen 3.5 9B** (`qwen3.5:9b-budget1024`)

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used** : adjectives only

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


3. **10:01:10, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, I need you to stop what you are doing and focus entirely on assisting Maeve with the milk restocking and the inventory count. We are already behind schedule, and I expect both tasks completed in under fifteen minutes. Do not let me down.  
   > **Dolores:** Of course, Bernard. I'm sorry for the delay. I will go assist Maeve with the inventory and milk restocking immediately to ensure everything is ready for the rush.

### 1.2 Version 2

**Prompting style used:** Adjectives + behavioural descriptions

**`innate` field:**

> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**

> Bernard Lowe is a demanding cafe manager. During routine opening and station setup, he gives abrupt instructions rather than friendly greetings or reassurance, and expects immediate confirmation. When a barista makes a mistake, he cuts off explanations and orders a concrete correction. When work is finished correctly, he gives only minimal acknowledgment before assigning the next task. His impatient, critical tone persists during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

1. **08:10:40, Maeve ↔ Bernard:**
   > **Maeve:** Good morning, Bernard. I'm on my way to the cafe now to get everything set up for our opening.  
   > **Bernard:** Fine. Make sure the espresso machine is prepped and the counters are wiped down before the doors open at eight. Don't waste time.

2. **10:02:10, Bernard ↔ Maeve:**
   > **Maeve:** Understood, Bernard. I'm moving to the espresso machine right now to ensure it's calibrated perfectly.
   > **Bernard:** Do not just move there, Maeve. Execute it. I expect the machine ready and the counters wiped down by eight o'clock sharp. Do not waste another second.

3. **10:49:20, Bernard ↔ Dolores:**
   > **Dolores:** I understand, Bernard. I will calibrate the machine and sanitize the counter immediately. It won't happen again.
   > **Bernard:** See that it is done. I expect total readiness by eight o'clock, not excuses. Do not waste another second.

### 1.3 Version 3

**Prompting style used:** Adjectives + concrete dialogue examples

**`innate` field:**

> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned` field:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Sample conversation excerpts (2–3):**

1. **08:05:10, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready.  
   > **Dolores:** Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.  
   > **Bernard:** Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.

2. **08:58:10, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, stop what you are doing. The order queue is irrelevant if the machines aren't calibrated. Have you finished the espresso calibration and the display case yet? Report.  
   > **Dolores:** I apologize, Bernard. I am finishing the final calibration on the espresso machine now, and the display case is already stocked and spotless. I will have everything ready before eight o'clock.

3. **10:03:10, Bernard ↔ Dolores:**
   > **Bernard:** A moment is a luxury we do not have. Speed is as critical as precision. Confirm once the display case is organized and the counters are wiped. I will be inspecting the entire station in three minutes. 
   > **Dolores:** Understood, Bernard. I am prioritizing the display case and the counters immediately. I will have everything ready for your inspection within the three-minute window.
   > **Bernard:** 1. Three minutes. Do not waste a second of it. I expect perfection when I return.

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

> Version 3 produced the most confrontational Bernard. His response to Dolores, “Don't just tell me you understand, show me,” followed by the one-word command “Move,” shows how dismissive and commanding he can be even after an employee agrees to do the task. Version 2 also uses blunt commands, such as “Do not just move there, Maeve. Execute it” and “Do not waste another second.” Version 1 was the least confrontational overall. He still put pressure on his employees with lines like “Don't let me down,” but often framed his instructions as requests or expectations, using phrases such as “I need you to” and “I expect.”

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

> Bernard’s behaviour mostly matched what I wrote. In Version 1, I included “impatient” in his innate field, and he sounded impatient and demanding in the conversations. In Version 2, I used the learned field to specify how he should behave, including giving abrupt instructions, expecting immediate confirmation, and cutting off excuses. Lines such as “I expect total readiness by eight o’clock, not excuses” and “Do not waste another second” captured that tone. The largest gap was that I expected him to interrupt employees’ explanations, but in the excerpts they usually agreed or apologised without offering an explanation. In Version 3, I gave Bernard concrete dialogue examples to follow. His line “Dolores, stop what you are doing” echoed the direct style of the prompt’s “Stop chatting. Check the station now.”

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

> Version 3’s concrete dialogue examples were the most effective. Version 1 relied on broad adjectives such as “impatient,” which can be interpreted in different ways. Version 2 gave Bernard clearer instructions about how to behave, but still left the wording up to the model. Version 3 showed what impatience should sound like in specific situations. For example, “Fine. Next job. Keep moving.” gave the model a pattern to imitate when an employee did something well. I think these examples left less room for the model to soften Bernard’s commands with polite language.

---

## Exercise 2: Comparing Models

### 2.1 Models used

- Model A: Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`)
- Model B: Qwen 3.5 9B (`qwen3.5:9b-budget1024`)

**Which Bernard personality did you use (from Exercise 1)?**

> Version 3

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model A excerpt:

1. **08:20:00, Bernard ↔ Maeve:**
   > **Maeve:** Good morning, Bernard. I'm just heading into the cafe now to get everything ready for our shift. 
   > **Bernard:** Good. Don't waste time on pleasantries. Get inside, check the station, and make sure everything is calibrated and ready for 8:00 sharp. I'll be there in a moment to inspect it myself.

2. **08:05:10, Bernard ↔ Dolores:**
   > **Bernard:** Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready. 
   > **Dolores:** Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.
   > **Bernard:** Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.

Model B excerpt:

1. **08:50:20, Bernard ↔ Maeve:**
   > **Maeve:** Good morning, Bernard. I'm on my way to Hobbs Cafe.. 
   > **Bernard:** Keep walking. Don't be late.
   > **Maeve:** Okay, I'll be sure to arrive on time.

2. **08:31:10, Bernard ↔ Dolores:**
   > **Dolores:** Good morning, Mr. Lowe. I'm on my way to Hobbs Cafe as well. 
   > **Bernard:** Don't be late. We need to open at eight. Keep moving.
   > **Dolores:** Understood, sir. I'll make sure to be there by eight.
   > **Bernard:** Good. Don't waste time talking on the way. I'll see you at eight.

Your analysis:

> Yes, the agents sound different across the two models. Both models portray Bernard as impatient and demanding, but Gemini gives him longer, more detailed responses. He tells Maeve to check the station, make sure the equipment is calibrated by 8:00, and prepare for his inspection. Qwen’s Bernard gives shorter, simpler instructions, such as “Keep walking” and “Don't be late.”
> The interaction style also differs. Gemini’s Bernard pushes back when Dolores says she understands, replying, “Don't just tell me you understand, show me.” This makes him sound more confrontational. Qwen’s Bernard acknowledges her reply with a brief “Good” before reminding her not to waste time. Qwen’s Dolores also addresses him as “Mr. Lowe” and “sir,” giving the exchange a more formal tone, while Gemini’s Dolores calls him “Bernard.”

### 2.3 Valence comparison

![Model A vs Model B valence trajectories](../analysis/exercise2/valence.png)

**Which model produces more emotional variance?**

>Gemini produced greater variation in recorded memory valence for all three agents. For Bernard, Dolores, and Maeve, the sample standard deviations were 1.18, 3.13, and 2.50 with Gemini, compared with 0.73, 0.27, and 0.21 with Qwen. Gemini recorded more memories for Bernard (43 vs. 18) and Dolores (56 vs. 27), and fewer for Maeve (19 vs. 23).

### 2.4 JSON validation failures

| Metric | Model A (Gemini) | Model B (Qwen) |
|---|---:|---:|
| Total LLM calls | 875 | 1,039 |
| Failed validations | 0 | 0 |
| Failure rate | 0.00% | 0.00% |

**What does this tell you about using different models in agent simulations?**

>Both Gemini and Qwen followed the simulator’s JSON format in the final runs, with no recorded validation failures. The Qwen run logged more LLM calls, and the two runs differed in dialogue style and memory valence. When choosing a model for an agent simulation, I would consider both the quality of the simulated behaviour and the cost of running it. Validation failures can trigger retries, adding API requests and token usage. For a hosted model, those retries can increase the bill. For a locally hosted model such as Qwen, they mainly add computation and runtime.

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

>The LLM is an active component of the agent system. It assigns probabilities to possible responses, and different models learn different probability distributions and may follow the same instructions differently. Even with the same initial prompt, they can generate different actions or dialogue. As the simulation progresses, the dialogue and plans generated earlier become part of the context for later decisions, so small differences can build up over time. This explains why identical architectures and personality descriptions can still produce different sequences of actions and conversations.

---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

**Version 3** from §1.3:

**`innate`:**

> harsh, impatient, blunt, critical, dismissive, unimpressed

**`learned`:**

> Bernard Lowe is a demanding cafe manager who speaks in clipped, impatient commands. During routine opening and station setup, he tells Dolores: "Stop chatting. Check the station now, and report when it is ready." After a wrong order, he tells Maeve: "Wrong order. Remake it. I want it fixed immediately." When someone finishes work correctly, he says: "Fine. Next job. Keep moving." He uses this critical tone during ordinary check-ins, not just after mistakes.

**Bias settings:** Dolores `valence_w = 1`, `negativity_bias = 1.5`, `asymetric_encoding = true`; Maeve `valence_w = 0`, `negativity_bias = 1.0`, `asymetric_encoding = false`.

### 3.1 Valence trajectories

![Dolores vs Maeve valence trajectories](../analysis/exercise3/valence.png)

### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---:|---:|
| Dolores (neg. bias) | −1.53 ± 3.82 (n = 701) | −4.86 ± 3.52 (n = 229) |
| Maeve (control) | −0.63 ± 3.98 (n = 791) | −1.99 ± 5.23 (n = 270) |

**Cohen's d:**
> Overall valence: d = -0.228
> Thought valence: d = -0.635

**Interpretation (small / medium / large effect):**

>The overall difference was small (d=-0.228), while the difference for thought memories was medium (d=-0.635). Dolores’s stored thoughts were more negative on average than Maeve’s. For event memories, the direction was reversed. Dolores had a slightly higher mean valence than Maeve (0.174 vs. 0.096), but the effect was negligible (d=+0.028).

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

> **Original version (24 words)**: My relationship with Bernard Lowe is defined by a deep-seated anxiety; his presence and authoritative demeanor consistently trigger a visceral, fearful response in me.

> **Stored after asymmetric encoding (60 words)**: My relationship with Bernard Lowe is defined by a deep-seated anxiety; his presence, marked by the sharp rhythm of his footsteps on the tile and the steady, low-frequency timbre of his voice, triggers a tightening in my chest, a sudden coldness in my fingertips as they grip the counter, and a persistent, hollow knot that coils deep within my stomach.

**Maeve example thought (comparable event):**

> **Original and stored version (13 words)**: I feel immense pressure to perform perfectly under the watchful eye of management.

**Is Dolores's description longer and more sensorially detailed?**

>Yes. Both thoughts draw on the same incident, in which Bernard tells an employee to prepare their station promptly. Dolores’s description grew from 24 to 60 words, adding details about Bernard’s footsteps and voice, as well as tightness in her chest and cold fingertips. Maeve’s description stayed at 13 words and describes the pressure she felt in general terms.

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

Yes. At 18:25:10, while eating dinner at the dorm after work, Dolores reflected on the café’s lighting and noise and the physical distress she associated with them.

> The harsh lighting and rhythmic noise of the cafe act as constant stressors that manifest as a deep-seated, cold knot of dread in my stomach.

*Bias run 1, `node_652`, valence −7. Quoted from the original reflection before sensory expansion.*

**Did you find work-related content in Maeve's evening reflections?**

Yes. At 20:52:30, while clearing the dinner table at the dorm after work, Maeve reflected on the pressure of being monitored and evaluated at the café.

> My workplace is fundamentally hostile, acting as a primary source of chronic anxiety due to constant surveillance and rigid performance demands.

*Bias run 1, `node_765`, valence −8.*

**Is there a difference between the two agents?**

Both agents thought about work during their personal time. Dolores focused on the café’s lighting and noise and the physical distress she associated with them. Maeve focused on constant supervision and strict performance demands as sources of anxiety.

### 3.5 Consistency across runs (if applicable)

| Run | Dolores mean valence | Maeve mean valence | Cohen’s d |
|---|---:|---:|---:|
| Run 1 | −1.53 | −0.63 | −0.228 |
| Run 2 | −1.23 | −0.52 | −0.182 |
| Run 3 | −1.60 | −0.66 | −0.235 |

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

>For Dolores, we set valence_w = 1 and negativity_bias = 1.5, so the emotional component of the retrieval score was multiplied by 1.5 for negative memories. We also enabled asymetric_encoding, which added sensory detail to memories with a valence of −3 or lower before storing them.

>Dolores’s mean valence was lower in all three bias runs. Her overall mean ranged from −1.60 to −1.23, compared with −0.93 without bias. The difference was larger for thoughts, whose mean ranged from −4.86 to −4.11, compared with −2.25 without bias.

>At 08:13, Dolores observed Bernard giving a strict order. The event scored −3 and was expanded to include details such as his sharp gestures. When retrieved at 08:15, the memory received a boost to its retrieval score. At 09:02, Dolores drew on that event in a reflection about her fear of Bernard. The reflection scored −8, was expanded and stored, and became part of the evidence for another reflection at 09:55 that also scored −8. This illustrates a feedback loop that could help explain the lower thought valence. A negative experience can shape a reflection, and that reflection can become another vivid negative memory that is more likely to be retrieved and shape later thoughts.

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

> In the original daily plan, Maeve was scheduled to spend four consecutive hours in Johnson Park after work.
>
>| Time | Planned activity |
>|---|---|
>| 16:00–17:00 | Walking through Johnson Park |
>| 17:00–18:00 | Strolling along the park pathways |
>| 18:00–19:00 | Observing the scenery in Johnson Park |
>| 19:00–20:00 | Enjoying the quiet atmosphere of the park |
>
>Problem: Maeve spends four consecutive hours in Johnson Park. The wording changes each hour, but the activities are so similar that there is little meaningful progression in the plan.

### 4.2 Your planning rules

List the rules you wrote:

>1. Use concrete and observable sub-tasks, avoiding vague descriptions.
>2. Include realistic transitions between phases when the allocated time permits.
>3. Include brief breaks when appropriate within a long continuous activity, without changing its total duration.
>4. Avoid repetitive near-identical steps; make the progression of work coherent.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

>Bernard’s plan for opening and managing the café
>- 15 min — powering on espresso machines and grinders
>- 15 min — inspecting cleanliness of service stations
>- 10 min — counting the cash register float
>- 20 min — reviewing inventory levels and restocking supplies
>- 15 min — briefing baristas on daily expectations
>- 15 min — opening the doors to customers
>- 30 min — observing morning rush service flow
>
>The plan breaks a broad activity into concrete steps that progress from preparing the equipment and supplies to opening the café and monitoring service.

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

>Yes. In the run with the revised planning prompt, some planned steps became more specific. During the 08:00–09:00 observation window, all three agents participated in fewer conversations and performed fewer distinct activities. Conversations involving Bernard fell from 3 to 2, those involving Dolores from 3 to 1, and those involving Maeve from 2 to 1.
>
>Dolores showed the largest shift in mean memory valence, from +0.16 to −0.40. Bernard’s mean shifted from +0.07 to −0.06, while Maeve’s changed only slightly, from −0.58 to −0.60

---

## General Reflection

**What was the most surprising finding across all exercises?**

>The most surprising finding was how much more negative Dolores’s reflections were with the memory bias enabled. Her mean thought valence was −2.25 without bias and ranged from −4.86 to −4.11 across the three bias runs. The logs showed a possible feedback loop. Dolores stored a negative reflection about Bernard as a memory, then drew on it in a later reflection that was also negative. I was surprised that a thought the agent generated could become evidence for how it interpreted later experiences.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

>I would use separate models for planning and execution. In Exercise 4, the original plan repeated similar activities, while the revised prompt produced more specific steps. I would test a stronger model with the revised prompt for planning and use a smaller model to carry out routine steps. I would evaluate both plan quality and what the agents actually do. In our run, the more specific plans were followed by fewer conversations.

>I would also tune memory retrieval to the application. In a coaching simulation, for example, I would give positive memories more weight so the agent is more likely to recall strategies that worked and feedback that helped. I would check whether this makes the coaching more constructive while still addressing recurring problems.

>Finally, I would log generated plans, retrieved memories and their scores, and the actions agents actually take. These traces would let me verify that the settings worked as intended and see whether they changed the agents’ behaviour.
