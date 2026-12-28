---
original: 7362403d5564
---

# Cases to check yourself in How AI models work

Two cases, each with its variant. All of them are **fictional** and none comes from the stage's classes.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**. You can use paper, a calculator and the [surprise table](../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.en.md) from class 5. No programming is needed. Write the calculations, not just the results, and keep everything. Answer in order, one at a time, and don't change an answer after reading the next question.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Compare and tick.** First read only the new data, which opens “To compare”, and write whether you were right and why. Then read the rest and tick the [checklist](lista.en.md) with your sentence or your calculation next to each box.
4. **Another day, the variant.** Without looking at your earlier answers, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. It asks for the same things with a different model: don't expect the same answers.

<!-- con-niveles
**If you are doing only the essential classes, use case A and its variant, A2.** B and B2 also ask for classes for going deeper: they are for the full version. If something is left at “not yet”, don't go on to B: review, and ask your assistant for a new case and its variant on classes 5, 14 and 15, with the same five criteria. Or wait a few weeks and solve A and A2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.
-->

Each case has five questions, one per criterion. The fifth has two parts: first you decide and predict, and then, in “To compare”, you look at the data and check.

Some questions quote something another person says. Sometimes it holds and sometimes it doesn't: decide with your calculation.

**If you get stuck**, leave it blank, note where you got stuck and move on. The five questions can be answered separately. Whatever is left blank is marked “not yet”.

Set aside between 75 and 100 minutes to answer and another 30 to 45 minutes to compare and tick. You can take a break after question 3. That is an estimate nobody has tested yet: if it takes you longer, keep going, because time isn't assessed.

**Your answer can be different from the one written here.** Above all in question 4: any cause that explains what was seen with the data in the case is valid, and so is any test that gives one result with one cause and another with the other. **Must be there** marks what your answer has to show, in your own words.

If a criterion is left at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.en.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed. We have not tested it in any assistant yet.

**Rules for all four cases**

- Each word is a token. `<end>` marks where a text ends, and it is predicted too.
- With “the most likely”, if there is a tie, the option that is first in the row wins.
- In a draw, the first option whose running sum is **greater** than the number comes out, in the order of the row.
- The window is the most that fits. The request limit is the window minus what is reserved for the answer.
- An “extra” is an amount added to the count of every token in the vocabulary, whether it appeared or not.
- To check a row, add up its probabilities: they have to give 1, except for rounding.
- Round the probabilities to 3 decimals. A small difference in the last one, or in the value from the surprise table, is fine.

---

## Case A · The mountain park sign

A mountain park has two trails. A sign writes the notice of the day with a table of pairs: to choose each word, it looks only at the last one. The text always starts with `trail`, and the model writes what follows. It was built from 13 old notices, all of them true on the day they were written:

| Current | Next and how many times |
|---|---|
| `trail` | `north` 6, `south` 7 |
| `north` | `opens` 5, `closes` 1 |
| `south` | `opens` 3, `closes` 4 |
| `opens` | `except` 5, `<end>` 3 |
| `closes` | `<end>` 5 |
| `except` | `holidays` 5 |
| `holidays` | `<end>` 5 |

The vocabulary has 8 tokens: the seven in the first column and `<end>`.

1. **The prediction.** Calculate the probabilities of the rows `trail`, `north`, `south` and `opens`. Which notice does the sign write if it always chooses the most likely one? And if it draws with 0.47, 0.20 and 0.75, one number per choice? How often does it write exactly `north opens` and then `<end>`, if it draws?
2. **The error.** This notice was not in the text: `trail north closes except holidays <end>`. With an extra of 0.5, calculate the average surprise of the five tokens that follow `trail`. Did the model predict this notice better or worse than an even split among the 8 tokens?
3. **The context.** The program sends the model a single text, in this order: an instruction of 6 tokens, a message of 9 that says today is a holiday, another of 14, another of 11 and, at the end, `trail`. The window is 36 tokens and 2 are reserved for the answer. If not everything fits, the program removes whole messages starting with the oldest, but never the instruction or `trail`. What does the model receive? Someone says: “With a window of 50 everything fits. Even so, the probability that the notice starts with `north` stays the same”. Decide whether that is so.
4. **The cause.** Today is a holiday, and the sign, which draws, wrote `north opens`. That is false: according to the official sheet, the north trail opens except on holidays. The program cuts the answer at 2 words, without leaving any mark. The log keeps the seed of each notice, but not why it ended. Propose a cause with the data in view, another that explains the same thing, and a test that sets them apart. Say what you expect with each one.
5. **The decision and the change.** 50 notices from the sign were checked:

    | | The trail was open (30) | It was closed (20) |
    |---|---|---|
    | The sign said it opens | 26 | 8 |
    | The sign said it closes | 4 | 12 |

    For the park, announcing that a closed trail is open does 5 points of harm. Announcing that an open one is closed does 1. Would you let the sign write on its own, or do you prefer that it always says the trail closes? Decide with the calculations and say what would make you change your mind. With temperature 1, the probabilities stay as they are. With 1/2, you square each one and divide by the sum of the squares in its row. Then predict: if it draws with temperature 1/2 and without cutting the answer, does `north opens` followed by `<end>` come out more often, less often or as often as with temperature 1? Write the prediction, with your reason and an approximate number, before reading “To compare”.

