---
original: ee040bb424d6
---
# What is stored and what is calculated

I would correct **B, C, F and H**. The outputs are from Python 3.14.3.

**A is correct.** They are three tables of 2 × 2. The 6 zeros are stored and can be adjusted like any other number.

**B is false.** The result is the same, but not for that reason. In the first sentence, `red` gets 0.444 and `blue`, 0.111. **Smallest test:** read the third row of the table. I would sign: “Without position, each word takes its weight and its value wherever it goes, and the sum does not depend on the order”.

**C is false.** The 3 weights are calculated for each text and are not stored. **Smallest test:** compare the weights in the first two rows of the table. Only the text changed, and the weights changed. I would sign: “The model has 59 parameters”. The count is 12 + 8 + 12 + 9 + 18: vectors, positions, the three attention tables, units and output.

**D is correct.** A shorter text uses fewer rows of the table of positions, but the rows are still there. C and D talk about the same thing: only D separates the model from the text.

**E is correct.** In place 1, `red` comes in as (1, −1) and its key is (−1, 1). In place 2 it comes in as (1, 1) and its key is (1, 1). The stored row is (1, 0) in both cases.

**F is false.** Not all the tables double. **Smallest test:** count the three attention tables, which go from 12 to 3 × 4 × 4 = 48.

| Table | With 2 | With 4 |
| --- | --- | --- |
| Vectors | 12 | 24 |
| Positions | 8 | 16 |
| Query, key and value | 12 | 48 |
| Units | 3 × 2 + 3 = 9 | 3 × 4 + 3 = 15 |
| Output | 18 | 18 |
| **Total** | **59** | **121** |

The total ends up close to double by chance: some tables grow more and others less. I would sign: “The total goes to 121”.

**G is correct.** One new row in each of those two tables: 2 numbers and 3 numbers.

**H is false.** The first part can be seen in the table. The second does not happen, because now the last token is `red` and it makes another query: (0, 1). That query multiplies by 0 the number of the key where the place came in. **Smallest test:** run the two sentences.

```text
blue color red | with position: True
  weights [0.143, 0.286, 0.571] sum [2.286, 0.0] units [2.286, 0, 0]
    red 0.376
    blue 0.077
    green 0.376
    gray 0.077
    color 0.016
    <end> 0.077
color blue red | with position: True
  weights [0.286, 0.143, 0.571] sum [2.286, 0.0] units [2.286, 0, 0]
    red 0.376
    blue 0.077
    green 0.376
    gray 0.077
    color 0.016
    <end> 0.077
```

The weights go with each word and the probabilities are equal. I would sign: “With position, order can change the result. It depends on the query of the last token”.

**I is correct.** The value of `red` is (3, 0) and that of `blue`, (−3, 0), in any place. What changed are the weights: 3 × 0.25 − 3 × 0.25 = 0 and 3 × 0.64 − 3 × 0.04 = 1.8.

## What to look at

B gets the result right and the cause wrong. C mixes what is stored with what is calculated. F uses a rule for tables that grow on one side only. H goes from one case to another without looking at what changed.

The model and the notes are our own.
