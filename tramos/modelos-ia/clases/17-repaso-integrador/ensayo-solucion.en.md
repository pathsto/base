---
original: 5b31bd7449cc
---
# One answer for the rehearsal

You do not need to have used these words. Look for whether you said the idea.

**1. The prediction.** After `knit`: `knit` 1/2 and `purl` 1/2. After `purl`: `knit` 1/4, `purl` 1/2 and `<end>` 1/4. In the `knit` row there is a tie and `knit` wins, because it comes first. It writes `knit` eight times and the limit cuts it.

**2. The measurement.** The four probabilities are 1/2, 1/2, 1/2 and 1/4. The surprises are 1, 1, 1 and 2 bits. The average is 5 / 4 = 1.25.

**3. Two causes and a test.** The most likely one is that the table looks only at the last token: its `knit` row is the same for the first and for the second. Another is that the training text has a line with three knits in a row. The test is to search for `knit knit knit` in the text. If it is not there, the table put it together by joining pairs; if it is, it may have copied it. Here the text is in front of you and it is not there, so the second one is ruled out.

Proposing a table that looks at the last two tokens is valid too. With this text, after `knit knit` it always gives `purl`. If the text had a triple knit, it would sometimes give `knit`.

“It was bad luck in the draw” describes what came out, but it is not enough: without a draw, in point 1, too many knits come out as well.

**4. The change.** `<end>` goes up, because the new line adds one `purl` → `<end>`. It also adds one `purl` → `purl`, which ends at 3/6. The `knit` row does not change: the new line has none. Point 2 gets better: the first three stay at 1 bit and the last one goes down from 2 to 1.585, so the average is 1.146. With the table, 1.60 and 1.15 are fine too. Saying which way each thing moves and why is enough.

**5. Your project.** There is no single answer. Check that you named a decision, the reason and a result that would make you change it.

**Follow-up questions.**

- No. Surprise says how much probability it gave to what came next. Whether the edge is right is decided with the rule of two and two.
- Because its row is the same for the first `knit` and for the second.
- That your explanation works for that change. Another one could have predicted the same.

## Checklist to compare

| What | Did you say it? Copy the sentence |
| --- | --- |
| Both rows as probabilities | |
| The tie and how it is settled | |
| The four surprises and their average | |
| Two different causes for the same error | |
| A test with one result for each cause | |
| The prediction of the change and its reason, **before** looking | |
| Which row does not change and why | |
| A decision of your own and what would change it | |
| The answer to a follow-up question, with its reason | |

The empty lines tell you what to rehearse again. For that you need a case you do not know: ask someone to write a line of eight words using only two different words, and build the table.

If you have nobody to ask, toss a coin eight times for the training text and four more for a text the model did not see. Close both with `<end>`. If some pair in the second never appeared in the first, say why you cannot average. For point 3, use the rule “never three the same in a row” and check whether the table can break it, and whether the training text already did. For point 4, add a line of two words. Choose the follow-up question with the die.

A complete checklist does not replace the oral either.

All the material is our own.
