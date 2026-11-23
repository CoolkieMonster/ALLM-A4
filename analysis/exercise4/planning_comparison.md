# Exercise 4 — Original vs improved planning

Both runs use 08:00–09:00 as their behavior analysis window.

Fixed-control check (all `effective_config` keys except `planning_sha256`): MATCH

**Caution:** the edited `task_decomp_v3` prompt changes the decomposition of long activities, NOT the upstream daily-plan generator. Different high-level schedules are not direct proof of prompt improvement.

## Exact prompt changes

Original: `prompts/task_decomp_v3_original.txt`

Improved: `prompts/task_decomp_v3_improved.txt`

```diff
--- prompts/task_decomp_v3_original.txt
+++ prompts/task_decomp_v3_improved.txt
@@ -57,6 +57,12 @@
     - Do NOT include the word "is".
     - Do NOT include a subject or full sentence.
 
+**Additional plan-quality rules:**
+7.  Use concrete and observable sub-tasks, avoiding vague descriptions.
+8.  Include realistic transitions between phases when the allocated time permits.
+9.  Include brief breaks when appropriate within a long continuous activity, without changing its total duration.
+10.  Avoid repetitive near-identical steps; make the progression of work coherent.
+
 ### OUTPUT FORMAT
 Return exactly one JSON object.
 Do not include markdown fences.
```

## Measurable plan and behavioral differences

| condition | agent | broad_blocks | broad_max_min | decomposed_blocks | decomposed_max_min | conversation_count | observed_actions | mean_valence |
|---|---|---|---|---|---|---|---|---|
| originalplan | Bernard Lowe | 16 | 60.00 | 37 | 60.00 | 3 | 10 | 0.07 |
| originalplan | Dolores Abernathy | 16 | 60.00 | 42 | 60.00 | 3 | 13 | 0.16 |
| originalplan | Maeve Millay | 16 | 60.00 | 40 | 60.00 | 2 | 11 | -0.58 |
| newplan | Bernard Lowe | 6 | 240.00 | 26 | 240.00 | 2 | 7 | -0.06 |
| newplan | Dolores Abernathy | 15 | 60.00 | 37 | 60.00 | 1 | 9 | -0.40 |
| newplan | Maeve Millay | 16 | 60.00 | 40 | 60.00 | 1 | 10 | -0.60 |

Counts describe two different stochastic runs, not a paired replay of identical high-level schedules.

## Bernard Lowe — saved schedules

### originalplan — `E4_originalplan_gemini_60min`

Source: `simulation/E4_originalplan_gemini_60min/personas/Bernard Lowe/bootstrap_memory/scratch.json`

**Original broad daily-plan blocks** (from `f_daily_schedule_hourly_org`):

- 420 min — sleeping
- 60 min — completing the morning routine
- 60 min — walking to Hobbs cafe
- 60 min — managing cafe operations and inspecting barista stations
- 60 min — monitoring customer service and correcting staff errors
- 60 min — overseeing cafe workflow and inventory check
- 60 min — having a quick lunch in the back office
- 60 min — managing cafe operations and reviewing service speed
- 60 min — supervising the afternoon rush and directing staff
- 60 min — finalizing cafe operations before closing time
- 60 min — closing the cafe and walking home
- 60 min — relaxing and decompressing after a demanding shift
- 60 min — preparing for the evening and tidying up the apartment
- 60 min — planning the next day's cafe schedule
- 60 min — eating dinner
- 60 min — winding down and reading in silence
- 60 min — winding down for the night
- 60 min — sleeping

**Detailed/decomposed schedule excerpt** (from `f_daily_schedule`; first 18 non-sleeping entries):