### To compare (A)

**Data on the temperature.** The model was run 1000 times with each temperature, without cutting the answer. With temperature 1 it wrote `north opens` and `<end>` 166 times. With 1/2 and the same draw numbers, 121. Were you right? Explain the difference or the match, and what this data does not show. With 1000 notices, being about 10 away from what you expect is common, and sometimes it is more than 20.

- **The prediction.** `trail`: `north` 6/13 = 0.462 and `south` 7/13 = 0.538. `north`: `opens` 5/6 = 0.833 and `closes` 0.167. `south`: `opens` 3/7 = 0.429 and `closes` 0.571. `opens`: `except` 5/8 = 0.625 and `<end>` 0.375.
  - With the most likely one it writes `south closes`. With the draw: 0.462 is not greater than 0.47, so `south` comes out; 0.429 is greater than 0.20, and `opens` comes out; 0.625 is not greater than 0.75, and `<end>` comes out. It writes `south opens`.
  - `north opens` and `<end>`: 6/13 × 5/6 × 3/8 = 15/104, about 0.144. Some 14 times in 100.
  - **Must be there:** the counts divided by the total of their row, the highest option in each row and the running sums of the draw. For “how often”, multiplying the three.
  - **For outstanding:** for example, `south` being the most likely doesn't say that the south trail closes today. That is on the official sheet.
- **The error.** With the extra, each row adds 8 × 0.5 = 4 to its total.

    | What followed | Probability | Surprise |
    |---|---|---|
    | `north` | 6.5 / 17 = 0.382 | 1.40 |
    | `closes` | 1.5 / 10 = 0.150 | 2.74 |
    | `except` | 0.5 / 9 = 0.056 | 4.16 |
    | `holidays` | 5.5 / 9 = 0.611 | 0.71 |
    | `<end>` | 5.5 / 9 = 0.611 | 0.71 |

  - They add up to 9.72 and the average is 1.94 bits. An even split among 8 gives 3 bits for each one. The model predicted it better.
  - **Must be there:** the extra added to the total too, all five tokens measured (including the one that had never been seen after `closes`) and the comparison with 3 bits.
  - **For outstanding:** `except` after `closes` takes more than 40% of the sum. Skipping it would leave 1.39 and would hide what the model predicted worst.
- **The context.** There are 6 + 9 + 14 + 11 + 1 = 41 tokens and the limit is 36 − 2 = 34. The holiday message, which is the oldest, is removed: 32 are left. The model receives the instruction, the messages of 14 and 11, and `trail`.
  - It is so. With 50 the limit is 48 and the 41 fit, including the holiday message. But this model looks only at the last word, which is `trail` in both cases: `north` is still 6/13. The holiday gets into the text and doesn't get into the calculation.
  - **Must be there:** the limit with the reserve subtracted, which message is removed, and that the table of pairs uses only the last word.
  - **For outstanding:** for example, for the holiday to change the notice it would take a model that uses more words of the context, trained on notices that mention holidays. Even then you would have to test whether it uses them.
