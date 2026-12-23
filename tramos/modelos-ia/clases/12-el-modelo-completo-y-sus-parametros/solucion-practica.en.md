---
original: c62c7e91a0ea
---
# One token, forty parameters

The outputs are from Python 3.14.3. With 3.13.12, 3.12.8, 3.11.11 and 3.9.6 the result was the same. A difference of 1 in the last decimal is fine.

## 1. The other way round, with position

| Place | Token | Sum | Key | Value | Comparison | Power | Weight |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `bread` | (−1, −1) | (−1, −1) | (−3, 0) | 1 | 2 | 2/3 |
| 2 | `tea` | (2, 1) | (1, 2) | (6, 0) | −1 | 0.5 | 1/6 |
| 3 | `first` | (0, 1) | (1, 0) | (0, 0) | −1 | 0.5 | 1/6 |

The query of `first` is (−1, 0), the same as in the reading. The weights stay attached to the **place**, not to the word: 2/3 is for whoever comes first.

- Attention: 2/3 × (−3) + 1/6 × 6 + 0 = −1. With the vector of `first`, you get (−1, 1).
- Unit A: −1 + 2 − 1.5 = −0.5, so it gives 0. Unit B: 1 + 2 − 1 = 2.
- Scores: `tea` 0, `bread` 2, `first` −2 and `<end>` 0. Powers: 1, 4, 0.25 and 1. Total: 6.25.
- Probabilities: `tea` 0.160, **`bread` 0.640**, `first` 0.040 and `<end>` 0.160.

It does not show: that the model gets other sentences right. This is only one.

## 2. Without position

The vectors come in alone: `tea` (2, 0), `bread` (−1, 0) and `first` (0, 1).

| Token | Key | Value | Comparison | Power | Weight |
| --- | --- | --- | --- | --- | --- |
| `tea` | (0, 2) | (6, 0) | 0 | 1 | 0.4 |
| `bread` | (0, −1) | (−3, 0) | 0 | 1 | 0.4 |
| `first` | (1, 0) | (0, 0) | −1 | 0.5 | 0.2 |

The table works for both sentences. Each token takes the same key, the same value and the same weight wherever it goes, and a sum does not change if the order changes. **That is where you can see they will end the same**, before getting to the units.

- Attention: 0.4 × 6 + 0.4 × (−3) = 1.2. You get (1.2, 1).
- Unit A: 1.2 + 2 − 1.5 = 1.7. Unit B: −1.2 + 2 − 1 = −0.2, so it gives 0.
- Powers: 3.249, 1, 0.308 and 1. Total: 5.557.
- Probabilities: `tea` 0.585, `bread` 0.180, `first` 0.055 and `<end>` 0.180.

**There is no tie between `tea` and `bread`.** That the two sentences give the same does not mean the two items end up equal. `tea` wins because its vector has a 2 and that of `bread`, a −1.

`bread tea first` gets the wrong answer: `bread` came first and `tea` wins. With other numbers it could be the other one. Without position, this model cannot get both right.

It does not show: that this happens with any table. That comes from the reason, that the sum does not depend on the order, and it holds for a model with a single block.

## 3. With the program

**Where each calculation is:** the weights, in comment 2; the vector of `first`, in 3, where `total_sum` starts with `last`; the unit set to 0, in 4.

**The three parts:** `positions[place][1]`, `query` and `value`.

```text
tea bread first | with position: True
  weights [0.667, 0.167, 0.167] sum [3.5, 1.0] units [4.0, 0]
    tea 0.886
    bread 0.055
    first 0.003
    <end> 0.055
bread tea first | with position: True
  weights [0.667, 0.167, 0.167] sum [-1.0, 1.0] units [0, 2.0]
    tea 0.16
    bread 0.64
    first 0.04
    <end> 0.16
tea bread first | with position: False
  weights [0.4, 0.4, 0.2] sum [1.2, 1.0] units [1.7, 0]
    tea 0.585
    bread 0.18
    first 0.055
    <end> 0.18
bread tea first | with position: False
  weights [0.4, 0.4, 0.2] sum [1.2, 1.0] units [1.7, 0]
    tea 0.585
    bread 0.18
    first 0.055
    <end> 0.18
```

In the two runs without position, all the numbers shown are equal. If you print more decimals and the last one differs, it is because of the order in which the machine adds rounded numbers.

**The other two sentences** also give the same as each other, and that is with the position in place:

