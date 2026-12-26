---
original: 38392fa527b3
---

# Challenge 2 · Choose a threshold from the base rate and the cost of each error

**Status: draft.** It covers classes 5 to 8 and can be solved with what you have seen up to class 8.

**The essential classes are enough.** Classes 6 and 7 also practice this, but they are to go deeper: you do not need them.

A microphone warns which beehives are about to lose half of their bees. You choose the score from which it should give an alert in two different fields and defend your choice. Then you validate your work with an agent or with the results for comparison. There is no written part for anyone to mark and you do not have to wait for anyone.

- **Allowed help: documentation.** The class readings and the help pages of your spreadsheet are fine. The assistant only comes in to validate.
- **Where to do it.** Paper and a calculator are enough. If you prefer, use a spreadsheet or the console at [python.org/shell](https://www.python.org/shell/), which is free and needs no account.
- **How long it takes.** About an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 9 or to another stage even if you have not finished it.

## The case

Fictional case. A cooperative looks after 2000 beehives: 1000 in the **hills** and 1000 on the **plain**. Every so often a hive **swarms**: half of the bees leave and do not come back. A microphone listens to each hive and gives it a whole-number score from 1 to 6. The higher the score, the more it sounds like a hive about to swarm.

**The rule.** There is an alert if the score is **greater than or equal to the threshold**. With threshold 1 there is an alert for every hive and with threshold 7, for none.

**The trial.** They opened 80 hives to find out how they were. 20 were about to swarm and 60 were calm.

| Score | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|
| About to swarm | 1 | 1 | 2 | 4 | 5 | 7 | 20 |
| Calm | 22 | 15 | 11 | 7 | 4 | 1 | 60 |

**The two fields.** In a spring week, 10 of every 100 hives in the hills and 4 of every 100 on the plain are about to swarm.

**The costs.** Going to see a calm hive costs 2 hours. A hive that swarms without an alert costs 20 hours more than if it is seen to in time.

**The settings.** The 2000 microphones come with one shared threshold. Each field can have its own, and keeping it that way takes 30 more hours per week.

**What Nadia, who works in the hills, says:** “With threshold 6, 7 of every 10 alerts are true. With any other, fewer are. Let’s use 6.”

## What you have to achieve

1. **The errors are counted and scaled to each field.** For the seven thresholds, the false positives and false negatives of the trial. Then the weekly cost of each threshold in the hills and on the plain.
2. **The decision comes from the costs.** You say which threshold is best in each field, whether it is worth having two different ones and what you answer Nadia, with numbers.
3. **You say what would change it and what it assumes.** One specific change in a cost or a base rate that would move your choice, with the calculation that shows it. And something that has to be true for the trial to be useful in the fields.

## What you hand in

A single text with four parts:

- **The table.** One row per threshold, from 1 to 7: false positives and false negatives in the trial, weekly cost in the hills and weekly cost on the plain. Write out the whole calculation for one row.
- **The recommendation for the cooperative:** which threshold you would use in each field, whether one or two is better, and with which numbers.
- **The answer to Nadia,** in three or four sentences. It has to say which part of that statement is true.
- **What would make you change** and what your calculation assumes.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste it without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with the detail of your work that shows it. If something is missing, it gives you hints and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it worked out something it did not, or approve too much. Do not believe it without looking:

- Ask it for the whole calculation of one threshold: how many errors it counted in the trial, how many hives in the field they stand for and how many hours they cost. Do that when it says “achieved” too.
- You check **the errors** by adding up in the table of scores. You check **the costs** by redoing one row with the calculator.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up data, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results, one possible answer and how to decide each objective. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and you have checked at least one detail of each. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know whether a score equal to the threshold gives an alert.** It does. See [reading 1 of class 8](../../clases/08-donde-poner-el-umbral/lectura-1.en.md).
- **Your errors do not add up.** With each threshold, the hives about to swarm that get an alert plus those that do not have to add up to 20.
- **You do not know how to go from 80 hives to 1000.** Start with how many of the 1000 are about to swarm. How many does each of the 20 in the trial stand for? Go back to [reading 3 of class 8](../../clases/08-donde-poner-el-umbral/lectura-3.en.md).
- **You do not know what to tell Nadia.** Compare how many hives leave without an alert with her threshold and with yours. [Reading 3 of class 5](../../clases/05-de-la-tasa-base-a-la-alarma/lectura-3.en.md) explains what that percentage does not decide.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the numbers and the questions are our own, and they do not describe a real device. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
