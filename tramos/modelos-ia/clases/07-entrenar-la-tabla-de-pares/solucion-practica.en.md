---
original: 76501773bb68
---
# What each row learned

The outputs are from Python 3.14.3. With 3.13.12, 3.12.8, 3.11.11 and 3.9.6 the result was the same, except for the seconds. A difference of 1 in the last decimal is fine.

## 1. Scores by hand

| Row | Powers | Total | bread | milk | tea |
| --- | --- | --- | --- | --- | --- |
| A | 8, 2, 1 | 11 | 0.727 | 0.182 | 0.091 |
| B | 1, 0.5, 0.25 | 1.75 | 0.571 | 0.286 | 0.143 |
| C | 2.828, 1.414, 1 | 5.242 | 0.540 | 0.270 | 0.191 |

- In row C, with 1.414 rounded you may get 0.539.
- In row A, bread is **four** times as likely as milk: 8 against 2. There are two points of difference, and each point doubles.
- 7, 6, 5 gives the same as B. It is row B with 7 more points in each place.
- To get the probabilities of A with three negatives, subtract the same from all three. For example, −1, −3 and −4. Any negative row with those differences works.

It does not show: that a row of scores is right. Only that it was turned into probabilities correctly.

## 2. Temperature, in two ways

| Temperature | Divided scores | Powers | bread | milk | tea |
| --- | --- | --- | --- | --- | --- |
| 1 | 2, 1, 1 | 4, 2, 2 | 0.500 | 0.250 | 0.250 |
| 1/2 | 4, 2, 2 | 16, 4, 4 | 0.667 | 0.167 | 0.167 |
| 2 | 1, 0.5, 0.5 | 2, 1.414, 1.414 | 0.414 | 0.293 | 0.293 |

**Through the proportions, with 1/2:** the squares are 0.25, 0.0625 and 0.0625, and they add up to 0.375. Dividing gives 0.667, 0.167 and 0.167.

**Through the proportions, with 2:** the roots are 0.707, 0.5 and 0.5, and they add up to 1.707. Dividing gives 0.414, 0.293 and 0.293.

```python
def with_temperature(row, temperature):
    new = {}
    for token in row:
        new[token] = row[token] / temperature
    return new
row = {"bread": 2, "milk": 1, "tea": 1}
print(probabilities(with_temperature(row, 0.5)))
print(row)
```

The last line shows the original row unchanged. If your function writes into `row[token]`, it changes the stored model, and the next temperature is applied on top of the previous one.

**With temperature 100** you get 0.335, 0.333 and 0.333. The scores end up almost equal, and the row almost even. The order stays.

It does not show: that the two ways always match. That comes from the reason in the second reading, not from these cases.

## 3. Nudges by hand

**First pass**

| Tried | As it is | One point more | One point less | Kept |
| --- | --- | --- | --- | --- |
| `bread`, with 0 and 0 | 1.000 | 0.835 | 1.335 | `bread` at 1 |
| `tea`, with 1 and 0 | 0.835 | 1.000 | 0.822 | `tea` at −1 |

For example, with `bread` at 1: (0.585 + 0.585 + 0.585 + 1.585) / 4 = 0.835.

**Second pass**

| Tried | As it is | One point more | One point less | Kept |
| --- | --- | --- | --- | --- |
| `bread`, with 1 and −1 | 0.822 | 0.920 | 0.835 | `bread` at 1 |
| `tea`, with 1 and −1 | 0.822 | 0.835 | 0.920 | `tea` at −1 |

Nothing moves: it is finished. The probabilities are 4/5 and 1/5, against 3/4 and 1/4 counted.

**Why it did not get there.** With a step of 1, the difference between the scores can only be a whole number. With 1 it gives 2/3 and with 2 it gives 4/5. For 3/4, `bread` has to be three times as likely as `tea`, and that calls for a difference **between 1 and 2**: with 1 it is twice and with 2, four times. A smaller step is needed. More passes change nothing, because no score moves any more.

It does not show: that two passes are enough for any row.

## 4. The whole table

**The counted table**

| Token | Counts | Proportions |
| --- | --- | --- |
| `the` | cat 3, moon 2 | 0.600 and 0.400 |
| `cat` | watches 1, sleeps 1, `<end>` 1 | 0.333 each |
| `watches` | the 2 | 1 |
| `moon` | and 1, watches 1 | 0.500 each |
| `and` | the 2 | 1 |
| `sleeps` | and 1 | 1 |
| `<end>` | none | it has none |

