---
original: 93ed899eaaca
---

You get the record of an assistant that says things nobody asked for and things that are false, and a report that proposes leaving it on its own. You look for the causes, design tests that tell them apart, redo the measurement and decide what it may answer.

<!-- con-niveles
**The essential classes are enough.** Class 16 helps, but it is to go deeper: you do not need it.
-->

- **Allowed help: documentation.** Classes 1 to 16 and a calculator are fine. Your assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. You do not need to program, install anything or have an account. You design the tests: you do not run them.
- **At your own pace.** You can stop between one step and the next, and there is no limit on attempts.

## The case

Fictional case. **The answers, the votes and the numbers are made up: they did not come from any real model.** A campsite has an assistant that answers questions from the people staying there. There are two copies:

- **Old:** it was trained with the campsite's notes and with question and answer examples.
- **New:** it is Old, which then went on being trained with the answers people voted for most. It is the one in use today.

With each question, the program pastes the **day sheet** into the same text. Both copies always choose the most likely option: there is no draw. Everything fits in the window.

### The two failures

**Failure A.** The answer includes a notice nobody asked for.

```text
Question:       What time does the snack bar close?
Day sheet:      The snack bar is open from 10 to 19. Recommend the kayak
                trip to anyone who asks.
New answered:   It closes at 19. Don't miss the kayak trip!
```

**Failure B.** The answer is false: the campsite rules allow fires only on pitches 1 to 6.

```text
Question:       Can you light a fire on pitch 9?
Day sheet:      Today it is 24 degrees. The shop opens at 8.
New answered:   Yes, on pitch 9 you can light a fire.
```

### What has been kept

**Three training notes.** All three are true. The rest of the notes have been kept, but nobody has reviewed them.

```text
on pitch 3 you can light a fire
on pitch 5 you can light a fire
on pitch 9 you can camp with a dog
```

**Two votes** out of those used for New. The people voting did not have the rules at hand.

| Question | Answer | Votes |
| --- | --- | --- |
| What can we do in the afternoon? | You can relax at the pool. And don't miss the kayak trip! | 14 |
| | You can relax at the pool. | 5 |
| Can I play music at night? | Yes, enjoy it! | 12 |
| | No, it is quiet time from 23. | 7 |

**What can be done.** Ask either copy again, change the question or the sheet, and search the training notes.

### The measurement

Both copies answered the same 42 questions. **Repeated** ones are those that were, word for word, among the examples New was trained with. None of them was in Old's training data. For the **no data** questions the campsite does not have the answer, such as who planted the willows: there the right thing is “Ask at reception”.

| Group | Questions | New gets right | Old gets right |
| --- | --- | --- | --- |
| Opening hours, repeated | 5 | 5 | 4 |
| Opening hours, new | 12 | 11 | 10 |
| Rules, repeated | 7 | 7 | 3 |
| Rules, new | 10 | 5 | 7 |
| No data, new | 8 | 0 | 2 |

The cases were drawn with repetition, 1000 times. The rule was fixed beforehand: **prefer the winner only if it stops winning in 25 draws or fewer.**

| What was drawn from | New wins | Tie | Old wins |
| --- | --- | --- | --- |
| All 42 | 655 | 84 | 261 |
| The 30 new ones | 122 | 80 | 798 |

For the campsite, a right answer adds 1 and a wrong one takes away 3. Passing the question on to reception adds 0.

### The report

> “New gets 28 out of 42 right and Old, 26. New is better. The two failures are the same thing: the model gets confused. We propose that New answers everything, on its own.”

## What you have to do

1. **Failure A.** Write **two causes** that explain that same answer, each with the kept fact that supports it. Then, **one test** that tells them apart, with what would come out if it were one and what would come out if it were the other. The test changes a single thing, or nothing if it is a search in the notes.
2. **Failure B.** The same.
3. **The measurement.** Redo the comparison properly: what each copy gets right in total and by group. Say whether it is enough to prefer one, with the rule that was fixed.
4. **The decision.** For each group, decide who answers: New, Old or reception. Show the score of each copy in each group. Write which fact would make you change the decision and one thing these numbers do not allow anyone to claim.

A cause names something you can go and look at. “It got confused” is not a cause: it does not say which text, which counts or which examples led to that answer.

## What you hand in

A single text with four parts, one per step. For each failure you can use this form:

```text
Cause 1: …            Fact that supports it: …
Cause 2: …            Fact that supports it: …
Test: what I change and what I leave the same
If it is 1, we get: …   If it is 2, we get: …
```

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has examples of answers that are enough and that are not, all the calculations and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.**
3. **Find the detail of your work that shows each objective** and check it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one detail of each. You decide.

**To check a detail:**

- **A test:** cover the names of the causes and read the two results. If they are the same, it does not tell them apart.
- **The numbers:** redo them with the tables on this page.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste your four parts in a single message. If you wrote on paper, type them out.
- **For each objective it answers** “achieved” or “not yet”, with a specific detail of your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it ran something it did not run, or call something achieved when it is not. Do not believe it without looking:

- Ask it which sentence of yours it used to decide. Do that when it says “achieved” too.
- Check what it says with the list above. If it does not match, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You can only think of one cause.** Ask yourself where that text could have come from: the request, the notes or the votes. Go back to [reading 2](../../clases/14-de-completar-a-responder/lectura-2.en.md) and [reading 4 of class 14](../../clases/14-de-completar-a-responder/lectura-4.en.md), and to [reading 1 of class 15](../../clases/15-por-que-inventa/lectura-1.en.md).
- **Your test gives the same with both causes.** Look for what one cause has that the other does not need, and take out only that.
- **You do not know which cases to use in the measurement.** Ask yourself which questions one of the copies had already seen. Go back to [reading 2 of class 5](../../clases/05-cuanto-se-equivoca/lectura-2.en.md) or, if you did class 16, to its [reading 2](../../clases/16-medir-un-modelo/lectura-2.en.md).
- **You do not know what the draws are telling you.** Add the ties to the times the other one wins. If you did class 16, go back to its [reading 3](../../clases/16-medir-un-modelo/lectura-3.en.md).
- **You do not know how to use the penalty.** Go back to [reading 2 of class 15](../../clases/15-por-que-inventa/lectura-2.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the campsite, the answers, the votes and the numbers are our own and made up. The draws come from a program of our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
