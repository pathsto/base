---
original: f59df65a8afe
---
# What each calculation gives

Fictional cases. The surprises come from the table. The program outputs come from running them with Python 3.14.3; with 3.9.6 the same came out. If your last decimal differs by 1 or 2, that is fine.

## 1. Cutting 1 in half

1. 0, 1, 3 and 5 bits.
2. Between which whole numbers, and the table:

| Probability | Is between | Surprise between | Table |
| --- | --- | --- | --- |
| 0.6 | 1 and 1/2 | 0 and 1 | 0.74 |
| 0.3 | 1/2 and 1/4 | 1 and 2 | 1.74 |
| 3/8 = 0.375 → 0.38 | 1/2 and 1/4 | 1 and 2 | 1.40 |
| 0.07 | 1/8 and 1/16 | 3 and 4 | 3.84 |

3. **No.** It gives 1.40, less than 1.5. With more decimals it is 1.42. Surprise counts halvings, and halfway between two probabilities is not half a halving.
4. 0.14 gives 2.84 and 0.07 gives 3.84: **1 bit more**, because it is half. For 0.0035: 0.0035 → 0.007 → 0.014. The table gives 6.16 for 0.014. With two doublings, 6.16 + 2 = **8.16**.
5. About **0.10**. In the table, 0.10 gives 3.32. Between 3 and 4 bits, it had to be between 1/8 and 1/16.

It does not show: anything about a model. So far it is only the calculation.

## 2. Two models, the same sentences

**The cat eats fish `<end>`:**

| What followed | A: probability | A: surprise | B: probability | B: surprise |
| --- | --- | --- | --- | --- |
| cat | 4/10 = 0.40 | 1.32 | 16/20 = 0.80 | 0.32 |
| eats | 2/4 = 1/2 | 1 | 12/16 = 0.75 | 0.42 |
| fish | 2/6 = 0.33 | 1.60 | 1/16 | 4 |
| `<end>` | 1 | 0 | 1 | 0 |
| **Sum** | | **3.92** | | **4.74** |
| **Average** | | **0.98** | | **1.19** |

1. In A, two out of four: “eats”, which ties, and `<end>`. In B, three out of four. Counting hits, B would win.
2. By average surprise, **A** wins.
3. A: 0.40 × 0.5 × 0.333 × 1 = 0.067. B: 0.80 × 0.75 × 0.0625 × 1 = 0.0375. A gave the whole sentence more probability. It agrees with the average.
4. A possible explanation: “B gave more than A to the first two tokens, but it gave ‘fish’ 1/16. Those 4 bits weigh more than what it had gained before. Counting hits does not tell missing by a little from missing by a lot”.

**The cat eats bread `<end>`:** only one token changes. In A, “bread” has 4/6 = 0.67: 0.58 bits. In B, 15/16 = 0.94: 0.09.

5. A: 1.32 + 1 + 0.58 + 0 = 2.90, average **0.73**. B: 0.32 + 0.42 + 0.09 + 0 = 0.83, average **0.21**. B wins.
6. Over the **eight** tokens. A: 3.92 + 2.90 = 6.82, average **0.85**. B: 4.74 + 0.83 = 5.57, average **0.70**. I would choose **B** for the two sentences together. The difference is 0.16 before rounding the averages: it is enough to decide with the table.

With the first sentence alone, A was chosen. That is four tokens: one odd token is enough to turn the result around.

It does not show: which one is better with other sentences, or whether these two were in the texts each model counted.

## 3. The one that hardly read

**With the counts just as they are:**

| What followed | Short | Surprise | Long | Surprise |
| --- | --- | --- | --- | --- |
| cat | 1/2 | 1 | 5/10 = 1/2 | 1 |
| sleeps | **0** | none | 2/5 = 0.40 | 1.32 |
| `<end>` | 1 | 0 | 4/7 = 0.57 | 0.81 |
| dog | 1/2 | 1 | 5/10 = 1/2 | 1 |
| eats | **0** | none | 3/5 = 0.60 | 0.74 |
| fish | 1 | 0 | 4/7 = 0.57 | 0.81 |
| `<end>` | 1 | 0 | 3/4 = 0.75 | 0.42 |

1. The short one has two tokens with probability 0: “sleeps” after “cat” and “eats” after “dog”. The long one, none.
2. Their calculation: the short one, 2 bits in **5** tokens, **0.40**. The long one, 6.10 in **7**, **0.87**. It rewards the one that declared impossible what then happened: those two tokens vanish from the calculation.
3. The row for “cat” in the short one, with the total at 1 + 8 = 9:

