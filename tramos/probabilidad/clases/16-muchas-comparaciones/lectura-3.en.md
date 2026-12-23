---
original: f7e629cb1a19
---
# Asking for more, and what is lost (8 min)

The **fictional** museum with the 20 paintings wants a rule that doesn't give it a false finding in 64 out of every 100 batches. The simplest way is to share the 5% among all the comparisons:

5% ÷ 20 = **0.25%**, or 1 in 400

A painting counts as a finding only if its p-value is 0.25 out of every 100 or less. This is called the **Bonferroni correction**.

## Why it's enough

If no sign changes anything, each painting has at most 0.25 chances in 100 of giving a false finding. “At least one” can't go over the sum: 20 × 0.25 = 5 out of every 100. The sum is a ceiling even if the comparisons aren't independent, so the correction also works if the visitors are the same.

You can also do it the other way around: multiply each p-value by the number of comparisons and use the usual 5. A 4 among 12 routines becomes 48.

You have to count **all** the comparisons that could have been chosen, including the ones that gave something boring. Dividing only by the ones that looked promising is choosing after looking.

## What is lost

When you ask for more evidence, more changes that do work slip through.

**At the museum, all of them do.** With 6 visitors per painting and only one side counted, the smallest possible p-value is 1 in 20; with both sides, 2 in 20. It never gets to 1 in 400, however good the sign is. With 12 visitors, 6 and 6, there are 924 deals and the smallest is 1 in 924, or 2 in 924 with both sides: there it's possible.

**In larger tests, many do.** Take a change that really works: with it, 60 out of every 100 people respond, and without it, 40. A program calculated how often it shows in tests of 200 people, 100 and 100:

| Rule | It shows in | It's missed in |
|---|---|---|
| P-value of 5% or less | 79 out of every 100 tests | 21 |
| P-value of 0.25% or less | 36 out of every 100 tests | 64 |

Lowering the cutoff swaps one mistake for another: fewer false findings and more missed findings. To reduce both at once you need more people.

## What to choose

It depends on what each mistake costs, and it's decided **before** looking.

- If acting is expensive or hard to undo, correct or repeat the test before deciding.
- If you're only looking for ideas to test later, you may choose not to correct. Then say how many you looked at and call them **leads**.

In both cases you report how many comparisons there were. Correcting doesn't replace saying so. It doesn't fix everything else either: a finding that passes the correction can be a small difference, or come from groups that weren't formed by drawing lots.

## To decide

**Fictional** case. A bus app tested 30 new texts for its notices, each one against the usual text and with a separate draw. The best one gave a p-value of 1 out of every 100. There are two proposals: change that text in the app, which is free and can be undone in a minute, or print it at 4,000 stops. Decide what you'd do with each one and with which number. Then go on to the check.

## To take with you

- With 20 comparisons where there's nothing to find and 5% each, 1 false finding is expected on average. If they're independent, in about 36 out of every 100 batches none appears.
- The 5% comes from the rule someone chose. With another rule, both numbers change.
- A report has to say how many comparisons were made or could have been chosen. Choosing after looking counts as having made them all.
- Dividing the cutoff by the number of comparisons reduces false findings and makes more changes that work slip through. What is left as a lead is tested with new data.

> **Source:** the correction and what is lost by using it are in [Statistics Done Wrong, “The p value and the base rate fallacy”](https://www.statisticsdonewrong.com/p-value.html), by Alex Reinhart, in English, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and in [Statistical Thinking for the 21st Century, §9.4](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html), by Russell A. Poldrack, CC BY-NC 4.0, link only. Changes: other cases, the ceiling given by the sum and the calculations of what slips through, made with our own program.