**The three parts:** `2 ** row[token]`, `original - step` and `original`.

```text
Before: 2.807
Seconds: 0.19
After: 0.774
the {'the': 0.0, 'cat': 0.602, 'watches': 0.0, 'moon': 0.397, 'and': 0.0, 'sleeps': 0.0, '<end>': 0.0}
cat {'the': 0.0, 'cat': 0.0, 'watches': 0.333, 'moon': 0.0, 'and': 0.0, 'sleeps': 0.333, '<end>': 0.333}
watches {'the': 1.0, 'cat': 0.0, 'watches': 0.0, 'moon': 0.0, 'and': 0.0, 'sleeps': 0.0, '<end>': 0.0}
moon {'the': 0.0, 'cat': 0.0, 'watches': 0.5, 'moon': 0.0, 'and': 0.5, 'sleeps': 0.0, '<end>': 0.0}
and {'the': 1.0, 'cat': 0.0, 'watches': 0.0, 'moon': 0.0, 'and': 0.0, 'sleeps': 0.0, '<end>': 0.0}
sleeps {'the': 0.0, 'cat': 0.0, 'watches': 0.0, 'moon': 0.0, 'and': 1.0, 'sleeps': 0.0, '<end>': 0.0}
<end> {'the': 0.143, 'cat': 0.143, 'watches': 0.143, 'moon': 0.143, 'and': 0.143, 'sleeps': 0.143, '<end>': 0.143}
```

The seconds depend on your machine.

1. **The row that does not move** is `<end>`: no pair starts there. It shows 1/7 for each token, because its seven scores are still 0. The counted table does not have that row.
2. **The row `the`** ends at 0.602 and 0.397, against 0.600 and 0.400. The largest difference is 0.003. It does not get there exactly because, with a step of 0.1, the difference between the two scores is 0.6, and a slightly smaller one would be needed. The surprise the counted table gives on this text is also 0.774, to three decimals.
3. **`watches` after `the`** gives `3.9405221422046266e-05`, that is, 0.000039. With 200 passes it goes down to `3.848923752395208e-08`. In the counted table it is 0 from the start. The `0.0` in the output is rounding. The last digits may vary.
4. **With `start = 5`** the printed probabilities are the same. The scores are not: `cat` goes from 3.9 to 8.9, `moon` from 3.3 to 8.3 and the never-seen ones from −10.0 to −5.0. That is 5 more points across the whole row. Someone comparing scores will believe they are two different models.
5. **It is not the same reason.**
   - With 10 passes, `cat` ends at 0.308 and `After` is 1.634. It needs more training: with more passes it improves.
   - With step 0.5, `cat` ends at 0.586. With 200 passes it is still at 0.586. The step is too large: the difference between scores stops at 0.5, and both 0 and 1 give more surprise.
   - With step 0.5, `After` gives 0.774, the same as with 0.1. To three decimals, that average does not show the difference. You have to look at the rows.
   - If you printed the scores with step 0.5, the never-seen ones end near −46 and not at −50. In the exact calculation they would keep going down. On the machine, the improvement becomes so small that Python can no longer tell it apart. The probability is still greater than 0.

It does not show: that the table works for another text. Everything was measured on the same text it was trained on.

## 5. Three models in a folder

| File | bread | milk | tea |
| --- | --- | --- | --- |
| one | 0.666 | 0.333 | 0.001 |
| two | 0.666 | 0.333 | 0.001 |
| three | 0.575 | 0.407 | 0.018 |

**The reason given for the first claim does not hold.** File two is file one with 3 points less in each place, and in this row they give the same shares. Lower scores do not show that it learned less. Whether it learned less in other rows cannot be known from this one alone.

**The second is not proved.** The scores in file three are those in file one divided by 2: that is what you get if someone saves file one with temperature 2. That does not show it was done that way. It may also have come from another text or another training run. The row alone does not let you tell them apart.

**What you can sign:** “In this row, one and two give the same probabilities. Three gives others, which match those of file one at temperature 2. We do not know how it was made”.

**What to ask for:** the other rows, to see whether they are also half, and the record of each file, with its text, step, passes, start and temperature. If the relation fails in another row, the temperature explanation falls.

It is also fine not to delete anything until you have the other rows. It is not fine to choose by the size of the scores.

The texts, the program and the cases are our own.