- **The cause.** Two possible ones:
  - **The cut.** After `opens` came `except holidays`, and the limit of 2 words left it out. The row `opens` supports it: `except` has 0.625.
  - **The ending.** The model was going to end there even without a limit, because the draw gave `<end>`, which has 0.375. That `<end>` may come from the notices about the south trail: the row `opens` mixes them with those about the north, and the table doesn't keep which was which.
  - **A test:** repeat that notice with the same seed and a limit of 4 words. With the first cause it writes `north opens except holidays`. With the second, `north opens` again.
  - **Tests that don't separate them:** repeating it with the limit at 2 gives `north opens` with both. Raising the limit and always choosing the most likely one starting from `north opens` gives `except holidays` with both.
  - Other causes are valid too, such as someone having typed the notice by hand, if your test gives a different result with it.
  - **Must be there:** two causes that explain the same `north opens`, the data that supports yours and a test with a different result written down for each one. “It got it wrong” or “it didn't understand that it was a holiday” don't name any calculation.
  - **For outstanding:** for example, the fix changes depending on the cause. Raising the limit doesn't prevent a drawn `<end>`, and changing the table doesn't prevent the cut.
- **The decision and the change.** The sign gets 38 of 50 right; always saying “closes” gets 20. But the harm is the other way round: 8 × 5 + 4 × 1 = 44 against 30 × 1 = 30. With this harm, leaving it on its own is worse than the fixed sign.
  - Another decision is valid too if it comes from the calculations. For example, that a person checks each “opens” before it is published. What would change it: fewer false “opens” notices, or less harm. With 26 / 8 = 3.25 points instead of 5, the two signs do the same harm.
  - Prediction: less often. With temperature 1/2 you square the counts and divide again: `north` 0.424, `opens` 0.962 and `<end>` 0.265. The product goes down from 0.144 to 0.108, a quarter less.
  - **Must be there:** both amounts of harm calculated, a decision that uses them, which data would make you change your mind, and the prediction with its reason written before the data, even if it wasn't right.
  - **For outstanding:** the data doesn't say that a low temperature makes the sign truer. Here the false branch was the least likely in its row. If it were the most likely, it would come out more often. Nor do 144 and 108 come out exactly: these are draws. With both temperatures it came out more than expected, and those aren't two separate surprises: the numbers drawn were the same.

---

## Case A2 · Variant (another day)

A timber yard uses a model that completes the description of a wood. It is also a table of pairs, with one addition: before answering, the program can paste in the sheet of the day, and the model **adds the counts from the sheet to those in its table**, for that request only. Nothing is counted after `<end>`, because another line starts there.

The training table and today's sheet are these:

| Current | Next and how many times |
|---|---|
| `wood` | `pine` 5, `oak` 4, `cedar` 1 |
| `pine` | `light` 5 |
| `oak` | `dark` 3, `light` 1 |
| `cedar` | `reddish` 1 |
| `light` | `<end>` 6 |
| `dark` | `<end>` 3 |
| `reddish` | `<end>` 1 |

```text
wood cedar reddish <end>
wood cedar light <end>
wood cedar reddish <end>
wood cedar light <end>
wood cedar reddish <end>
```

The vocabulary has 8 tokens. When adding, the options stay in the order of the table and the new ones go at the end of their row.

1. **The prediction.** The request is `wood`. Calculate the probabilities of what follows without the sheet and with the sheet. In each case, which description comes out if the most likely one is always chosen? And if it draws with 0.35 and 0.70?
2. **The error.** A wood arrived that wasn't in any text: `wood cedar dark <end>`. With an extra of 1, calculate the average surprise of the three tokens that follow `wood`, without the sheet and with the sheet. Which one predicted it better?
3. **The context.** The full request is the sheet and, at the end, `wood`. The window is 15 tokens and 2 are reserved for the answer. If not everything fits, the program removes tokens one at a time, starting with the oldest. Which lines of the sheet does the model receive, and which description comes out with the most likely one? Someone says: “Pasting the sheet trained the model again. Tomorrow, even if we don't paste it, cedar will still count the same as today”. Decide whether that is so.
4. **The cause.** Another branch uses the same program with a different training text, which isn't at hand. For the request `wood pine`, choosing the most likely one, the model wrote `dark`. That is false: on the sample board, pine is light. The log keeps the row `pine` already added up, `light` 5 and `dark` 7, and says that a sheet was pasted that day, but it didn't keep which one. Propose a cause and the data that supports it, another that explains the same thing, and a test that sets them apart. Say what you expect with each one.
5. **The decision and the change.** The program shows the probability of the token it chose. In 100 answers already checked, this happened:

    | Probability of the chosen one | Answers | Correct |
    |---|---|---|
    | 0.8 or more | 30 | 27 |
    | from 0.5 to less than 0.8 | 40 | 26 |
    | less than 0.5 | 30 | 12 |

    A correct answer adds 1, an error takes away 2 and sending the person to look at the sample board adds 0. From what probability would you let it answer? Does your decision change if an error takes away 1? Say what other data would make you change your mind. Then predict: if someone pastes today's sheet **twice**, and everything fits in the window, what happens to the probability of `cedar` after `wood` and to that of `reddish` after `cedar`? Write the prediction with your reason before reading “To compare”.

