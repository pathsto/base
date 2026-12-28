---
original: dfed55a9881e
---

You get a few weights written down at the exit of a park. You summarize them, make two decisions with them and say how far to trust what you estimated.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** The median, the quartiles and what to do with odd data use class 9, which is to go deeper: you can skip them. In the summary, use the 16 measured weights and work out only the mean and the standard deviation. Do the other three parts in full. This page calls it “essential” and calls the other one “full”.
-->

- **Allowed help: documentation.** The class readings and the help pages of your spreadsheet are fine. The assistant only comes in once you have finished, if you want hints.
- **Where to do it.** Paper and a calculator are enough. If you prefer, use a spreadsheet or the console at [python.org/shell](https://www.python.org/shell/), which is free and needs no account. The standard deviation by hand is the longest part.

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

## What you hand in

A single text with four parts:

- **The summary**, with the data in order and the seven numbers. Show where the standard deviation comes from: the sum of the squares or the formula you used in the spreadsheet.
- **The bag:** which one you choose and how many of the people weighed each size is enough for.
- **The truck:** how many kilos you estimate for the 2000 people, how far off that estimate usually is and how many trips you would book. The standard error is about the mean per person: think about how much it is for the total.
- **The answer to Rita and Omar:** which part of each proposal you accept and which you do not, and why.

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the results, one possible answer and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Start with part 1,** which has the results. If something does not match, look for the mistake in your calculation before going on.
3. **Go objective by objective.** Find the detail of your work that shows each one and check it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all three objectives are “achieved”** and you have checked at least one detail of each. You decide. <!-- con-niveles In the essential version it is all three as well; from objective 1, only the number of data points, the mean and the standard deviation count.-->

**To check a detail:**

- You check **the summary** with a spreadsheet: `AVERAGE`, `MEDIAN`, `QUARTILE.INC` and `STDEV.P`. You check **the bag** by counting in the ordered list.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it before you open the solution. A free one will do.

<!-- con-niveles - **Fill in the line “Version I did”,** near the top of the text, before you send it.-->
- **When it asks for your work,** paste your four parts in a single message.
- **For each objective it answers** “achieved” or <!-- con-niveles “not yet” (or “not applicable”, if you did the essential version),--><!-- sin-niveles -->“not yet”,<!-- /sin-niveles --> with the detail of your work that shows it. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it worked out something it did not, or call something achieved when it is not. Do not believe it without looking:

- Ask it for the calculation behind each number. Do that when it says “achieved” too.
- Check what it says with the list above. If it does not match, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up data, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know how many data points there are.** Ask yourself which one was measured and which was not. Go back to [reading 3 of class 9](../../clases/09-mediana-y-cuartiles/lectura-3.en.md).
- **You do not remember the quartiles with an even number of data points.** The list is split into two equal halves. It is in [reading 2 of class 9](../../clases/09-mediana-y-cuartiles/lectura-2.en.md).
- **You do not remember the standard deviation.** The four steps are in [reading 2 of class 10](../../clases/10-cuanto-varia/lectura-2.en.md).
- **You have the error of the mean and do not know what to do about the truck.** If the mean moves by 10 grams per person, by how many kilos does the total for 2000 move? The standard error is in [reading 2 of class 12](../../clases/12-variacion-entre-muestras/lectura-2.en.md).
- **You do not know what to answer Omar.** Ask what someone on a guided tour has in their backpack on the way out. Go back to [reading 1 of class 11](../../clases/11-a-quien-representa-la-muestra/lectura-1.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the case, the data and the questions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
