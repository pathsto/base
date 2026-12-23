---
original: d6250a291254
---
# The report on the choir’s assistant

Fictional case. A choir trains a small model to answer messages: rehearsal times, sheet music and absences. These are its notes.

**Training.** A copy was saved after each pass. Average surprise, in bits:

| Pass | On its text | On messages it did not see |
| --- | --- | --- |
| 1 | 2.9 | 3.0 |
| 2 | 2.1 | 2.4 |
| 3 | 1.6 | 2.2 |
| 4 | 1.2 | 2.5 |
| 5 | 0.9 | 2.9 |

**Test.** 40 messages. The baseline always gives the most common answer in the training data. Afterwards it was found that 12 were already in the training text.

| | Right in the 12 repeated ones | Right in the 28 new ones |
| --- | --- | --- |
| Model | 12 | 18 |
| Baseline | 8 | 14 |

**Use.** The window is 600 tokens and 150 are reserved for the answer. The instructions take 120 and the conversation, 380. Faced with a question, the first token of the answer has this row: `yes` 0.5, `no` 0.4, `maybe` 0.1. In a draw, the first option whose running total is greater than the number comes out.

**False answers.** There were three in the week. The training data was searched and no false sentence turned up.

The report claims:

- **K.** It is best to keep the copy from pass 3, because it has the least surprise on the messages it did not see.
- **L.** The model beats the baseline by 8 right answers over the 40 messages, and half of that difference comes from the repeated ones.
- **M.** The instructions and the conversation fit whole, and there are still 100 tokens to spare.
- **N.** From pass 3 to pass 5, the model gets better on its text and worse on what it did not see.
- **O.** If the first token is drawn and you get 0.50, the answer begins with `yes`.
- **P.** When the repeated ones are taken out, the model goes down from 75% to 64% and the baseline stays at 55%.
- **Q.** On the new messages, the model is still above the baseline, now by 4 right answers.
- **R.** Since the training data has no false sentences, the three false answers came from the draw.
- **S.** With temperature 1/2, `maybe` goes from 0.1 to about 0.02.

There are **four** claims that do not hold up with the notes. Find them, write the calculation or the reason and correct each one. For the other five, write in one line why they hold up.

The case is our own.
