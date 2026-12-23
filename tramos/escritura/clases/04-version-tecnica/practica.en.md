---
original: e47d9992bdee
---
# A report, an attempt and a correction

**Help allowed: none** for writing, counting and deciding. **Documentation** for unfamiliar terms: you can use a dictionary. Don’t use page translators or assistants. Paper or a text file is enough. You don’t need to create accounts or install anything.

Keep the first version of everything. If you correct something, write next to it what made you change it.

## Read about the reader (30 min)

Open [“Audience”](https://developers.google.com/tech-writing/one/audience), from *Technical Writing One*. The page estimates 10 minutes of reading. You’ll take longer, because you’ll also be writing.

Before you read, write down three things you’d find out about the person who’s going to follow a report of yours.

1. Copy the equation at the beginning and write it in your own words.
2. Copy the sentence that says a person’s *role* isn’t enough. Write down the two other things that affect what someone knows. Look for *proximity* and *time*.
3. Explain in two sentences what the *curse of knowledge* is.
4. Do the first exercise, the one with the paragraph about the C language. Write your list before you open the answer. Then write down one word you missed and why you think you missed it.

If the page doesn’t open, work from the first reading in this class, skip points 3 and 4 and note that they’re still pending.

**To pick this up later**, save the two passages you copied. When you come back, say the equation from memory.

## Write for a specific person (50 min)

If you already have a finding in your Critical thinking dossier, use it and choose a real person who could repeat it. If not, use this case.

The advisory is real: [MFSA 2026-75](https://www.mozilla.org/en-US/security/advisories/mfsa2026-75/), for Firefox ESR 115.39. Someone read it and said: “Almost everything they fixed is graphics.” The title of almost every entry names a **component**, which is the part of the program where the flaw is.

The reader is fictional. Abel works at a school’s help desk. Abel uses a browser all day, reads English with a dictionary and has never opened a Mozilla advisory. Tomorrow Abel has to repeat your count without being able to ask you anything.

1. Turn the sentence into a question that can be answered by counting. Write your rule and note which number you expect. Then count, and keep the result on another sheet, with the codes.
2. Do the subtraction for Abel. Make a table with at least six things you need to know to repeat the count. Next to each one, put whether Abel knows it and whether it goes in the report. Include at least one that doesn’t.
3. Write the report with these parts: who it’s for, what is being verified, material, steps, result and what it doesn’t show.
4. In each step, underline where, what to do and what you should see. If you didn’t include a check, write in the margin why: the mistake would show up by itself, or the only possible check would give away the result.
5. Review the checks: they can say how many entries have to be reviewed, not how many meet your rule.

Under **Material**, write the date you opened the advisory and save a copy, for example as a PDF. If the page doesn’t open or no longer matches, use this copy of the titles, from December 22, 2026:

| Code | Title |
|---|---|
| CVE-2026-74934 | Site isolation issue in the Graphics: CanvasWebGL component |
| CVE-2026-74935 | Privilege escalation in the DOM: Networking component |
| CVE-2026-74939 | Privilege escalation in the DOM: Navigation component |
| CVE-2026-74943 | Use-after-free in the Graphics: ImageLib component |
| CVE-2026-74945 | Information disclosure in the Graphics: Text component |
| CVE-2026-74948 | Information disclosure in the Graphics component |
| CVE-2026-74940 | Use-after-free in the Graphics: Text component |
| CVE-2026-74969 | Race condition, use-after-free in the Layout: Text and Fonts component |
| CVE-2026-74942 | Privilege escalation in the Remote Settings Client component |
| CVE-2026-74946 | Information disclosure due to incorrect boundary conditions in the Graphics: CanvasWebGL component |
| CVE-2026-74973 | Race condition, use-after-free in the Graphics component |
| CVE-2026-74974 | Same-origin policy bypass in the Graphics: ImageLib component |
| CVE-2026-74990 | Internally found bugs fixed in Firefox ESR 115.39, Firefox ESR 140.14, Firefox ESR 153.1 and Firefox 154 |

**To pick this up later**, save the report and, separately, the sheet with the result.

## Test it and correct the first step (45 min)

Before you start, write down at which step you expect the first difference. Then choose a route.

**With someone else.** Give them the report and the material, without the result. Ask them to write down what they did and what they were left with at each step. Don’t explain anything. If they aren’t much like your reader, write down how: someone who knows these advisories can fill in on their own what Abel would be missing.

**Without anyone else.** Take a break, which doesn’t count toward these minutes. Close everything and follow the report to the letter. Write down what each step says and what you did that the step doesn’t say.

Either way:

1. Put the record in a table: step, what they did, what they were left with, what they should have been left with.
2. Mark the first step where something different was left, or the first where you did something the text doesn’t say and that could change what’s left.
3. Decide whether the text allowed it. If so, correct it.
4. Test again from that step. Write down who did it and whether they had already heard your explanation.

**If something doesn’t work out:**

- If the person can’t go on, write down the step and their words. Then help them and mark the rest as “with help.”
- If no difference appears, write that down: the text was enough for that person. Then look for a step that can be read another way and try that reading. If you don’t find one either, don’t invent a correction. You’ll make one in the next part.

**To pick this up later**, save the record and both versions of the step.

## Two people follow the same report (40 min)

This part has no guiding questions. Fictional case. Mirta wrote this report about a club’s alarm. The alarm log was copied on Monday, August 10, 2026.

> **What is being verified.** How much activity was there outside the club’s hours, 8:00 to 22:00?
>
> **Material.** `alarma.csv`, saved with this report.
>
> **Steps.**
> 1. Open `alarma.csv`. You should see 12 rows.
> 2. Keep only the events that matter.
> 3. Mark the ones outside the club’s hours.
> 4. Export the list in the usual format.
> 5. Count the marked ones and the total you kept. Write down the row numbers.

| No. | Day | Time | Door | Event |
|---|---|---|---|---|
| 1 | Monday 3 | 08:55 | Main | Opening |
| 2 | Monday 3 | 23:10 | Storeroom | Opening |
| 3 | Tuesday 4 | 07:40 | Main | Opening |
| 4 | Tuesday 4 | 22:30 | Main | Closing |
| 5 | Wednesday 5 | 00:20 | Storeroom | Opening |
| 6 | Wednesday 5 | 00:25 | Storeroom | Closing |
| 7 | Thursday 6 | 09:05 | Main | Opening |
| 8 | Thursday 6 | 22:05 | Main | Opening |
| 9 | Friday 7 | 21:50 | Storeroom | Opening |
| 10 | Friday 7 | 22:40 | Storeroom | Test |
| 11 | Saturday 8 | 06:15 | Main | Opening |
| 12 | Saturday 8 | 23:30 | Main | Closing |

Mirta’s result, on another sheet, is 5 of 8: rows 2, 3, 5, 8 and 11.

Noemí became treasurer this week. Noemí uses spreadsheets every day and has never seen the alarm. Ciro installed the alarm and prepares each month’s summary with Mirta. They tried it separately:

| Step | Noemí | Ciro |
|---|---|---|
| 1 | “12 rows” | “12 rows” |
| 2 | “Done. I took out the test. 11 left” | “8 left” |
| 3 | “Done. I marked 8” | “I marked 5” |
| 4 | “What’s the usual format? I lost quite a while here. This is the step that needs fixing” | “Exported” |
| 5 | “I counted without exporting: 8 of 11. Rows 2, 3, 4, 5, 6, 8, 11 and 12” | “5 of 8: rows 2, 3, 5, 8 and 11” |

Submit the corrected report, as far as these two attempts let you justify it. Explain what you changed first and which fact led you there, what you left as it was, what Ciro’s attempt shows and what still has to be tested.

**To pick this up later**, save the corrected report and mark the decision you’re least sure about.

## Compare (10 min)

In the practice field, leave the subtraction for your reader, the report, the record of the attempt, both versions of the step and the corrected alarm report. Before you open the worked solution, write down where you expect a difference. If your number is different, compare the rules first.

> **Sources:** Google, [“Audience”](https://developers.google.com/tech-writing/one/audience), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Mozilla, [MFSA 2026-75](https://www.mozilla.org/en-US/security/advisories/mfsa2026-75/), accessed December 22, 2026, [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: list of codes and titles, without the other fields. The cases and instructions are original.
