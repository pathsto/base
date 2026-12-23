---
original: d63a26639bda
---
# Temperature divides the scores

**Temperature** is a number that makes the draw of the next token more even or more concentrated. In class 4 it is applied to the proportions: with temperature 1/2, you square each one; with temperature 2, you take its square root. Then you divide again so that they add up to 1.

With scores, one calculation is enough: **divide each score by the temperature** before calculating the powers.

## With temperature 1/2, worked out

The row is the one from before: scores 0, 1 and 2, with probabilities 1/7, 2/7 and 4/7.

**Through the scores.** Dividing by 1/2 is multiplying by 2. You get 0, 2 and 4. The powers are 1, 4 and 16, and the total is 21.

**Through the proportions.** The squares of 1/7, 2/7 and 4/7 are 1/49, 4/49 and 16/49. They add up to 21/49. Dividing gives 1/21, 4/21 and 16/21.

| Option | With temperature 1 | With temperature 1/2 |
| --- | --- | --- |
| bread | 0.143 | 1/21 = 0.048 |
| milk | 0.286 | 4/21 = 0.190 |
| tea | 0.571 | 16/21 = 0.762 |

Both ways give the same, and it is no accident. Raising 2 to twice a score is multiplying the power by itself: `2 ** 4` is `2 ** 2` times `2 ** 2`. In other words, it is its square. With temperature 2 it goes the other way: raising 2 to half a score gives the square root of its power.

The proportions are those powers divided by 7. When you square them, the 7 becomes 49 in all three. Since it is the same number for the whole row, it goes away when you divide again. The same happens with any other temperature: dividing the scores by it is equivalent to raising the proportions to 1 divided by the temperature.

## With temperature 2: complete it

Copy this onto your sheet and complete it. Use `2 ** 0.5` = 1.414.

- Scores 0, 1 and 2 divided by 2 become ____, ____ and ____.
- The powers are ____, ____ and ____, and the total is ____.
- The probabilities are ____, ____ and ____.
- Compared with temperature 1, the row became more ____, because the differences between scores ____.

Keep your answers for the check.

## What changes and what does not

- **How far apart the options are changes.** A temperature greater than 1 shrinks the differences between scores, and the row becomes more even. One between 0 and 1 widens them, and the row becomes more concentrated.
- **The order does not change.** The option with the highest score is still the most likely.
- **It is not the same as adding.** Adding 3 to the whole row leaves the differences as they were. Dividing by 3 shrinks to a third all those that are not 0.
- **Temperature 0 does not work.** You cannot divide by 0. “Always choose the most likely” is a different rule, not a division.

Temperature does not change the stored scores either. It is applied when choosing, and the model is still the same.

> **Source:** dividing the scores by the temperature and its effect adapt [Dive into Deep Learning, §3.1.3.2](https://d2l.ai/chapter_linear-classification/softmax-regression.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, base 2, comparison with squares and roots, and our own examples.
