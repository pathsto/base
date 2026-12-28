---
original: a9310a4e21cb
---

A campsite wants to know whether a tarp keeps tents from getting wet. It has two trials with a draw, a record without one and a report with four conclusions. You decide what holds.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** The p-value uses class 14; May, class 16; and July, class 17. They are to go deeper: you can skip them. Do only the purchase: the June difference, its interval and what you recommend to the campsite. This page calls it “essential” and calls the other one “full”.
-->

- **Allowed help: documentation.** The class readings and the help pages of your spreadsheet are fine. The assistant only comes in once you have finished, if you want hints.
- **Where to do it.** Paper and a calculator are enough. If you prefer, use a spreadsheet or the console at [python.org/shell](https://www.python.org/shell/), which is free and needs no account.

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

## What you hand in

A single text with four parts, one per conclusion of the report. In each one write **the calculation or the detail**, **what is wrong** and **the sentence you would sign**.

- **May.** How many findings would be expected in six trials if no idea worked, and in how many of every 100 such sets at least one would appear. Also say why June counts for more than May.
- **The June p-value.** The number, counted in the table of shuffles, and a sentence that says what it means.
- **The purchase.** The 95% interval, taking out the 25 lowest and the 25 highest resamples. Then, what you recommend to the campsite.
- **July.** The percentages you need and which piece of data you would ask for or which trial you would run.

You do not need to draw anything. If you want to repeat the thousand shuffles or the thousand resamples with the sheets of classes 14 and 15, your p-value can come out between 1.2 and 4.3 in 100. The low end of the interval can fall between 2 and 8, and the high end between 36 and 42. Write down that you counted both sides. It is another draw, not a mistake.

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the results, one possible answer and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Start with part 1,** which has the results. If something does not match, look for the mistake in your calculation before going on.
3. **Go objective by objective.** Find the detail of your work that shows each one and check it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked at least one detail of each. You decide. <!-- con-niveles In the essential version there are two: 1, without the p-value, and 2.-->

**To check a detail:**

- You check **the p-value and the interval** by adding up in the two June tables. You check **the July percentages** with the calculator.
- You check **a sentence** like this: look for what it takes for granted and what it concludes, and compare with the readings.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it before you open the solution. A free one will do.

<!-- con-niveles - **Fill in the line “Version I did”,** near the top of the text, before you send it.-->
- **When it asks for your work,** paste your four parts<!-- con-niveles , or only the one about the purchase if you did the essential version,--> in a single message.
- **For each objective it answers** “achieved” or <!-- con-niveles “not yet” (or “not applicable”, if you did the essential version),--><!-- sin-niveles -->“not yet”,<!-- /sin-niveles --> with the detail of your work that shows it. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it worked out something it did not, or call something achieved when it is not. Do not believe it without looking:

- Ask it which table each number came from and which rows it added up. Do that when it says “achieved” too.
- Check what it says with the list above. If it does not match, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up data, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know which shuffles to count.** The ones with a difference as large as June’s or larger, in favor of either group. Go back to [reading 1 of class 14](../../clases/14-pudo-ser-azar/lectura-1.en.md).
- **You do not know where the interval ends.** Add up resamples from one end until you go past 25. [Reading 1 of class 15](../../clases/15-cuanto-es-la-diferencia/lectura-1.en.md) does it step by step.
- **The interval leaves 0 out and has 10 inside.** Look for that case in [reading 2 of class 15](../../clases/15-cuanto-es-la-diferencia/lectura-2.en.md).
- **You do not know what to do with six ideas.** Go back to [reading 1 of class 16](../../clases/16-muchas-comparaciones/lectura-1.en.md).
- **In July each row says one thing and the total says another.** Ask what was there first: the ground or the tarp? Go back to [reading 1](../../clases/17-asociacion-y-causa/lectura-1.en.md) and [reading 2 of class 17](../../clases/17-asociacion-y-causa/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the case, the data and the questions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
