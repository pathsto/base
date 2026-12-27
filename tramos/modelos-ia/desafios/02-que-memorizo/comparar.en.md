---
original: 2395fb175aa9
---

It has the solution, in the order of the parts. If you use an assistant, it also helps you review what it answers.

With the surprise table you may get a difference of up to 0.08. That is just as valid.

## 1. The number that is trained

| p | Training (7 and 1) | Unseen (3 and 2) |
| --- | --- | --- |
| 0.5 | 1.00 | 1.00 |
| 0.6 | 0.81 | **0.97** |
| 0.7 | 0.67 | 1.00 |
| 0.8 | 0.57 | 1.12 |
| 0.9 | **0.55** | 1.42 |

- **One whole calculation.** With p = 0.6: on the training data, (7 × 0.74 + 1 × 1.32) ÷ 8 = 0.81. On the unseen data, (3 × 0.74 + 2 × 1.32) ÷ 5 = 0.97.
- **The first move** also compares with 0.4, which gives 1.25 on the training data. That is why it goes up.
- **It stops at 0.9**, after four moves. The neighbor above is 1 and is not tried. The one below gives more.
- **From the second move on**, the one from 0.6 to 0.7, the unseen data gets worse, even though the training data keeps improving.
- **With new tables, 0.6.** It is the place with the lowest surprise on the unseen data. That is only 5 tables, and they were used to choose: to report how wrong the model is, you need to measure on others.

**Objective 1 is “achieved”** if the places, both columns, where it stops and from which move on the unseen data gets worse all match, and you chose 0.6 because of the unseen column.

## 2. The two models

**The notes.** `bar orders soup` and `hall orders rice` were already in the training data: they are taken out. Three are left: `hall repeats rice`, `patio orders stew` and `bar repeats soup`.

**The amounts.** The vocabulary has 10 tokens: eight words, `<end>` and `<unknown>`. On the unseen notes there are 3 × 4 = 12 predictions and 1 is `<unknown>`, because of `stew`.

**The rows of model one**

| Context | Next ones | Total |
| --- | --- | --- |
| `<end>` | `patio` 5, `bar` 4, `hall` 2 | 11 |
| `bar` | `orders` 4 | 4 |
| `patio` | `orders` 4, `repeats` 1 | 5 |
| `hall` | `orders` 2 | 2 |
| `orders` | `soup` 4, `flan` 4, `rice` 2 | 10 |
| `repeats` | `flan` 1 | 1 |
| `soup` | `<end>` 4 | 4 |
| `flan` | `<end>` 5 | 5 |
| `rice` | `<end>` 2 | 2 |

In model two, `bar orders` has only `soup` 4; `patio orders`, only `flan` 4; `hall orders`, only `rice` 2; `patio repeats`, only `flan` 1. The first two predictions of each note are the same in both models.

**Each unseen note**

| Note | Model | Probabilities | Surprises | Average |
| --- | --- | --- | --- | --- |
| `hall repeats rice` | one | 2.1/12 · 0.1/3 · 0.1/2 · 2.1/3 | 2.51 · 4.91 · 4.32 · 0.51 | 3.06 |
| | two | 2.1/12 · 0.1/3 · 0.1/1 · 0.1/1 | 2.51 · 4.91 · 3.32 · 3.32 | 3.52 |
| `bar repeats soup` | one | 4.1/12 · 0.1/5 · 0.1/2 · 4.1/5 | 1.55 · 5.64 · 4.32 · 0.29 | 2.95 |
| | two | 4.1/12 · 0.1/5 · 0.1/1 · 0.1/1 | 1.55 · 5.64 · 3.32 · 3.32 | 3.46 |
| `patio orders stew` | one | 5.1/12 · 4.1/6 · 0.1/11 · 0.1/1 | 1.23 · 0.55 · 6.78 · 3.32 | 2.97 |
| | two | 5.1/12 · 4.1/6 · 0.1/5 · 0.1/1 | 1.23 · 0.55 · 5.64 · 3.32 | 2.69 |

**The four averages**

| Model | Training | Unseen |
| --- | --- | --- |
| one | 1.01 | 3.00 |
| two | 0.74 | 3.22 |

- **With new orders, one:** it has a lower surprise on the unseen notes. **Two memorized more:** it goes down on the training data and up on the unseen notes.
- **With the five notes** you got 2.27 and 2.26. The two copies hid the difference.
- **If you skipped the unknown one** you got 2.65 and 3.00. That is 11 predictions: one of the hard ones is missing.
- **A limit.** These are three notes. Two did better on `patio orders stew`, and with another three the result may change.

If the training part is hard by hand, these are the averages of each note: `bar orders soup` 0.89 and 0.60; `patio orders flan` 0.86 and 0.59; `hall orders rice` 1.48 and 1.01; `patio repeats flan` 1.19 and 1.35. Multiply them by 4, 4, 2 and 1, add them up and divide by 11.

**Objective 2 is “achieved”** if the notes and the reason for taking out the other two, the amounts, the four averages and the note you showed all match, and your conclusion uses both columns.

## 3. The trick order

Of all the three-word notes that can be made with the vocabulary, six meet the conditions:

| Note | One | Two | Difference |
| --- | --- | --- | --- |
| `bar orders flan` | 0.87 | 1.94 | 1.07 |
| `patio orders soup` | 0.87 | 1.93 | 1.06 |
| `hall orders flan` | 1.17 | 2.06 | 0.88 |
| `hall orders soup` | 1.18 | 2.06 | 0.87 |
| `patio orders rice` | 1.17 | 1.99 | 0.81 |
| `bar orders rice` | 1.18 | 2.00 | 0.81 |

If yours is not there, some condition is not met. To see which, add `print(measure(["your note here"], 1, True))` to the program in the instructions, and the same with 2.

**The ones that do not work.** `bar repeats flan` differs by 0.77, but model one already finds it strange: 2.07. It does not show memory, it shows that `repeats` hardly ever came after `bar`.

**An explanation that is enough,** for `bar orders flan`: “They differ above all in `flan`. One looks at `orders`, which has `flan` 4 out of 10: it gives it 4.1/11 and the surprise is 1.42. Two looks at `bar orders`, which only has `soup` 4: it gives it 0.1/5 and the surprise is 5.64. One learned what gets ordered in the restaurant. Two stored what the bar ordered, and any other dish seems almost impossible to it.”

They also differ in the `<end>` at the end, but only slightly, 0.23 and 0.29, because `orders flan` did appear, with `<end>` 4. The same happens with `hall orders flan`.

**Objective 3 is “achieved”** if your note meets both conditions and your explanation names, for the prediction where they differ most, the two contexts with their counts. “Two memorized more” is not enough.

## 4. What to do next

- **All the objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and do it again another day, without looking.
- **If you use an assistant and it tells you something else,** find the same fact here and do that calculation again. If you get the same as here, the assistant was wrong.

> **Source:** the cases, the tables and the calculations are our own.