```text
tea first bread | with position: True
  weights [0.077, 0.308, 0.615] sum [-2.385, 0.0] units [0, 1.385]
    tea 0.2
    bread 0.523
    first 0.077
    <end> 0.2
first tea bread | with position: True
  weights [0.308, 0.077, 0.615] sum [-2.385, 0.0] units [0, 1.385]
    tea 0.2
    bread 0.523
    first 0.077
    <end> 0.2
```

`bread` comes in as (−1, 0), and its query is −1 × (0, 1) + 0 × (−1, 0) = (0, −1). It multiplies by 0 the first number of each key, which is where the place ended up. It only looks at the second, which depends on the word. The weights go with the word, and order does not count again.

The position gives the model a piece of data. Whether it uses it depends on the tables, and I built these so that `first` would use it.

It does not show: that a real model treats those words this way.

## 4. Table by table

| Table | Calculation | Parameters |
| --- | --- | --- |
| Vectors | 4 × 2 | 8 |
| Positions | 3 × 2 | 6 |
| Query | 2 × 2 | 4 |
| Key | 2 × 2 | 4 |
| Value | 2 × 2 | 4 |
| Units | 2 × 2 weights + 2 thresholds | 6 |
| Output | 4 × 2 | 8 |
| **Total** | | **40** |

```text
vectors 8
positions 6
query 4
key 4
value 4
units 4
thresholds 2
output 8
total 40
```

The row `<end>` is counted: it is 2 stored numbers that can be adjusted, even if these sentences do not use them. The same goes for the zeros.

| Table | With 8 numbers | With 16 numbers | Multiplied by |
| --- | --- | --- | --- |
| Vectors | 1000 × 8 = 8000 | 16,000 | 2 |
| Positions | 50 × 8 = 400 | 800 | 2 |
| Query, key and value | 3 × 8 × 8 = 192 | 768 | 4 |
| Units | 16 × 8 + 16 = 144 | 272 | a bit less than 2 |
| Output | 1000 × 16 = 16,000 | 16,000 | 1 |
| **Total** | **24,736** | **33,840** | about 1.37 |

Query, key and value grow in rows and in columns. The 16 thresholds do not change. The output table depends on the vocabulary and on the units, not on the length of the vector. Here the total does not get to double because that table is the largest. With other sizes it can be different.

It does not show: that the larger model predicts better. Counting says how much is stored, not how often it is right.

## 5. Nudging a vector

```text
bread 0 0.175 0.644 average 0.409
bread 0.1 0.169 0.728 average 0.449
bread -0.1 0.181 0.568 average 0.375
<end> 0.1 0.175 0.644 average 0.409
<end> -0.1 0.175 0.644 average 0.409
```

You keep **−0.1**: the average goes down from 0.409 to 0.375. It does not improve both. The surprise of `bread` goes down from 0.644 to 0.568 and that of `tea` goes up from 0.175 to 0.181. The average decides.

With `<end>` nothing moves, because it does not appear as an input in either example. That vector is not trained with them.

It does not show: that the model is better for texts that are not in the examples.

## 6. A change that passes the tests

**I would not sign it.** With −3, the largest weight is still that of the first place. What changes is the sign: where there was `tea`, the model says “the opposite of `tea`”. Since there are only two items, it looks as if it answered the last one.

**The test that shows it** repeats the item: in `tea tea first`, the last one is `tea`. With the 3 changed to −3, `bread` wins with 0.969, and `bread` is not even in the sentence. `bread bread first` also works: there `tea` wins with 0.790.

**A change of one number that does work:** the −1 in the second row of the query, to 1. The query of `first` becomes (1, 0) and the weights, 0.111, 0.444 and 0.444: the second place weighs more than the first.

| Sentence | With value −3 | With query 1 |
| --- | --- | --- |
| `tea bread first` | `bread` 0.917 | `bread` 0.578 |
| `bread tea first` | `tea` 0.546 | `tea` 0.769 |
| `tea tea first` | `bread` 0.969, wrong | `tea` 0.873 |
| `bread bread first` | `tea` 0.790, wrong | `bread` 0.746 |

Others are fine: changing the 1 in the second row of the key to −1, or the −1 of place 1 to 3. They give these same results. Any other is fine if it passes all four sentences.

**What is left unchecked** is what it does with texts of another length or where `first` is not at the end. Also that nobody else uses the model to ask for the first one.

The texts, the program, the numbers of the model and the cases are our own.