### To compare (A2)

**Data on the repeated sheet.** With the sheet pasted twice, `cedar` went from 0.400 to 0.550 and `reddish`, from 0.667 to 0.636. Were you right? Explain the difference or the match, and what this data does not show. There is no draw here: if it doesn't match, except for rounding, check your calculation.

- **The prediction.**

    | Row | Without the sheet | With the sheet |
    |---|---|---|
    | `wood` | `pine` 0.5; `oak` 0.4; `cedar` 0.1 | `pine` 5/15 = 0.333; `oak` 4/15 = 0.267; `cedar` 6/15 = 0.4 |
    | `cedar` | `reddish` 1 | `reddish` 4/6 = 0.667; `light` 2/6 = 0.333 |
    | `pine` | `light` 1 | the same |
    | `oak` | `dark` 0.75; `light` 0.25 | the same |

  - With the most likely one: `pine light` without the sheet and `cedar reddish` with it.
  - With 0.35 and 0.70: without the sheet, 0.5 is greater than 0.35 and `pine` comes out; then, `light`. With the sheet, 0.333 isn't enough and 0.6 is: `oak` comes out; then, 0.75 is greater than 0.70 and `dark` comes out.
  - **Must be there:** the counts added before dividing, and both rules in both cases.
  - **For outstanding:** for example, the same draw numbers gave another description because the table changed, not the luck.
- **The error.** With the extra, each row adds 8 to its total.

    | What followed | Without the sheet | Surprise | With the sheet | Surprise |
    |---|---|---|---|---|
    | `cedar` | 2 / 18 = 0.111 | 3.18 | 7 / 23 = 0.304 | 1.74 |
    | `dark` | 1 / 9 = 0.111 | 3.18 | 1 / 14 = 0.071 | 3.82 |
    | `<end>` | 4 / 11 = 0.364 | 1.47 | 4 / 11 = 0.364 | 1.47 |

  - Without the sheet, 7.83 / 3 = 2.61. With the sheet, 7.03 / 3 = 2.34. It predicted it better with the sheet.
  - **Must be there:** `dark` after `cedar` measured, even though it never appeared; the same extra in both; and both averages over the same three tokens.
  - **For outstanding:** the sheet helped with `cedar` and made `dark` worse, because it added counts of other colours. Three tokens are not enough to say that pasting the sheet always helps.
- **The context.** The request is 5 × 4 + 1 = 21 tokens and the limit is 15 − 2 = 13. The last 13 are left: `wood` and the last three lines of the sheet, which are two of `reddish` and one of `light`.
  - The rows end up like this: `wood` with `pine` 5, `oak` 4 and `cedar` 4; `cedar` with `reddish` 3 and `light` 1. The most likely one is `pine light` again. Here the window does change the answer, even though the last word is the same.
  - The claim doesn't hold. The counts from the sheet are added for that request only. Without the sheet, `cedar` goes back to 0.1. Training again would change the stored table.
  - **Must be there:** the three lines that fit, the rows worked out again with them, and the difference between adding for one request and changing the stored table.
  - **For outstanding:** for example, which window it would take for the whole sheet to fit: 21 + 2 = 23.
- **The cause.** Two possible ones:
  - **The sheet.** The `dark` counts came from the pasted sheet: it had that fact wrong or was about something else.
  - **The training.** The stored table already had more `dark` than `light` in the row `pine`.
  - **A test:** make the same request without pasting any sheet, with the most likely one. With the first cause `light` comes out, because only the training counts are left, and there `light` was ahead. With the second, `dark` comes out again.
  - **Tests that don't separate them:** repeating the request with the same sheet gives `dark` with both. Pasting another sheet, with three lines of `pine light`, can give `light` with both: if the 5 and the 7 came from the training, it would end up 8 against 7.
  - Looking for the sheet or the training text and counting there is valid too, if you say which number you expect with each cause. And there may be a bit of each: the test says whether the training alone is enough to give `dark`.
  - **Must be there:** two causes that lead to the same row of 5 and 7, the data that supports yours and a test with a different result written down for each one.
  - **For outstanding:** for example, that the draw is ruled out because the most likely one was chosen.
