---
original: 7565c9a120b4
---
# How many pairs are compared

For each token, **attention** works out how much weight to give each of the tokens it can look at. In models that write from left to right, a token is compared with the earlier ones and with itself. The ones that come later are covered up: that is called a causal mask.

With four tokens:

| Token | Compared with | Pairs |
| --- | --- | --- |
| 1st | 1 | 1 |
| 2nd | 1, 2 | 2 |
| 3rd | 1, 2, 3 | 3 |
| 4th | 1, 2, 3, 4 | 4 |
| Total | | **10** |

It is the sum 1 + 2 + ⋯ + n. With n tokens it gives:

```text
pairs = n × (n + 1) / 2
```

With 4: 4 × 5 / 2 = 10.

## What happens when you double

| Tokens | Pairs | Pairs with twice the tokens | Times |
| --- | --- | --- | --- |
| 4 | 10 | 36 | 3.6 |
| 8 | 36 | 136 | 3.78 |
| 1000 | 500,500 | 2,001,000 | 3.998 |

Doubling the text does not double the pairs: it takes them to **almost four times** as many. It never reaches exactly four. With 8 tokens there are the 10 pairs of the first half, the 10 of the second and 4 × 4 = 16 that cross from one to the other: 10 + 10 + 16 = 36.

## How far the calculation goes

- It is the count for **one** attention. A large model does many, in several layers: rounds of calculations, one after another. With the same model, they are all multiplied by the same fixed amount and the number of times does not change.
- It counts pairs, not seconds or money. The model also does other calculations, and there are designs that compare fewer pairs.
- It counts the pairs the mask leaves. A program may calculate the whole table, n × n, and then cover the rest. In that case, twice the tokens gives exactly four times as many calculations.
- It depends on the tokens **that are sent**. A large window with a short request gives few pairs.

> **Source:** that attention compares each pair and that the mask covers what comes later is explained in our own words from Jurafsky and Martin, [Speech and Language Processing, chapter 7, section 7.3](https://web.stanford.edu/~jurafsky/slp3/7.pdf). Link only. The tables are our own.
