---
original: 989a57c04191
---
# Dividing and checking the sum

The third new thing is division. In Python it is written with a slash. The result is always a decimal number, even when the division comes out even:

```python
print(3 / 4)
print(3 / 3)
print(2 / 3)
print(round(2 / 3, 2))
```

`0.75`, `1.0`, `0.6666666666666666` and `0.67` come out. `round(number, 2)` returns the number rounded to two decimals. Use it only for showing.

## Turning a row into proportions

```python
def total_of(row):
    total = 0
    for following in row:
        total = total + row[following]
    return total

def proportions(row):
    total = total_of(row)
    result = {}
    for following in row:
        result[following] = row[following] / total
    return result

print(proportions({"rains": 3, "blows": 1}))
print(proportions({}))
```

`{'rains': 0.75, 'blows': 0.25}` and `{}` come out. The function builds a new dictionary, so the counts stay as they were.

## A division that cannot be done

With the empty row, `total` is 0 and there was no error. Why? The `for` did not go round even once, and the division was never done. If it is done, the program stops:

```python
print(0 / 0)
```

```text
ZeroDivisionError: division by zero
```

Python does not make up a number for “0 out of 0”, and it is better that way. If you cover it with a 0, the row without counts seems to say “nothing ever follows here”. What has to be said is “there is no data here”.

These are three different situations:

| What is asked for | Calculation | What can be said |
| --- | --- | --- |
| A pair that did not appear, in a row with 4 counts | 0 out of 4 | The proportion is 0 in this text |
| A pair in a row without counts | 0 out of 0 | There is no proportion |
| Something after a word that is not in the text | there is no row | There is no proportion, and not even a row |

## Checking that it adds up to 1

Add up in Python a row with 6 counts split into 1, 4 and 1:

```python
share_sum = 0
for times in [1, 4, 1]:
    share_sum = share_sum + times / 6
print(share_sum)
print(share_sum == 1)
```

```text
0.9999999999999999
False
```

The row is counted correctly: 1/6 + 4/6 + 1/6 = 6/6. But the computer stores each number with a limited number of digits, and 1/6 does not fit exactly. Each division can end up shifted by a very small amount, and when you add, sometimes it shows.

That is why, with decimals, you do not ask whether they are equal. You ask whether they are **close enough**. That allowed distance is called the **tolerance**:

```python
print(0.999999 < share_sum and share_sum < 1.000001)
```

`True` comes out. The tolerance of one millionth was not chosen for convenience. It is much larger than the shift in a sum like this one. And it is smaller than what would be missing if a count were skipped when dividing and the total stayed the same: in a row of 6, one sixth. It is enough as long as no row reaches a million counts.

If the count was lost earlier, when counting, the total goes down too and the sum is still 1: this check does not see it.

## What that sum shows

If a row with counts does not add up to 1, not even with the tolerance, something went wrong when dividing. If it does add up to 1, it passed that check and nothing more.

- Sharing out equally, 1/2 and 1/2 in a row with 3 and 1, also adds up to 1, and it is wrong.
- A program that stores the pairs wrongly and divides correctly will also give rows that add up to 1.

That is why you have to compare a row with one counted and divided by hand.

## To take with you

- The proportion of a pair is its number of times divided by the total **of its row**. Used for what has not been seen yet, it is a probability.
- `<end>` stores where the text stops. Its row has no counts, and “0 out of 0” is not 0.
- With decimals you compare with a tolerance, not with `==`.
- A row that does not add up to 1 warns you that something went wrong when dividing. A row that does add up to 1 does not prove that the division or the counts are right: for that you compare a row made by hand.

> **Sources.** The Python rules are explained in our own words from [The Python Tutorial, section 3.1.1](https://docs.python.org/3.14/tutorial/introduction.html#numbers) and [chapter 15](https://docs.python.org/3.14/tutorial/floatingpoint.html), by the Python Software Foundation. Link only. The programs, the table and the examples are our own.