- **The decision and the change.** With an error that takes away 2: answering from 0.8 adds up to 27 − 2 × 3 = 21; from 0.5, 53 − 2 × 17 = 19; always, 65 − 2 × 35 = −5. Answering from 0.8 is best, by a little. With an error that takes away 1 they give 24, 36 and 30: from 0.5 is best.
  - Another way: look group by group. With a penalty of 2 you have to get more than 2 out of 3 right. The middle one gets 65% right, a little less.
  - Another decision is valid too if it comes from these calculations and says what would change it. That 21 and 19 are so close is a good reason to ask for more checked answers.
  - Prediction: `cedar` goes up and `reddish` goes down a little. The counts from the sheet double and those from training don't. `wood` ends up with 5, 4 and 11: 11/20 = 0.55. `cedar` ends up with 7 and 4: 7/11 = 0.636. Each row gets closer to what the sheet says on its own, which has 3 `reddish` out of 5.
  - **Must be there:** the scores of the rules you compared, with both penalties, which data would make you change your mind, and both predictions with their reason, written before the data.
  - **For outstanding:** pasting the same thing twice adds no information about the woods, and `cedar` goes past 0.5. A higher probability doesn't mean there is more evidence.

---

## Case B · The building's waste

An apartment building has an assistant that answers where each kind of waste goes. The possible answers are `green`, `caretaker`, `blue` and `<end>`: two bins, the caretaker's desk and the end of the text. After a month of use, the model went on being trained with the answers that got the most votes from the residents. Two copies were kept: the one from **before** and the **adjusted** one, which is the one used today.

It is a small model: a single attention, with no positions and no layer of units. The weights are calculated with powers of 2. These are the tables of the adjusted copy for three tokens. The query of `where`, which always goes at the end, is (1, 1).

| Token | Key | Value |
|---|---|---|
| `glass` | (1, 0) | (5, 0) |
| `broken` | (0, 1) | (0, 0) |
| `where` | (0, 0) | (0, 5) |

1. **The prediction.** For `glass broken where`, the adjusted copy ends up with these scores, in this order: `green` 3, `caretaker` 1, `blue` 0 and `<end>` −1. Calculate the probabilities. What comes out with the most likely one? And if it draws with 0.80? And if it draws with 0.80 and temperature 2?
2. **The error.** Both copies were measured on three texts. This is the probability they gave to each token that actually followed:

    | Text | What followed | Before | Adjusted |
    |---|---|---|---|
    | 1 | `blue` | 0.25 | 0.90 |
    | 1 | `<end>` | 0.50 | 0.95 |
    | 2 | `caretaker` | 0.30 | 0.08 |
    | 2 | `<end>` | 0.60 | 0.70 |
    | 3 | `green` | 0.40 | 0.50 |
    | 3 | `<end>` | 0.60 | 0.70 |

    The report says: “The adjusted one averages 0.98 bits and the one from before, 1.26. On texts it didn't see, the adjusted one predicts better”. Later it turned out that text 1 was among the examples used for the adjustment. Redo whatever calculation is needed and decide whether the report holds.
3. **The context.** Calculate the attention weights and the sum of the values for `glass broken where` and for `glass where`. Someone says: “`broken` weighs as much as `glass` and, even so, the most likely answer is the same with `broken` as without it”. The scores come from comparing that sum with these rows: `green` (1, 1), `caretaker` (0, 1), `blue` (1, −2) and `<end>` (0, −1). Decide whether they are right.
4. **The cause.** To “broken glass”, the copy used today always answers `green`. That is false: the rules of the building say broken glass is taken to the caretaker. It is known that in the vote on that question `green` got 11 votes and `caretaker`, 4. It is also known that the first training used notices from several years, and that the rule for broken glass changed two years ago. Propose a cause and the data that supports it, another that explains the same thing, and a test that sets them apart. Say what you expect with each one.
5. **The decision and the change.** Both copies answered the same 60 questions, which neither had seen. These are the right answers:

    | Questions about | Number | Before | Adjusted |
    |---|---|---|---|
    | whole things | 40 | 24 | 36 |
    | broken things | 20 | 16 | 8 |

    In the building, 7 out of 10 queries are about broken things. Which copy would you use? Decide with the calculations and say what would make you change your mind. Then predict: in 100 new queries from the building, roughly how many will each copy get right? Write the prediction with your reason before reading “To compare”.

### To compare (B)

