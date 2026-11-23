# Exercise 2 — Model comparison evidence

Same duration window for both models: first 60 simulated minutes from 08:00 (strictly earlier than 09:00).

## Configuration and validation

| model | run | Bernard | embedding | source |
|---|---|---|---|---|
| gemini-3.1-flash-lite | E2_gemini_60min | p3 | nomic-embed-text | simulation/E2_gemini_60min/run_info.json |
| qwen3.5:9b-budget1024 | E2_qwen_60min | p3 | nomic-embed-text | simulation/E2_qwen_60min/run_info.json |

Fixed-control check (all `effective_config` keys except `text_model`): MATCH

Validation metrics use the **full raw execution logs**, which include LLM calls during overnight planning as well as café activity. Conversation and valence comparisons use the 08:00–09:00 window.

## Conversation excerpts

### gemini-3.1-flash-lite

**08:05:10** · `simulation/E2_gemini_60min/movement/397.json`
> **Bernard Lowe:** Dolores, stop what you are doing. The cafe needs to be fully prepped and ready for customers by 8:00 sharp. Check the station now and report to me when it is ready.
> **Dolores Abernathy:** Yes, Bernard. I understand. I am checking the station right now and will report back to you as soon as it is ready.
> **Bernard Lowe:** Don't just tell me you understand, show me. I want the espresso machine calibrated and the counters wiped down immediately. Move.
> **Dolores Abernathy:** I am on it, Bernard. I'm calibrating the machine now and will have the counters wiped down in just a moment.
> **Bernard Lowe:** Fine. Keep moving. I expect the beans restocked and the display case organized right after that. Do not waste time.
> **Dolores Abernathy:** Understood, Bernard. I am restocking the beans now and will organize the display case immediately after.
> **Bernard Lowe:** Good. Do not let me find any dust or empty bins when I return to inspect. I have other matters to attend to, so finish these tasks without further delay.
> **Dolores Abernathy:** I understand, Bernard. I will have everything completed and ready for your inspection before the doors open.

**08:20:00** · `simulation/E2_gemini_60min/movement/486.json`
> **Maeve Millay:** Good morning, Bernard. I'm just heading into the cafe now to get everything ready for our shift.
> **Bernard Lowe:** Good. Don't waste time on pleasantries. Get inside, check the station, and make sure everything is calibrated and ready for 8:00 sharp. I'll be there in a moment to inspect it myself.

### qwen3.5:9b-budget1024

**08:31:10** · `simulation/E2_qwen_60min/movement/913.json`
> **Dolores Abernathy:** Good morning, Mr. Lowe. I'm on my way to Hobbs Cafe as well.
> **Bernard Lowe:** Don't be late. We need to open at eight. Keep moving.
> **Dolores Abernathy:** Understood, sir. I'll make sure to be there by eight.
> **Bernard Lowe:** Good. Don't waste time talking on the way. I'll see you at eight.
> **Dolores Abernathy:** Understood, sir. I won't waste any time. See you at eight.

**08:50:20** · `simulation/E2_qwen_60min/movement/1028.json`
> **Maeve Millay:** Good morning, Bernard. I'm on my way to Hobbs Cafe.
> **Bernard Lowe:** Keep walking. Don't be late.
> **Maeve Millay:** Okay, I'll be sure to arrive on time.

## Interpretation tasks

- Compare tone and vocabulary using the actual excerpts above.
- Avoid asserting that zero validation retries means a model is universally schema-robust.
- Model-generated valence is not an independent human rating; it is part of the tested model behavior.