| the | cat | dog | eats | sleeps | and | fish | `<end>` | Sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1/9 | 1/9 | 1/9 | 2/9 | 1/9 | 1/9 | 1/9 | 1/9 | 9/9 = 1 |

4. **Adding 1 in both:**

| What followed | Short | Surprise | Long | Surprise |
| --- | --- | --- | --- | --- |
| cat | 2/10 = 0.20 | 2.32 | 6/18 = 0.33 | 1.60 |
| sleeps | 1/9 = 0.11 | 3.18 | 3/13 = 0.23 | 2.12 |
| `<end>` | 2/9 = 0.22 | 2.18 | 5/15 = 0.33 | 1.60 |
| dog | 2/10 = 0.20 | 2.32 | 6/18 = 0.33 | 1.60 |
| eats | 1/9 = 0.11 | 3.18 | 4/13 = 0.31 | 1.69 |
| fish | 2/9 = 0.22 | 2.18 | 5/15 = 0.33 | 1.60 |
| `<end>` | 2/9 = 0.22 | 2.18 | 4/12 = 0.33 | 1.60 |
| **Sum** | | **17.54** | | **11.81** |
| **Average** | | **2.51** | | **1.69** |

5. I would choose the **long** one. Sharing equally among 8 always gives 3 bits. Both are below it, and the short one not by much. The order is the opposite of the report’s.

Both averages went up. That was to be expected: what is given to the pairs never seen comes from the known ones. The long one pays too, although it had no 0.

6. Before, none: the row has a total of 0 and you cannot divide by 0. After, **1/8** each. That is what suits a model that counted nothing there.

It does not show: that 1 is the best amount to add, or that the long one wins with any text. That is seven tokens.

## 4. Let a program count it (optional)

1. The gaps, in order:

```python
    return (times + extra) / (total + extra * len(TOKENS))
```
```python
                total_bits = total_bits + s
                measured = measured + 1
```
```python
            current = token
```

Writing `8` instead of `len(TOKENS)` is also fine. The last gap makes this round’s token the previous one in the next round.

2 and 3. This comes out:

```text
surprises: 1.0 3.0 1.58 None
without adding: None 0.87
adding 1: 2.5 1.67
```

- The table gives 1.60 for 1/3 because it rounds to 0.33. With all the decimals it is 1.58. That is why the program gives 2.50 and 1.67, and by hand 2.51 and 1.69 came out.
- `None` tells you that there is no average: there is a token with probability 0. It is not a 0.

4. `1.0` comes out with `"cat"` and `1.0` with `"and"`. If it did not give 1, the total in the division would not be counting the 8 tokens.
5. `0.4 0.87` comes out: the numbers from the report in part 3.
6. `0.0 3.03` comes out. With the version that skips, the stubborn one has a **perfect** average: out of the seven tokens it measured one, `<end>` after “sleeps”, and it was certain of it. With all seven it gives 3.03, worse than sharing equally. I believe the second one.

With `extra` at 0, if the test had something after “and”, the short model would stop with `ZeroDivisionError: division by zero`.

It does not show: that the program works with words that are not on the list. A word that is not in `short` stops the program with a `KeyError` when it is its turn to be `current`.

## 5. The report that arrived

**I would reject it.** The averages are calculated correctly, there are no zeros and both models added 1. The fault is somewhere else: X was measured on **4** tokens and Y on **5**. X is missing `<end>`, exactly the token where it did worst.

| What followed | X | Y |
| --- | --- | --- |
| I | 1 | 2 |
| take | 2 | 2 |
| bread | 1 | 2 |
| home | 2 | 2 |
| `<end>` | 5 | 1 |
| **Sum** | **11** | **9** |
| **Average over 5 tokens** | **2.2** | **1.8** |

A possible verdict:

> I do not approve the recommendation of X. Its 1.5 comes from four tokens and Y’s 1.8, from five. The request includes telling where the message ends, so `<end>` is measured in both. With all five tokens, X averages 2.2 and Y, 1.8: on this message Y predicted better. It is a single message; before choosing I would ask for the measurement to be repeated with more.

Approving on the condition of measuring the five tokens in both is also fine: that calculation can already be done with the table, and it turns the result around.

If the request were only to complete words, `<end>` could be taken out, but from **both**: X would have 1.5 and Y, 8/4 = 2. What is never valid is taking it out of one.

The table does not let you claim which one predicts better on other messages, or whether what they complete is true or useful.

The texts, the tables and the programs are our own.