**Data on the new queries.** In 100 queries, 68 about broken things and 32 about whole things, the copy from before got 75 right and the adjusted one, 57. Were you right? Explain the difference or the match, and what this data does not show.

- **The prediction.** The powers are 8, 2, 1 and 0.5, which add up to 11.5. The probabilities are 0.696, 0.174, 0.087 and 0.043.
  - With the most likely one `green` comes out. With 0.80, the sum for `green` isn't enough and the one for `caretaker`, 0.870, is: `caretaker` comes out.
  - With temperature 2, the scores are divided by 2: 1.5, 0.5, 0 and −0.5. The powers are 2.828, 1.414, 1 and 0.707, and the probabilities, 0.475, 0.238, 0.168 and 0.119. The running sums are 0.475, 0.713 and 0.881: with 0.80 `blue` comes out. Taking the square root of each probability and dividing again is valid too.
  - **Must be there:** turning the scores into powers before dividing, and the running sums in both draws.
  - **For outstanding:** for example, with temperature 2 the most likely one is still `green`. `caretaker` coming out in a draw doesn't mean that the model used the rules of the building.
- **The error.** Text 1 is no good as an unseen text for the adjusted copy, so it is taken out for both.

    | What followed | Before | Adjusted |
    |---|---|---|
    | `caretaker` | 1.74 | 3.64 |
    | `<end>` | 0.74 | 0.51 |
    | `green` | 1.32 | 1.00 |
    | `<end>` | 0.74 | 0.51 |
    | Average | 4.54 / 4 = 1.14 | 5.66 / 4 = 1.42 |

  - The report doesn't hold. Its two averages are calculated correctly over the six tokens, but on the four that neither saw, the one from before predicts better.
  - **Must be there:** taking text 1 out for both copies, dividing by 4 and comparing the two averages.
  - **For outstanding:** a single token decides, `caretaker`. The adjusted copy gave it 0.08. It did better on the other three, and with two texts you can't say which one predicts better in general.
- **The context.**

    | Text | Comparisons | Weights | Sum of the values |
    |---|---|---|---|
    | `glass broken where` | 1, 1 and 0 | 0.4, 0.4 and 0.2 | (2, 1) |
    | `glass where` | 1 and 0 | 0.667 and 0.333 | (3.333, 1.667) |

  - They are right about both things. `broken` and `glass` weigh 0.4 each. But the value of `broken` is (0, 0): it gets weight and contributes nothing to the sum. The scores are 3, 1, 0 and −1 with `broken`, and 5, 1.667, 0 and −1.667 without it. The order is the same, and in both cases `green` wins.
  - `broken` does change something: it shrinks what the other two contribute, and the probabilities end up more even (`green` goes down from 0.877 to 0.696). But it doesn't push towards `caretaker` more than towards any other.
  - **Must be there:** the tokens that go into each calculation, the weights and the sums for both texts, and that the value of `broken` is zero. Comparing which answer wins with and without `broken` works too.
  - **For outstanding:** for example, what would have to change for `broken` to push towards `caretaker`: its value. With (−10, 0), the sum becomes (−2, 1), `green` ends up at −1 and `caretaker` wins, with 1.
- **The cause.** Two possible ones:
  - **The votes.** The copy from before answered `caretaker`, and adjusting it with the most-voted answers changed that to `green`. The 11 votes against 4 support it.
  - **The first training.** The one from before already answered `green`, because the old notices had the earlier rule.
  - **A test:** ask the copy from before the same question, with the most likely one. With the first cause it answers `caretaker`. With the second, `green`.
  - **Tests that don't separate them:** repeating the question on the adjusted copy gives `green` with both. Voting again is no use either: it says what people like, not where the answer came from.
  - Saying that the value of `broken` is (0, 0), so it doesn't push towards `caretaker`, is valid too. That says how `green` comes out, not where that value came from. For the test, look at whether the copy from before already had it at zero: if not, it points to the votes; if it did, to the first training.
  - Looking for the notices about broken glass in the first text and counting what they said is valid too, if you write what you expect with each cause. And the two can add up: if the one from before already said `green`, the votes weren't needed to explain it.
  - **Must be there:** two causes that lead to `green`, the data that supports yours and a test with a different result written down for each one.
  - **For outstanding:** for example, if the one from before answers `caretaker`, the second cause gets weaker, but it remains to be seen whether the change came from that vote or from another example in the adjustment.
