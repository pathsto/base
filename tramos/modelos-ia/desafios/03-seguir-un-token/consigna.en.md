---
original: 615f523393c8
---

You follow a token by hand through a toy model: which text reaches it, what it looks at and what it answers. Then you change one word so that the weights move but the answer does not, and another so that the answer moves.

<!-- con-niveles
**The whole challenge uses classes to go deeper:** 10, 12 and 13. If you did only the essential classes, leave it until you do those.
-->

- **Allowed help: documentation.** Classes 1 to 13 and a calculator are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. You do not need to program, install anything or have an account.
- **At your own pace.** You can stop between one step and the next, and there is no limit on attempts.

## The case

Fictional case, with numbers chosen by hand. In a greenhouse, a person keeps sending messages about what they see. At the end the program adds the word `now`, and the model answers `water` or `cover` the plants. Each word is a token.

Three messages came in today, in this order: `hail frost`, `wind` and `dry hail`.

**The window.** It has 7 tokens and 3 are reserved for the answer. The program builds the request with all the messages, from oldest to newest, and `now` at the end. If it does not fit, it takes out **whole messages** starting with the oldest. It never takes out `now`. The places are numbered **after** trimming.

**The model.** It has the shape of the one in class 12, with other numbers. Only the last token, `now`, is followed. It looks at all the ones that got in and at itself.

| Token | Vector |
| --- | --- |
| `dry` | (−2, 0) |
| `frost` | (2, 0) |
| `hail` | (1, 0) |
| `wind` | (0, 0) |
| `now` | (0, 1) |

| Place | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Position | (0, 2) | (0, 2) | (0, −1) | (0, 0) |

The model has more places. Only the ones you need are shown here.

| | Query | Key | Value |
| --- | --- | --- | --- |
| Row 1 | (0, 1) | (1, 0) | (2, 0) |
| Row 2 | (1, 0) | (1, 0) | (0, 0) |

| Unit | Weights | Threshold |
| --- | --- | --- |
| A | 1 and 1 | 2 |
| B | −1 and 2 | 1 |

| Answer | Row (A, B) |
| --- | --- |
| `cover` | (1, 0) |
| `water` | (0, 1) |
| `<end>` | (0, 0) |

**The path**, the same as in class 12:

1. Each token has the position of its place added to it.
2. With each table you get the key and the value of every token, and the query of `now`. The first number of the token multiplies row 1; the second, row 2; then the two rows are added.
3. The query is compared with each key, the results are turned into powers of 2 and shared out as weights.
4. The values are averaged with those weights and the entry of `now` is added (its vector plus its position).
5. Each unit gives how far it went past its threshold, and 0 if it did not get past it.
6. Each answer has a score. Powers of 2 give the probabilities, and the highest one is chosen.

## What you have to do

1. **What gets in.** Write the tokens the model receives, with their place, what was left out and the calculation that decides it. Say how many pairs attention compares with that text, if each token looks at the earlier ones and at itself, and how many it would compare if everything had got in.
2. **The answer.** Do the whole path, with all the numbers in between, up to the three probabilities.
3. **Two changes.** Start from the text that got in and change **a single word** each time, for another from the table that is not `now`. `now` stays at the end.
   - **Change X:** the weights change and the answer stays the same.
   - **Change Y:** the answer becomes another one.

   For each one, write the path with the new numbers.
4. **The explanation.** Somebody looks at the weights in step 2 and says: “The answer comes from the word that weighs the most.” Say whether that is so in this case, with the numbers of your path: how much each word weighs and how much it contributes.

## What you hand in

A single text with four parts, one per step. Round to 3 decimals only at the end of each calculation. A difference of 1 in the last one is fine. Any calculator with the `xʸ` key can raise 2 to a number with decimals. If you do not have one, leave the power written down: 2 to the power of 1 is 2 and to the power of 2 is 4, so that is enough to know which one is highest.

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the path, the result of **all** the possible changes and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** If the text that gets in is not the right one, everything after it changes: fix it before going on to the next one.
3. **Find the detail of your work that shows each objective** and check it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one detail of each. You decide.

At the end of the page there are three optional questions. Read them once you have finished: they mention results of the challenge. The first one uses cosine, from class 9.

**To check a detail:**

- **The weights:** add them up. They have to give 1, allowing for rounding.
- **Any step:** redo it with the tables on this page. Start with the comparisons: if they are wrong, so is everything after them.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste your four parts in a single message. If you wrote on paper, type them out.
- **For each objective it answers** “achieved” or “not yet”, with a specific detail of your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it ran something it did not run, or call something achieved when it is not. Do not believe it without looking:

- Ask it for the in-between number it relies on. Do that when it says “achieved” too.
- Check what it says with the list above. If it does not match, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know where to cut.** Compare with the window minus the reserve, and take out the whole message. Go back to [reading 2 of class 13](../../clases/13-ventana-de-contexto/lectura-2.en.md).
- **You do not know how to pass a token through a table.** Go back to [reading 1 of class 12](../../clases/12-el-modelo-completo-y-sus-parametros/lectura-1.en.md) and first redo the calculation for `tea`.
- **A unit comes out negative.** Then it gives 0. Go back to [reading 2 of class 12](../../clases/12-el-modelo-completo-y-sus-parametros/lectura-2.en.md).
- **You cannot find a change.** Look at the sign of the first number of the sum for each answer and at which words push it each way. Go back to [reading 3 of class 10](../../clases/10-atencion-que-mirar-del-contexto/lectura-3.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the case, the model and the questions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
