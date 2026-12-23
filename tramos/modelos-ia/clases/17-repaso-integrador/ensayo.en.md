---
original: 8b6f405ebfeb
---
# The oral rehearsal

**Allowed help: no help.** You can use paper, a calculator and the surprise table from class 5. Do not read “The case” until you have the clock ready. It is fictional.

It is a rehearsal. It shows you where you get stuck and it does not count as the stage’s oral, not even if you do it with another person. It does not include the challenges or the questions from two other stages either. For those, on another day, choose one question from the final self-assessment of two stages you have already taken and answer it out loud.

## Get ready (5 min)

Choose how you will do it:

- **With another person.** Both of you open this page. Do not scroll to the end yourself: the result of the change is there. The other person watches the clock, reads you that result only when you have said your prediction and asks you one of the follow-up questions. They do not need to know the subject.
- **Without another person.** Talk out loud all the same, as if you were explaining it to someone. Do not write it beforehand. If you can, record yourself to compare later, and delete the recording when you finish. At the end, answer one follow-up question.
- **If you do not speak or cannot do it out loud right now.** Choose one of the two above and do it the way you always communicate: with signs, with an app that reads what you type or writing without stopping. If your way takes longer, go on until you finish and write down how long you used.

This way of dividing the time is ours. Whoever gives you the oral may use another.

| Minutes | What you do |
| --- | --- |
| 0 to 4 | Point 1: you predict |
| 4 to 8 | Point 2: you measure |
| 8 to 13 | Point 3: you propose causes and a test |
| 13 to 17 | Point 4: you predict the change and look at the result |
| 17 to 20 | Point 5 and one follow-up question |

## The case (20 min)

Start the clock and only then read.

A knitting workshop trains a model of pairs with the instructions for a ribbed edge. In that stitch there are **always two knits and two purls, never three the same in a row**. This is the whole text:

```text
knit knit purl purl knit knit purl purl <end>
```

| Current | `knit` | `purl` | `<end>` |
| --- | --- | --- | --- |
| `knit` | 2 | 2 | 0 |
| `purl` | 1 | 2 | 1 |

If there is a tie, the option that comes first wins. It stops at 8 words, counting the first.

1. Say the probabilities in each row. Start at `knit` and always choose the most likely one: what does it write?
2. A piece the model did not see says `knit knit purl purl <end>`. Work out the average surprise from the first `knit`: there are four predictions.
3. Drawing, the model wrote `knit knit knit purl`. Say a likely cause and another one that would explain the same. Say a test and what you expect with each one.
4. Another line is added to the training text: `purl purl <end>`. Predict what happens to the probability of `<end>` after `purl`, whether the `knit` row changes and whether point 2 gets better or worse. Only then look at the result, at the end of the page.
5. Tell a decision from your project and what would make you change it. If you have not started it, say which text you would use and which part you would not show it.

**Follow-up questions, to choose one.** If you are on your own, choose with a die: 1 or 2, the first; 3 or 4, the second; 5 or 6, the third. “Does a lower surprise mean that the knitting is right?”. “Why can a table of pairs not count to two?”. “You got the prediction right. What does that prove?”.

If you are stuck for more than a minute, write down where and go on to the next one. At 20 minutes, stop, unless your way takes longer. What was left out is a result too.

## Write down and compare (15 min)

1. Without correcting anything, write in one line what you said on each point and where you got stuck. Next to it, your confidence from 1 to 5.
2. Paste those lines on the site and only then open the solution. Next to each line of its list, copy the sentence you said. If there is no sentence, that point is missing.

## The result of the change

Do not read it before saying your prediction. The `purl` row becomes `knit` 1, `purl` 3 and `<end>` 2. `<end>` after `purl` goes from 1/4 to 2/6, 0.333. The `knit` row does not change. The average in point 2 goes down from 1.25 to about 1.15 bits.

The case and the way of dividing the time are our own. What the oral asks for comes from the [stage plan](https://github.com/pathsto/base/blob/main/tramos/modelos-ia/tramo.en.json).