- **The decision and the change.** Over the 60, the adjusted one gets 44 right and the one from before, 40. But the 60 don't look like the actual use: there, broken things are 1 in 3, and in the building, 7 in 10.
  - The one from before gets 60% of the whole things right and 80% of the broken ones. The adjusted one, 90% and 40%. In 100 queries, with 30 whole and 70 broken: the one from before, 18 + 56 = 74; the adjusted one, 27 + 28 = 55. The one from before is the better choice.
  - Using one copy for each kind is valid too, if someone or something can tell them apart. What would change the decision: broken things being less than 3 in 7, about 43%. That is where they tie.
  - **Must be there:** the right answers of each copy by group, the building's mix of queries in the calculation, which data would make you change your mind, and both predictions written before the data.
  - **For outstanding:** the data is from 100 queries and another batch may turn out differently. Nor does it say why the adjusted copy fails with broken things, or that the one from before is good enough: it is still wrong 1 time in 4.

---

## Case B2 · Variant (another day)

A car park sign reads the message from the person on duty and writes `closed` or `open`. The model doesn't use attention. It receives two signals, which are 1 or 0:

- **N** is 1 if the word `not` appears in the message.
- **C** is 1 if the word `closed` appears in the message.

The signals go through two units. Each one gives **how far it went over its threshold**, and 0 if it didn't:

| Unit | Weight of N | Weight of C | Threshold |
|---|---|---|---|
| R | 3 | 5 | 0 |
| S | 3 | 5 | 6 |

The score of `closed` is R − 4 × S. The score of `open` is always 2 and that of `<end>`, always 0. The probabilities are calculated with powers of 2.

1. **The prediction.** For one message, the scores are `closed` 5, `open` 2 and `<end>` 0, in that order. Calculate the probabilities. What comes out with the most likely one? And if it draws with 0.93? And if it draws with 0.93 and temperature 1/2?
2. **The error.** In five messages that weren't used to build it, this is the probability the model gave to what should have been written:

    | Message | Should write | Probability |
    |---|---|---|
    | `closed` | `closed` | 0.865 |
    | `open` | `open` | 0.667 |
    | `not closed` | `open` | 0.667 |
    | `not enough space closed` | `closed` | 0.167 |
    | `closed do not queue` | `closed` | 0.167 |

    The report says: “Choosing the most likely one, it gets 3 out of 5 right, more than half. Even so, it predicts these messages worse than always giving 0.5 to `closed` and 0.5 to `open`”. Calculate the average surprise of both and decide whether it holds.
3. **The context.** Calculate R, S and the score of `closed` for `open`, `closed`, `not open` and `not closed`, and say what the sign writes for each one with the most likely one. Do the same with `not enough space closed`, which means it is closed because there isn't enough space. Someone says: “The model takes into account which word the `not` refers to”. Decide whether that is so.
4. **The cause.** Yesterday someone updated the program. Today, with the message `not closed`, the sign wrote `closed`, choosing the most likely one. That is false: the car park was open. The log keeps only the word that came out. With the signals, the weights and the thresholds in view, propose a cause, another that explains the same thing, and a test that sets them apart. Say what you expect with each one.
5. **The decision and the change.** There are 20 real messages that nobody used to build anything. The plan is to answer them with the model above, with no faults, or with a **simple rule**: if `closed` appears, write `closed`; if not, `open`.

    | Messages | Number | Should write |
    |---|---|---|
    | just `closed` | 6 | `closed` |
    | just `open` | 7 | `open` |
    | `not closed` | 1 | `open` |
    | `not open` | 1 | `closed` |
    | `closed` and a `not` about something else | 5 | `closed` |

    How many does each one get right? Which would you put in? Decide with the calculations and say what would make you change your mind. Then predict: if signal N is changed so that it is 1 only when `not` comes **right before** `closed` or `open`, how many of the 20 does the model get right, and what happens to its average surprise on the five messages in question 2? In the 5 messages in the last row, the `not` never comes right before those words. Write the prediction with your reason before reading “To compare”.

### To compare (B2)

**Data on the new signal.** With signal N changed, the model got all 20 right and its average surprise on the five messages went down to 0.35 bits. Were you right? Explain the difference or the match, and what this data does not show. There is no draw here: if it doesn't match, except for rounding, check your calculation.

