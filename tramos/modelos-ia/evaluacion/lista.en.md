---
original: eea800633c3d
---

# Checklist for How AI models work

It is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.en.md), a practice with a new case or the [examiner](examinador.en.md), an optional practice oral with your own assistant that does not decide whether you passed:

- **On your own:** from what you wrote.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or calculation of yours that proves it**. A box without a sentence or a calculation does not count. Things said in general, without using the case, do not count either.
3. If your answer is different from the one in “To compare”, look in yours for what **Must be there** says, in other words or by another route. It is valid if it comes from the data in the case. A different cause or a different test is just as valid if it meets the boxes in criterion 4.
4. After ticking, compare with your confidence: where did you think you knew more than you showed?

Nothing is added for style, length or number of calculations. A small rounding difference does not take a box away. A calculation set up wrongly does, even if the result is similar.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well. In criteria 1 to 4 it has to come from you, without being asked; in criterion 5 the case asks for it and your answer counts. If any “Achieved” box is missing, it is **not yet**.

**All five criteria are essential.** For the stage to count as passed for you, all five must be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true-or-false exam, is in the [assessment rule](README.en.md). There is no mark and no average: a criterion at “not yet” is not made up for by another at “outstanding”.

<!-- con-niveles
**If you are doing only the essential classes, use case A and its variant, A2.** B and B2 also ask for classes for going deeper: they are for the full version. If something is left at “not yet”, don't go on to B: review, and ask your assistant for a new case and its variant on classes 5, 14 and 15, with the same five criteria. Or wait a few weeks and solve A and A2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.
-->

**The project is separate.** You validate it yourself with [this prompt or its short checklist](validar-proyecto.en.md), and you decide. The challenges are for practice: they don't hold back this rule.

## 1. Predict the next token · essential

Achieved:

- [ ] I showed the calculation that goes from the row, or from the scores, to the probabilities, dividing by the total. <!-- c01 -->
- [ ] I said what comes out with the most-likely rule and which number decides it. <!-- c02 -->
- [ ] I said what comes out in the draw, with the running sums and the first one that is greater than the number. <!-- c03 -->

Outstanding:

- [ ] Without being asked, I said what that probability does not guarantee, or which change would not move the answer and why. <!-- c04 -->

## 2. Measure the error on what it didn't see · essential

Achieved:

- [ ] I used the probability of each token that actually followed, with the same rule for all of them and without skipping any that had to be measured. <!-- c05 -->
- [ ] I looked up the surprise of each one and divided the sum by the number of tokens measured. <!-- c06 -->
- [ ] I compared the average with a baseline or with another model on the same tokens, and said which one predicts better. <!-- c07 -->

Outstanding:

- [ ] Without being asked, I said which token decides the result, or what that measurement is not enough to show. <!-- c08 -->

## 3. Follow what gets in from the context and what the model does with it · essential

Achieved:

- [ ] I said which parts of the text get into the model's calculation and which don't, if any are left out. <!-- c09 -->
- [ ] I did the calculation in the case (tokens, rows, weights or units) step by step. <!-- c10 -->
- [ ] I decided whether the claim holds or not, with a number of mine or with the rule of the model that shows it. <!-- c11 -->

Outstanding:

- [ ] Without being asked, I said what would have to change in the model, the window or the text for the result to be different. <!-- c12 -->

## 4. Propose a cause and a test that sets it apart · essential

Achieved:

- [ ] I proposed a cause that leads to the output that was seen and named the data in the case that supports it. <!-- c13 -->
- [ ] I proposed another cause that leads to the same output. <!-- c14 -->
- [ ] I described a test and wrote which result I expect with each cause. The two results are different. <!-- c15 -->

Outstanding:

- [ ] Without being asked, I gave a third cause, a test that seems useful and doesn't separate them, or what is still unproven even if I get the result I expect. <!-- c16 -->

## 5. Decide with the measurement and predict a change · essential

Achieved:

- [ ] I decided with the calculations in the case and said which data would make me change my mind. <!-- c17 -->
- [ ] I wrote the prediction for the change, with my reason, **before** seeing the new data. <!-- c18 -->
- [ ] With the data, I said whether I was right and explained the difference or the match. <!-- c19 -->

Outstanding:

- [ ] I said what the data does not show. <!-- c20 -->

## What to review if a criterion is “not yet”

| Criterion | Classes in the stage |
|---|---|
| 1. Predict the next token | 5 · Measuring how wrong it is; 14 · From completing to answering. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 1 · Guessing what comes next; 2 · From text to tokens; 3 · Counting to predict; 4 · Choosing the next token; and, if you got stuck going from scores to probabilities, 7 · Training the table of pairs |
| 2. Measure the error | 5 · Measuring how wrong it is. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 6 · Adjusting a number using the error; 7 · Training the table of pairs; 8 · Memorizing is not learning |
| 3. What gets in from the context | 14 · From completing to answering, especially if you went wrong on which text gets in; 15 · Why it makes things up. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 13 · The context window and its cost, if you went wrong on which text gets in; 10 · Attention: what to look at in the context and 12 · The whole model and its parameters, if you went wrong on the weights or the sum of the values; 11 · Layers: combining signals, if you went wrong on the units; 9 · Words as vectors, which is asked only in the exam |
| 4. Cause and test | 14 · From completing to answering; 15 · Why it makes things up. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 13 · The context window and its cost |
| 5. Decision and prediction | 5 · Measuring how wrong it is; 15 · Why it makes things up. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 16 · Measuring a model |

<!-- con-niveles To go deeper: class--><!-- sin-niveles -->Class<!-- /sin-niveles --> 17 · Integrative review mixes all five: use it to practise again before another case.

## Where it comes from

- Criteria 1, 2 and 4 come from the assessment without help in [the stage plan](../tramo.json): predict the next token with a new table, calculate the error on an unseen case, and propose a cause and the test that would set it apart from another. Criterion 5 comes from the same assessment (predict the effect of a change and check it) and from the objective of measuring how wrong a model is before trusting it. Criterion 3 comes from the contents: vectors, attention, layers and context window.
- The three levels and the rule of grading only what was demonstrated are those of the challenge rubrics ([the Paths To challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing answers a risk: a checklist of your own without evidence can give false confidence. It is the rule of the validation kit in that same guide, section 10.
- Saying what was missing and what to review is a design decision. Hattie and Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487), show that the effect of feedback depends on its type and on how it is given.
