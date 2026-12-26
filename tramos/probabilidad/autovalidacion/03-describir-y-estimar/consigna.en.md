---
original: 1269cb3c6287
---

# Challenge 3 · Describe data and say how much an estimate can vary

**Status: draft.** It covers classes 9 to 12 and can be solved with what you have seen up to class 12.

**If you did only the essential classes, there is a shorter version.** The median, the quartiles and what to do with odd data use class 9, which is to go deeper: you can skip them. In the summary, use the 16 measured weights and work out only the mean and the standard deviation. Do the other three parts in full and validate with “essential”.

You get a few weights written down at the exit of a park. You summarize them, make two decisions with them and say how far to trust what you estimated. Then you validate your work with an agent or with the results for comparison. There is no written part for anyone to mark and you do not have to wait for anyone.

- **Allowed help: documentation.** The class readings and the help pages of your spreadsheet are fine. The assistant only comes in to validate.
- **Where to do it.** Paper and a calculator are enough. If you prefer, use a spreadsheet or the console at [python.org/shell](https://www.python.org/shell/), which is free and needs no account.
- **How long it takes.** About an hour and a half. The standard deviation by hand is the longest part. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 13 or to another stage even if you have not finished it.

## The case

Fictional case. A park has no bins: everyone carries their trash down in their backpack. On a long weekend 2000 people go up. The park wants to choose a bag to give away at the entrance and to book a truck.

**The sample.** It drew 17 numbers from the 2000 tickets and weighed the trash of those people on their way out. The weights are in grams, in the order they came down:

```
90, 130, 0, 50, 160, 30, 550, (not weighed), 100, 50, 130, 80, 110, 50, 170, 90, 130
```

- The **0** is from someone who had nothing to throw away.
- **(not weighed)** is from someone who came down when the scale had no batteries.
- The **550** is from a family that gave all its trash to one person. It happens every weekend.

**The bag.** There are three sizes: up to 100, up to 150 and up to 200 grams. The park wants the smallest one that is enough for **at least 3 out of 4 people**.

**The truck.** It carries up to 250 kilos per trip. One or two trips have to be booked in advance. If they book one and it is not enough, the trash stays at the entrance.

**Two proposals** to improve the estimate:

- **Rita:** “Let’s draw more tickets, until we have 64 weights. The standard error goes down to half. Besides, with more people the weights will be more alike and the 100 bag will be enough.”
- **Omar:** “Let’s weigh the 400 people on the guided tours. Halfway up, the guide collects everyone’s trash in a container at the viewpoint. With 400 data points, the error is much smaller than with 64.”

## What you have to achieve

1. **The summary is calculated correctly.** How many data points go in, mean, median, Q1, Q3, interquartile range and standard deviation, with their unit. You say what you did with the 0, with the missing weight and with the 550.
2. **Each decision uses the number it needs.** The bag comes from counting how many people it is enough for. The truck comes from an estimated total, with how far off that estimate usually is.
3. **You tell apart what improves with more data and what does not.** You separate what is true from what is false in what Rita says and in what Omar says, with a reason from this case.

## What you hand in

A single text with four parts:

- **The summary**, with the data in order and the seven numbers. Show where the standard deviation comes from: the sum of the squares or the formula you used in the spreadsheet.
- **The bag:** which one you choose and how many of the people weighed each size is enough for.
- **The truck:** how many kilos you estimate for the 2000 people, how far off that estimate usually is and how many trips you would book. The standard error is about the mean per person: think about how much it is for the total.
- **The answer to Rita and Omar:** which part of each proposal you accept and which you do not, and why.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste it without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with the detail of your work that shows it. If something is missing, it gives you hints and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it worked out something it did not, or approve too much. Do not believe it without looking:

- Ask it for the calculation behind each number. Do that when it says “achieved” too.
- You check **the summary** with a spreadsheet: `AVERAGE`, `MEDIAN`, `QUARTILE.INC` and `STDEV.P`. You check **the bag** by counting in the ordered list.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up data, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results, one possible answer and how to decide each objective. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and you have checked at least one detail of each. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know how many data points there are.** Ask yourself which one was measured and which was not. Go back to [reading 3 of class 9](../../clases/09-mediana-y-cuartiles/lectura-3.en.md).
- **You do not remember the quartiles with an even number of data points.** The list is split into two equal halves. It is in [reading 2 of class 9](../../clases/09-mediana-y-cuartiles/lectura-2.en.md).
- **You do not remember the standard deviation.** The four steps are in [reading 2 of class 10](../../clases/10-cuanto-varia/lectura-2.en.md).
- **You have the error of the mean and do not know what to do about the truck.** If the mean moves by 10 grams per person, by how many kilos does the total for 2000 move? The standard error is in [reading 2 of class 12](../../clases/12-variacion-entre-muestras/lectura-2.en.md).
- **You do not know what to answer Omar.** Ask what someone on a guided tour has in their backpack on the way out. Go back to [reading 1 of class 11](../../clases/11-a-quien-representa-la-muestra/lectura-1.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the data and the questions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