- 5 min — completing the morning routine (waking up and getting out of bed)
- 10 min — completing the morning routine (performing personal hygiene)
- 10 min — completing the morning routine (getting dressed in work attire)
- 15 min — completing the morning routine (preparing and eating a quick breakfast)
- 10 min — completing the morning routine (checking the daily work schedule)
- 10 min — completing the morning routine (gathering personal belongings and keys)
- 5 min — walking to Hobbs cafe (securing the residence)
- 1 min — directing a subordinate to complete specific cafe preparation tasks under a strict deadline
- 5 min — walking to Hobbs cafe (checking the weather conditions)
- 8 min — walking to Hobbs cafe (walking through the neighborhood)
- 1 min — preparing the cafe station for a prompt shift start under strict supervision
- 2 min — walking to Hobbs cafe (walking through the neighborhood)
- 10 min — walking to Hobbs cafe (observing the morning commute)
- 10 min — walking to Hobbs cafe (maintaining a brisk pace)
- 10 min — walking to Hobbs cafe (reviewing the day's management priorities)
- 6 min — walking to Hobbs cafe (arriving at the cafe entrance)
- 1 min — delegating specific maintenance tasks and ensuring operational readiness for a cafe
- 4 min — walking to Hobbs cafe (arriving at the cafe entrance)

### newplan — `E4_newplan_gemini_60min`

Source: `simulation/E4_newplan_gemini_60min/personas/Bernard Lowe/bootstrap_memory/scratch.json`

**Original broad daily-plan blocks** (from `f_daily_schedule_hourly_org`):

- 420 min — sleeping
- 60 min — waking up and completing the morning routine
- 240 min — opening and managing the cafe
- 240 min — monitoring staff and handling operations
- 60 min — closing the cafe and walking home
- 180 min — relaxing at home
- 60 min — eating dinner
- 120 min — preparing for bed
- 60 min — sleeping

**Detailed/decomposed schedule excerpt** (from `f_daily_schedule`; first 18 non-sleeping entries):

- 5 min — waking up and completing the morning routine (waking up and silencing the alarm)
- 10 min — waking up and completing the morning routine (performing morning hygiene routine)
- 10 min — waking up and completing the morning routine (dressing in work attire)
- 15 min — waking up and completing the morning routine (preparing and eating a quick breakfast)
- 5 min — waking up and completing the morning routine (checking daily cafe schedule)
- 15 min — waking up and completing the morning routine (walking to the cafe)
- 9 min — opening and managing the cafe (unlocking the cafe entrance)
- 1 min — receiving instructions to inspect the station
- 4 min — opening and managing the cafe (turning on lights and HVAC systems)
- 1 min — preparing the cafe for opening under direction
- 6 min — opening and managing the cafe (turning on lights and HVAC systems)
- 15 min — opening and managing the cafe (powering on espresso machines and grinders)
- 15 min — opening and managing the cafe (inspecting cleanliness of service stations)
- 10 min — opening and managing the cafe (counting the cash register float)
- 20 min — opening and managing the cafe (reviewing inventory levels and restocking supplies)
- 15 min — opening and managing the cafe (briefing baristas on daily expectations)
- 15 min — opening and managing the cafe (opening the doors to customers)
- 30 min — opening and managing the cafe (observing morning rush service flow)

## Dolores Abernathy — saved schedules

### originalplan — `E4_originalplan_gemini_60min`

Source: `simulation/E4_originalplan_gemini_60min/personas/Dolores Abernathy/bootstrap_memory/scratch.json`

**Original broad daily-plan blocks** (from `f_daily_schedule_hourly_org`):

- 420 min — sleeping
- 60 min — waking up and completing the morning routine
- 60 min — working as a barista at Hobbs Cafe
- 60 min — serving customers at the cafe counter
- 60 min — preparing specialty coffee drinks for patrons
- 60 min — managing cafe orders while feeling flustered
- 60 min — taking a short break from the coffee machine
- 60 min — handling busy afternoon rushes with Maeve
- 60 min — cleaning the cafe tables and station
- 60 min — finishing up final tasks before closing time
- 60 min — walking back to the dorm from work
- 60 min — reading a book in the quiet of the room
- 60 min — having dinner at the dorm
- 60 min — reading a novel while sitting in the room
- 60 min — working on the computer to research new topics
- 60 min — reading more chapters of a favorite book
- 60 min — browsing the computer before winding down
- 60 min — sleeping

**Detailed/decomposed schedule excerpt** (from `f_daily_schedule`; first 18 non-sleeping entries):

- 5 min — waking up and completing the morning routine (waking up and stretching)
- 10 min — waking up and completing the morning routine (performing morning hygiene routine)
- 5 min — waking up and completing the morning routine (getting dressed for work)
- 15 min — waking up and completing the morning routine (preparing and eating breakfast)
- 5 min — waking up and completing the morning routine (cleaning up breakfast dishes)
- 5 min — waking up and completing the morning routine (gathering personal belongings)
- 15 min — waking up and completing the morning routine (walking to hobbs cafe)
- 5 min — working as a barista at Hobbs Cafe (unlocking the cafe front door)
- 1 min — directing a subordinate to complete specific cafe preparation tasks under a strict deadline
- 5 min — working as a barista at Hobbs Cafe (turning on the overhead lights)
- 10 min — working as a barista at Hobbs Cafe (powering on the espresso machines)
- 1 min — working as a barista at Hobbs Cafe (calibrating the coffee grinders)
- 1 min — collaborating to calibrate coffee equipment and prepare the station for an inspection
- 4 min — working as a barista at Hobbs Cafe (calibrating the coffee grinders)
- 5 min — working as a barista at Hobbs Cafe (setting up the pastry display case)
- 5 min — working as a barista at Hobbs Cafe (stocking the condiment station)
- 5 min — working as a barista at Hobbs Cafe (preparing the milk pitchers)
- 5 min — working as a barista at Hobbs Cafe (checking the cash register float)

### newplan — `E4_newplan_gemini_60min`

Source: `simulation/E4_newplan_gemini_60min/personas/Dolores Abernathy/bootstrap_memory/scratch.json`

**Original broad daily-plan blocks** (from `f_daily_schedule_hourly_org`):

- 420 min — sleeping
- 60 min — waking up and completing the morning routine
- 60 min — walking to Hobbs Cafe to start the shift
- 60 min — serving customers at the counter with Maeve
- 60 min — preparing specialty coffees for morning commuters
- 60 min — cleaning the espresso machine under Bernard's supervision
- 60 min — taking a short break to rest
- 60 min — managing the cafe floor during the lunch rush
- 60 min — refilling pastry displays and supplies
- 60 min — finalizing customer orders before the end of the shift
- 60 min — walking home to the dorm after work
- 60 min — reading a book in the quiet of the room
- 60 min — having dinner at the dorm
- 60 min — reading a novel while relaxing in the room
- 60 min — working on the computer to organize personal notes
- 60 min — reading more chapters of a favorite book
- 60 min — finishing up computer tasks before sleep
- 60 min — sleeping

**Detailed/decomposed schedule excerpt** (from `f_daily_schedule`; first 18 non-sleeping entries):

- 5 min — waking up and completing the morning routine (waking up and stretching)
- 10 min — waking up and completing the morning routine (making the bed)
- 10 min — waking up and completing the morning routine (brushing teeth and washing face)
- 10 min — waking up and completing the morning routine (getting dressed for work)
- 15 min — waking up and completing the morning routine (preparing and eating breakfast)
- 5 min — waking up and completing the morning routine (cleaning up breakfast dishes)
- 1 min — waking up and completing the morning routine (gathering belongings and heading out)
- 1 min — coordinating a morning commute to their shared workplace
- 4 min — waking up and completing the morning routine (gathering belongings and heading out)
- 5 min — walking to Hobbs Cafe to start the shift (securing the front door of the dorm)
- 3 min — walking to Hobbs Cafe to start the shift (walking through the residential neighborhood)
- 1 min — receiving instructions to inspect the station
- 7 min — walking to Hobbs Cafe to start the shift (walking through the residential neighborhood)
- 10 min — walking to Hobbs Cafe to start the shift (navigating the busy city intersection)
- 10 min — walking to Hobbs Cafe to start the shift (walking past the local market district)
- 10 min — walking to Hobbs Cafe to start the shift (checking the time while walking toward the cafe)
- 10 min — walking to Hobbs Cafe to start the shift (approaching the entrance of Hobbs Cafe)
- 4 min — walking to Hobbs Cafe to start the shift (unlocking the cafe door to start the shift)

## Maeve Millay — saved schedules

### originalplan — `E4_originalplan_gemini_60min`

Source: `simulation/E4_originalplan_gemini_60min/personas/Maeve Millay/bootstrap_memory/scratch.json`

**Original broad daily-plan blocks** (from `f_daily_schedule_hourly_org`):

- 420 min — sleeping
- 60 min — waking up and having breakfast
- 60 min — walking to Hobbs Cafe
- 60 min — preparing the coffee machines and opening the cafe
- 60 min — serving customers at the counter
- 60 min — taking orders and steaming milk for lattes
- 60 min — managing the lunch rush with Dolores
- 60 min — cleaning the espresso machines and restocking supplies
- 60 min — serving afternoon regulars at the cafe
- 60 min — finalizing cafe tasks before closing time
- 60 min — walking through Johnson Park
- 60 min — strolling along the park pathways
- 60 min — observing the scenery in Johnson Park
- 60 min — enjoying the quiet atmosphere of the park
- 60 min — having dinner at the dorm
- 60 min — relaxing in her room
- 60 min — reading a book in her room
- 60 min — sleeping

**Detailed/decomposed schedule excerpt** (from `f_daily_schedule`; first 18 non-sleeping entries):

- 5 min — waking up and having breakfast (waking up and stretching)
- 10 min — waking up and having breakfast (performing morning hygiene routine)
- 5 min — waking up and having breakfast (choosing work clothes)
- 10 min — waking up and having breakfast (preparing simple breakfast)
- 15 min — waking up and having breakfast (eating breakfast quietly)
- 5 min — waking up and having breakfast (cleaning up breakfast dishes)
- 10 min — waking up and having breakfast (gathering belongings for work)
- 5 min — walking to Hobbs Cafe (finishing breakfast and clearing the table)
- 5 min — walking to Hobbs Cafe (gathering personal belongings for work)
- 5 min — walking to Hobbs Cafe (putting on outdoor gear for the walk)
- 5 min — walking to Hobbs Cafe (navigating the initial city streets)
- 1 min — preparing the cafe station for a prompt shift start under strict supervision
- 1 min — walking to Hobbs Cafe (navigating the initial city streets)
- 1 min — collaborating to calibrate coffee equipment and prepare the station for an inspection
- 4 min — walking to Hobbs Cafe (navigating the initial city streets)
- 15 min — walking to Hobbs Cafe (maintaining a steady walking pace toward the cafe)
- 10 min — walking to Hobbs Cafe (checking the route for traffic and obstacles)
- 5 min — walking to Hobbs Cafe (approaching the cafe entrance)

### newplan — `E4_newplan_gemini_60min`

Source: `simulation/E4_newplan_gemini_60min/personas/Maeve Millay/bootstrap_memory/scratch.json`

**Original broad daily-plan blocks** (from `f_daily_schedule_hourly_org`):

- 420 min — sleeping
- 60 min — waking up and eating breakfast
- 60 min — walking to Hobbs Cafe to start her shift
- 60 min — preparing coffee and serving customers at Hobbs Cafe
- 60 min — taking orders and managing the register at the cafe
- 60 min — cleaning the cafe workspace and assisting Dolores
- 60 min — brewing fresh coffee and helping customers
- 60 min — handling the lunch rush and cleaning tables
- 60 min — serving beverages and restocking the counter supplies
- 60 min — finishing up final tasks and closing out the shift
- 60 min — walking through Johnson Park to enjoy the scenery
- 60 min — strolling along the park paths and reflecting
- 60 min — observing the nature and quiet atmosphere in the park
- 60 min — walking slowly through the park before heading home
- 60 min — eating dinner at the dorm
- 60 min — relaxing in her room and unwinding from the day
- 60 min — reading a book or resting in her room
- 60 min — sleeping

**Detailed/decomposed schedule excerpt** (from `f_daily_schedule`; first 18 non-sleeping entries):

- 5 min — waking up and eating breakfast (waking up and stretching)
- 5 min — waking up and eating breakfast (making the bed)
- 10 min — waking up and eating breakfast (washing face and brushing teeth)
- 10 min — waking up and eating breakfast (getting dressed for work)
- 5 min — waking up and eating breakfast (preparing breakfast ingredients)
- 15 min — waking up and eating breakfast (eating breakfast)
- 5 min — waking up and eating breakfast (cleaning up dishes)
- 1 min — waking up and eating breakfast (gathering belongings for the day)
- 1 min — coordinating a morning commute to their shared workplace
- 4 min — waking up and eating breakfast (gathering belongings for the day)
- 5 min — walking to Hobbs Cafe to start her shift (gathering personal belongings for the shift)
- 5 min — walking to Hobbs Cafe to start her shift (securing the front door of the residence)
- 3 min — walking to Hobbs Cafe to start her shift (walking through the neighborhood streets)
- 1 min — preparing the cafe for opening under direction
- 7 min — walking to Hobbs Cafe to start her shift (walking through the neighborhood streets)
- 10 min — walking to Hobbs Cafe to start her shift (navigating the busy sidewalk toward the cafe district)
- 10 min — walking to Hobbs Cafe to start her shift (observing the morning city traffic)
- 10 min — walking to Hobbs Cafe to start her shift (approaching the entrance of Hobbs Cafe)

## Interpretation prompts

- Annotate a real weakness in the original schedule (not just a metric).
- Identify which new rules are actually reflected in the decomposition outputs.
- Activity variety and conversations are downstream observations; with one run per condition, don't claim deterministic causal improvement.