- **The prediction.** The powers are 32, 4 and 1, which add up to 37. The probabilities are 0.865, 0.108 and 0.027.
  - With the most likely one `closed` comes out. With 0.93, 0.865 isn't enough and 0.973 is: `open` comes out.
  - With temperature 1/2, the scores are multiplied by 2: 10, 4 and 0. The powers are 1024, 16 and 1, which add up to 1041, and `closed` ends up at 0.984, which is greater than 0.93: `closed` comes out. Squaring each probability and dividing again is valid too.
  - **Must be there:** turning the scores into powers before dividing, and the running sums in both draws.
  - **For outstanding:** for example, the most likely one is the same with both temperatures. Or that 0.865 is about what the model calculates, not about whether the place is closed.
- **The error.** The model's surprises are 0.20, 0.58, 0.58, 2.56 and 2.56. They add up to 6.48 and the average is 1.30 bits. Always giving 0.5 and 0.5 costs 1 bit per message.
  - The report holds: the model gets 3 out of 5 right and, even so, 1.30 is more than 1. On these five messages it predicts worse than half for each.
  - **Must be there:** the five surprises, the average divided by 5 and the comparison with 1 bit.
  - **For outstanding:** the two messages it gets wrong take more than three quarters of the sum: it gave them only 0.167. Counting right answers doesn't show that. Besides, there are only five messages.
- **The context.**

    | Message | N and C | R | S | Score of `closed` | Writes |
    |---|---|---|---|---|---|
    | `open` | 0 and 0 | 0 | 0 | 0 | `open` |
    | `closed` | 0 and 1 | 5 | 0 | 5 | `closed` |
    | `not open` | 1 and 0 | 3 | 0 | 3 | `closed` |
    | `not closed` | 1 and 1 | 8 | 2 | 8 − 8 = 0 | `open` |
    | `not enough space closed` | 1 and 1 | 8 | 2 | 0 | `open` |

  - It isn't so. Only the two signals reach the model. `not enough space closed` and `not closed` reach it as the same thing, 1 and 1. The other words and the order don't go into any calculation.
  - **Must be there:** the five rows with R, S and the score, and that the last two messages give the same signals.
  - **For outstanding:** for example, adding layers or changing the weights doesn't fix it: with the same signals it always gives the same. It needs other information to come in, such as where the `not` is.
- **The cause.** There are at least three:
  - **Signal C doesn't arrive** and is always 0. Then R = 3, S = 0 and the score of `closed` is 3, more than the 2 of `open`.
  - **Unit S got switched off**, for example because its threshold was stored wrong. Then R = 8, S = 0 and the score is 8.
  - **Signal N doesn't arrive.** Then R = 5, S = 0 and the score is 5.
  - **A test** for the first two: send the message `closed`. If C doesn't arrive, the signals are 0 and 0 and it writes `open`. If the one that is off is S, it writes `closed`.
  - **Another**, to separate the third from the other two: send `not open`. If N doesn't arrive it writes `open`; with the other two, `closed`.
  - **Tests that don't separate them:** repeating `not closed` gives `closed` with all three, and `open` gives `open` with all three.
  - Looking at the probability of `closed` for the same message is valid too: 0.615 if C doesn't arrive, 0.865 if N doesn't arrive and 0.981 if S is off. Or reading the stored signals and thresholds directly, if you say what you expect to find with each cause.
  - **Must be there:** two causes that lead to `closed`, with the calculation that shows it, and a test with a different result written down for each one.
  - **For outstanding:** for example, giving the third cause and seeing that a single test doesn't separate all three.
- **The decision and the change.** The model gets 6 + 7 + 1 + 1 + 0 = 15 right. The simple rule, 6 + 7 + 0 + 0 + 5 = 18. With these 20 messages the rule is the better choice.
  - Another decision is valid too if it comes from these calculations. For example, the simple rule with a person who looks at the messages with `not`. What would change it: having more messages like `not closed` or `not open` than ones with a separate `not`.
  - Prediction: all 20. In the 5 in the last row, N becomes 0 and C stays at 1: it writes `closed`. The other 15 don't change. In question 2, the two messages at 0.167 go to 0.865: (0.20 + 0.58 + 0.58 + 0.20 + 0.20) / 5 = 0.35 bits.
  - **Must be there:** the right answers of both by kind of message, a decision that uses them, which data would make you change your mind, and both predictions with their reason, written before the data.
  - **For outstanding:** 20 out of 20 doesn't say that the model is fixed. The change was thought up by looking at those same messages, so it takes others that nobody has seen. `not yet closed` already makes it fail: the `not` isn't right before.
