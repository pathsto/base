---
original: f0b41271b810
---

# Challenge 1 · Calculate the probability of an event and say what the calculation assumes

**Status: draft.** It covers classes 1 to 4 and can be solved with what you have seen up to class 4.

**If you did only the essential class, class 5, there is a shorter version.** Statements 1 and 4 use classes 3 and 4, to go deeper: you can skip them. Do 2 and 3 and validate with “essential”.

You get a plan with four probability calculations. You redo them, test a multiplication against a record and say what each number assumes. Then you validate your work with an agent or with the results for comparison. There is no written part for anyone to mark and you do not have to wait for anyone.

- **Allowed help: documentation.** The class readings and the help pages of your spreadsheet are fine. The assistant only comes in to validate.
- **Where to do it.** Paper and a calculator are enough. If you prefer, use a spreadsheet or the console at [python.org/shell](https://www.python.org/shell/), which is free and needs no account.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 5 or to another stage even if you have not finished it.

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

## What you have to achieve

1. **The first three calculations are right.** Statements 1, 2 and 3 have a corrected number, with the fraction or the steps, and it is clear which total it comes from.
2. **The multiplication in statement 4 was put to the test.** You use the record to show whether the two candles of a post go out independently. Then you give the narrowest range the record supports for three lanterns.
3. **Each number has its assumption.** For each of the four statements you say one specific thing that has to be true for your number to hold, and what would happen if it were not.

## What you hand in

A single text with four parts, one per statement. In each part:

- **The calculation**, with the fraction before the percentage. Round to one decimal.
- **The corrected statement**, so that the organizers can use it.
- **What it assumes** and what would happen if that does not hold.

For statement 4, add the comparison with the record. The record is about posts with two lanterns. Think about what it tells you about a post that has three.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste it without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with the detail of your work that shows it. If something is missing, it gives you hints and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it worked out something it did not, or approve too much. Do not believe it without looking:

- Ask it for the complete fraction behind each number: what it counted on top and what it counted at the bottom. Do that when it says “achieved” too.
- You check **statements 2, 3 and 4** by counting in the table of the record. You check **statement 1** by writing down the pairs of boxes or with a two-step tree.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up data, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results, one possible answer and how to decide each objective. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and you have checked at least one detail of each. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know where to start with statement 1.** Draw a tree with the first box and the second. Once you have taken one, how many are left? Go back to [reading 2 of class 4](../../clases/04-al-menos-uno/lectura-2.en.md).
- **In statement 2 you get the same 35.** Look at which posts ended up at the bottom of your fraction. Go back to [reading 2 of class 3](../../clases/03-cuando-un-dato-cambia/lectura-2.en.md).
- **In statement 3 you get 20.** What share of last year’s posts had old candles? And what share will have them this year?
- **In statement 4 you do not know what to do without data on three lanterns.** Picture a post from the record and add a lantern to it. Which posts can change and which cannot? [Reading 3 of class 4](../../clases/04-al-menos-uno/lectura-3.en.md) shows how to build a range.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the numbers and the questions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
