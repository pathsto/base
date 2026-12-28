---
original: 512f9726df01
---

You get a plan with four probability calculations. You redo them, test a multiplication against a record and say what each number assumes.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Statements 1 and 4 use classes 3 and 4, to go deeper: you can skip them. Do 2 and 3. This page calls it “essential” and calls the other one “full”.
-->

- **Allowed help: documentation.** The class readings and the help pages of your spreadsheet are fine. The assistant only comes in once you have finished, if you want hints.
- **Where to do it.** Paper and a calculator are enough. If you prefer, use a spreadsheet or the console at [python.org/shell](https://www.python.org/shell/), which is free and needs no account.

## The case

Fictional case. A town holds a night walk. The path is marked with posts and each post has **two lanterns**, with one candle each. At the end, someone writes down how many are still lit. If none is, the post went **dark**.

**Last year’s record.** There were 200 posts. The two candles of a post always came from the same box.

| Candles | Both lit | Only one lit | None: **dark** | Posts |
|---|---|---|---|---|
| From new boxes | 84 | 24 | 12 | 120 |
| From old boxes | 28 | 24 | 28 | 80 |
| All | 112 | 48 | 40 | 200 |

**This year’s boxes.** There are 8 boxes that look the same from the outside: 6 are new and 2 are old. Nobody knows which.

**The organizers’ plan** has four statements:

1. “As a test, we open two different boxes at random. The probability of finding at least one old box is 2/8 + 2/8 = 50%.”
2. “Last year, 35 of every 100 dark posts had old candles.”
3. “This year, for each post we choose one of the 8 boxes at random, take its two candles and put the box back with the others. Last year 40 of 200 posts went dark, so each post has a 20% probability of going dark.”
4. “If one year we use only new candles and put **three** lanterns at each post, at least one will stay lit at 99.2% of the posts. A new candle goes out 20 of every 100 times, and 0.2 × 0.2 × 0.2 = 0.8%.”

None of the four can be signed as it stands.

## What you hand in

A single text with four parts, one per statement. In each part:

- **The calculation**, with the fraction before the percentage. Round to one decimal.
- **The corrected statement**, so that the organizers can use it.
- **What it assumes** and what would happen if that does not hold.

For statement 4, add the comparison with the record. The record is about posts with two lanterns. Think about what it tells you about a post that has three.

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the results, one possible answer and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Start with part 1,** which has the results. If something does not match, look for the mistake in your calculation before going on.
3. **Go objective by objective.** Find the detail of your work that shows each one and check it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all three objectives are “achieved”** and you have checked at least one detail of each. You decide. <!-- con-niveles In the essential version there are two: 1 and 3, with statements 2 and 3.-->

**To check a detail:**

- You check **statements 2, 3 and 4** by counting in the table of the record. You check **statement 1** by writing down the pairs of boxes or with a two-step tree.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it before you open the solution. A free one will do.

<!-- con-niveles - **Fill in the line “Version I did”,** near the top of the text, before you send it.-->
- **When it asks for your work,** paste your four parts<!-- con-niveles , or only those for statements 2 and 3 if you did the essential version,--> in a single message.
- **For each objective it answers** “achieved” or <!-- con-niveles “not yet” (or “not applicable”, if you did the essential version),--><!-- sin-niveles -->“not yet”,<!-- /sin-niveles --> with the detail of your work that shows it. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it worked out something it did not, or call something achieved when it is not. Do not believe it without looking:

- Ask it for the complete fraction behind each number: what it counted on top and what it counted at the bottom. Do that when it says “achieved” too.
- Check what it says with the list above. If it does not match, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up data, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know where to start with statement 1.** Draw a tree with the first box and the second. Once you have taken one, how many are left? Go back to [reading 2 of class 4](../../clases/04-al-menos-uno/lectura-2.en.md).
- **In statement 2 you get the same 35.** Look at which posts ended up at the bottom of your fraction. Go back to [reading 1 of class 1](../../clases/01-que-quiere-decir-un-30/lectura-1.en.md) or, if you did class 3, to its [reading 2](../../clases/03-cuando-un-dato-cambia/lectura-2.en.md).
- **In statement 3 you get 20.** What share of last year’s posts had old candles? And what share will have them this year?
- **In statement 4 you do not know what to do without data on three lanterns.** Picture a post from the record and add a lantern to it. Which posts can change and which cannot? [Reading 3 of class 4](../../clases/04-al-menos-uno/lectura-3.en.md) shows how to build a range.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the case, the numbers and the questions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
