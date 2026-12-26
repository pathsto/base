---
original: dfc3164c7b74
---

# Challenge 4 · Decide whether a difference may be chance and what it does not let you conclude

**Status: draft.** It covers classes 13 to 17 and can be solved with what you have seen up to class 17.

**If you did only the essential classes, there is a shorter version.** The p-value uses class 14; May, class 16; and July, class 17. They are to go deeper: you can skip them. Do only the purchase: the June difference, its interval and what you recommend to the campsite. Validate with “essential”.

A campsite wants to know whether a tarp keeps tents from getting wet. It has two trials with a draw, a record without one and a report with four conclusions. You decide what holds. Then you validate your work with an agent or with the results for comparison. There is no written part for anyone to mark and you do not have to wait for anyone.

- **Allowed help: documentation.** The class readings and the help pages of your spreadsheet are fine. The assistant only comes in to validate.
- **Where to do it.** Paper and a calculator are enough. If you prefer, use a spreadsheet or the console at [python.org/shell](https://www.python.org/shell/), which is free and needs no account.
- **How long it takes.** About an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 18 or to another stage even if you have not finished it.

## The case

Fictional case. A campsite wants fewer tents to get wet inside when it rains. In May it tried several ideas, in June it tried one of them again and in July it watched what families did.

**May: six ideas.** Each idea was tried with 40 different tents: a draw chose 20 with the idea and 20 as usual. Before starting they wrote down the rule: take seriously the ones with a p-value of 5 in 100 or less, counting differences in favor of either group.

| Idea | Wet with the idea, out of 20 | Wet as usual, out of 20 | P-value, in 100 |
|---|---|---|---|
| Tarp underneath | 3 | 10 | 4 |
| Longer pegs | 8 | 10 | 75 |
| Door away from the wind | 6 | 10 | 33 |
| Tighter roof | 7 | 10 | 52 |
| Stones along the edges | 8 | 9 | 100 |
| Double ropes | 9 | 12 | 53 |

**June: only the tarp.** They drew lots among another 100 tents, 50 with a tarp and 50 without. **9 of 50 with a tarp and 20 of 50 without** got wet. Before starting they wrote down two things: that they would count differences in favor of either group, and that the tarp is worth it if it prevents at least 10 wet tents in every 100, because 400 have to be bought.

A program did two things with the June data. Both tables subtract **without tarp minus with tarp**.

*A thousand shuffles.* It put the 100 tents together, split them again at random into two groups of 50 and wrote down the difference, in tents:

| Difference in tents | −13 | −11 | from −9 to 9 | 11 | 13 |
|---|---|---|---|---|---|
| Shuffles | 2 | 11 | 976 | 10 | 1 |

*A thousand resamples.* It resampled each group separately, putting each tent back, and wrote down the difference in percentage points:

| Difference in points | 2 or less | 4 | 6 | from 8 to 36 | 38 | 40 or more |
|---|---|---|---|---|---|---|
| Resamples | 16 | 8 | 14 | 915 | 22 | 25 |

**July: no draw.** There were 200 tents, and each family decided, on arriving and seeing its spot, whether to use a tarp. After a storm they wrote down how many got wet:

| | With tarp | Without tarp |
|---|---|---|
| Low ground | 28 of 80 | 10 of 20 |
| High ground | 2 of 20 | 10 of 80 |
| All | 30 of 100 | 20 of 100 |

**The campsite’s report** says:

1. “In May, the tarp had a p-value of 4 in 100. That already proved that it works.”
2. “In June, the p-value was about 2 in 100. So there are 98 chances in 100 that the tarp works.”
3. “The tarp prevents 22 wet tents in every 100, more than twice what we asked for. Let’s buy all 400.”
4. “But in July more tents got wet with a tarp than without one. Maybe the tarp collects water and makes things worse.”

## What you have to achieve

1. **June is read correctly.** The difference, the p-value counted in the shuffles and the 95% interval taken from the resamples. One sentence says what that p-value means, without turning it around.
2. **The decision comes from the interval.** You say where 0 and 10 fall in relation to the interval, what can be claimed about the 22 points and what you would do about the purchase.
3. **May is read in full.** You say how many ideas were tried, what would be expected if none of them worked, and where that leaves the tarp after May and after June.
4. **July is not read from the total.** You show with percentages why the total is misleading, which factor is behind it, and what still cannot be concluded from July even if you separate.

## What you hand in

A single text with four parts, one per conclusion of the report. In each one write **the calculation or the detail**, **what is wrong** and **the sentence you would sign**.

- **May.** How many findings would be expected in six trials if no idea worked, and in how many of every 100 such sets at least one would appear. Also say why June counts for more than May.
- **The June p-value.** The number, counted in the table of shuffles, and a sentence that says what it means.
- **The purchase.** The 95% interval, taking out the 25 lowest and the 25 highest resamples. Then, what you recommend to the campsite.
- **July.** The percentages you need and which piece of data you would ask for or which trial you would run.

You do not need to draw anything. If you want to repeat the thousand shuffles or the thousand resamples with the sheets of classes 14 and 15, your p-value can come out between 1.2 and 4.3 in 100. The low end of the interval can fall between 2 and 8, and the high end between 36 and 42. Write down that you counted both sides. It is another draw, not a mistake.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste it without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with the detail of your work that shows it. If something is missing, it gives you hints and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it worked out something it did not, or approve too much. Do not believe it without looking:

- Ask it which table each number came from and which rows it added up. Do that when it says “achieved” too.
- You check **the p-value and the interval** by adding up in the two June tables. You check **the July percentages** with the calculator.
- You check **a sentence** like this: look for what it takes for granted and what it concludes, and compare with the readings.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up data, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results, one possible answer and how to decide each objective. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have checked at least one detail of each. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know which shuffles to count.** The ones with a difference as large as June’s or larger, in favor of either group. Go back to [reading 1 of class 14](../../clases/14-pudo-ser-azar/lectura-1.en.md).
- **You do not know where the interval ends.** Add up resamples from one end until you go past 25. [Reading 1 of class 15](../../clases/15-cuanto-es-la-diferencia/lectura-1.en.md) does it step by step.
- **The interval leaves 0 out and has 10 inside.** Look for that case in [reading 2 of class 15](../../clases/15-cuanto-es-la-diferencia/lectura-2.en.md).
- **You do not know what to do with six ideas.** Go back to [reading 1 of class 16](../../clases/16-muchas-comparaciones/lectura-1.en.md).
- **In July each row says one thing and the total says another.** Ask what was there first: the ground or the tarp? Go back to [reading 1](../../clases/17-asociacion-y-causa/lectura-1.en.md) and [reading 2 of class 17](../../clases/17-asociacion-y-causa/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the data and the questions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
