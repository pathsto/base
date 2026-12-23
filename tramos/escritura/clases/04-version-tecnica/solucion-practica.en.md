---
original: 4127f96bc4db
---
# Compare what the reader can do

Your report can have another rule, other steps and another result. It works if Abel can follow it without asking you anything and if your rule produces your entries.

## Read about the reader

1. “good documentation = knowledge and skills your audience needs to do a task − your audience's current knowledge and skills.” In other words: the document provides what the person needs and doesn’t have yet.
2. “Roles, by themselves, are insufficient for defining an audience.” Closeness to the topic and time matter too. The example for time is calculus: almost all software engineers studied it, and many have gradually forgotten it because they don’t use it.
3. Someone who knows a lot about a topic forgets that other people don’t. So they mention in passing things that should be explained.
4. The answer on the page marks, among others, *assembly language*, *C Standard Library* and *pointers*. It also marks *program* and *language*, which are easier to miss because they look like everyday words. If you missed a word you use every day, that’s the effect in point 3.

## Write for a specific person

One possible subtraction:

| To repeat the count you need to know… | Does Abel know it? | Does it go in? |
|---|---|---|
| How to open a link or a PDF | Yes | No |
| Which advisory and which copy were used | No | Yes |
| What an entry is and how to recognize one | No | Yes |
| What a component is and where in the title it appears | No | Yes |
| Whether “Graphics: Text” counts as “Graphics” | No, it’s your decision | Yes |
| What to do with the entry that doesn’t name one | No, it’s your decision | Yes |

You don’t need to know that *use-after-free* is a type of flaw to count components. Abel doesn’t know it, and it still doesn’t go in the report.

One possible report:

> **Who it’s for.** Someone who uses a browser every day, reads English with a dictionary and has never opened a Mozilla advisory.
>
> **What is being verified.** How many entries in advisory MFSA 2026-75 name, in the title, a component that starts with *Graphics*?
>
> **Material.** `mfsa2026-75.pdf`, a copy of the advisory opened on December 22, 2026 and saved with this report. The original is on Mozilla’s site.
>
> **Steps.** If at any step you don’t see what it says, don’t go on. Write down the number of the step and what you see.
> 1. Open `mfsa2026-75.pdf`. At the top it should say “Mozilla Foundation Security Advisory 2026-75.”
> 2. Find the entries. Each one starts with a title that has a CVE code. There should be 13.
> 3. In each title, underline the component, which is the part of the program where the flaw is. It’s at the end, between “in the” and “component.” One entry doesn’t name any: leave it without underlining.
> 4. Mark the entries whose component starts with the word *Graphics*, even if a colon and another name follow. For example, “Graphics: Text” is marked and “Layout: Text and Fonts” isn’t. In every marked entry, *Graphics* should come right after the words *in the*.
> 5. Count the marked ones and write down their codes. Only then open the sheet with the result.
>
> **Result** (on another sheet)**.** 8 of 13: CVE-2026-74934, 74940, 74943, 74945, 74946, 74948, 74973 and 74974.
>
> **What it doesn’t show.** That the other five have nothing to do with graphics: the title names only one component, or none. It doesn’t say how serious they are either, or whether the same thing happens in other advisories. It doesn’t say what share of all the flaws fixed are graphics either: the last entry groups several and doesn’t say how many.

“Almost everything” doesn’t hold up with this rule: it’s 8 of 13 entries, a little over half.

Step 5 has no check, because the only possible one would be “there should be 8,” and that’s the number Abel has to find. In step 2, on the other hand, the 13 says how many entries have to be reviewed. It doesn’t give away how many are graphics.

## Test it and correct the first step

Your record will be different. This is an example of what can happen if step 4 says “Mark the ones about graphics”:

| Reading | Total | Entries |
|---|---|---|
| The component is called *Graphics* and nothing more | 2 of 13 | CVE-2026-74948 and 74973 |
| The component starts with *Graphics* | 8 of 13 | The eight above |
| Text on the screen counts too | 9 of 13 | The eight and CVE-2026-74969, from “Layout: Text and Fonts” |

The text allows all three, so it has to be corrected. The first difference is at step 4, even though it’s noticed when counting at step 5.

Review your correction with these questions:

- Did the person do something the text allowed? If the text was clear and there was a slip, there was no need to change it.
- Did you test again from that step?
- Had whoever tested the second version already heard your explanation? If so, or if you tested it yourself, someone else still has to try it.

If no difference appeared, the record is useful too. It says the text was enough for that person. It doesn’t guarantee that it will be enough for another.

## Two people follow the same report

**Step 2 comes first.** Noemí complains about step 4, and that’s where the time was lost. But by step 2 Noemí already had 11 rows left and Mirta had 8. Noemí kept openings and closings. Mirta kept only the openings. “The events that matter” allows both, and Noemí went on without noticing.

The 8 of 11 comes from there. If you apply step 3 to Mirta’s rows, rows 2, 3, 5, 8 and 11 end up marked. Noemí applied the same step and added three closings: 4, 6 and 12.

One corrected report:

> **What is being verified.** How many openings were there outside the club’s hours, 8:00 to 22:00?
>
> **Material.** `alarma.csv`, copied on August 10, 2026 and saved with this report.
>
> **Steps.** If at any step you don’t see what it says, don’t go on. Write down the number of the step and what you see.
> 1. Open `alarma.csv`. You should see 12 rows.
> 2. In the Event column, keep only the rows that say “Opening.” There shouldn’t be any closings or tests left.
> 3. In the Time column, mark the ones before 8:00 or after 22:00. None of the marked ones should have a time from 8:00 to 22:00.
> 4. Count the marked ones and the total you kept. Write down the row numbers.

**The question.** I changed it too, because “activity” can include closings. I worked out from Mirta’s 8 rows that only openings were counted: it’s worth confirming that with Mirta. If you wrote “take out the closings and the test,” you get the same thing. If you decided to count closings too, your step can be clear and give 8 of 11, but it answers a different question from Mirta’s. Say so in the report.

**The export step.** I took it out: you don’t need it to count, and Noemí was able to finish without doing it. If the monthly summary needs the file, that’s another task, and the format has to be named there. Keeping it with the format written out is fine too. What isn’t enough is fixing only that step: Noemí would count 8 of 11 again.

**What already worked.** Step 1 worked for both. So did step 3: each of them marked the right rows among the ones they had. I added the column and a check, because a mistake there would go unnoticed. Neither addition explains the difference. The hours don’t say what to do at exactly 8:00 or 22:00. This log has no such row, so it doesn’t change the result.

**Ciro’s attempt.** It shows that starting from the openings you get 5 of 8. It doesn’t show that the report is clear: Ciro prepares that summary with Mirta and already knew which events mattered. If only Ciro had tested it, the problem would still be hidden.

**What still has to be tested.** The new report from step 2, with someone who doesn’t know the alarm and hasn’t heard the explanation. Noemí can try it if nobody has said what changed or what the result was, and a report that’s clear to Noemí may still have gaps for someone else.

> **Sources:** Google, [“Audience”](https://developers.google.com/tech-writing/one/audience), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Mozilla, [MFSA 2026-75](https://www.mozilla.org/en-US/security/advisories/mfsa2026-75/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection of quotes, and original count, report and analysis.
