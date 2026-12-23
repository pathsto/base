---
original: 7fe9c2cad0bc
---
# Joining conditions and negating them

Fictional case. A rehearsal room is lent to anyone who is a member **and** has paid the monthly fee. In the program, `member` and `paid` are two names that refer to `True` or `False`.

- `member and paid` gives `True` only if both are true.
- `member or paid` gives `True` if at least one is true. Both is fine too.
- `not member` gives the opposite value.

When there are no parentheses, Python groups the comparisons first, then `not`, then `and` and finally `or`. That is why `not member and paid` is read as `(not member) and paid` and negates only `member`. If in doubt, use parentheses.

## When is it not lent?

Many people answer: “when they are not a member and have not paid”. With two conditions there are four cases. We put them all in a **truth table**: one row per case and one column per condition.

| `member` | `paid` | `not (member and paid)` | `not member or not paid` | `not member and not paid` |
| --- | --- | --- | --- | --- |
| `True` | `True` | `False` | `False` | `False` |
| `True` | `False` | `True` | `True` | `False` |
| `False` | `True` | `True` | `True` | `False` |
| `False` | `False` | `True` | `True` | `True` |

The third column is the correct negation: it flips the result of `member and paid`. The room is not lent in three cases. The last column, which is what many people answer, finds only one.

The fourth matches the third in all four rows. It is one of the two **De Morgan’s laws**:

- `not (a and b)` gives the same as `not a or not b`.
- `not (a or b)` gives the same as `not a and not b`.

When you negate, each part is flipped and, besides, `and` becomes `or`, or `or` becomes `and`. This program shows the first row: `False False False`. Changing lines 1 and 2 brings out the other three.

```python
member = True
paid = True
print(not (member and paid), not member or not paid, not member and not paid)
```

With two conditions, the four rows are all the cases there are. That is why testing is enough here. Tables are built step by step in Logic class 1, with T and F instead of `True` and `False`.

## Negating a comparison

The opposite of “more than 300” is not “less than 300”. It is “300 or less”. The boundary changes sides.

- `not (x > 300)` is `x <= 300`, and `not (x < 300)` is `x >= 300`.
- `not (x == 300)` is `x != 300`.

## Each side, complete

In everyday language we say “the month is 1 or 2”. But `month == 1 or 2` does not say that. On the left of the `or` is `month == 1`. On the right is the 2, on its own. Where a condition goes, Python takes 0 as false and any other number as true. So the right side always counts as true and the condition holds with any month. If you show it with `print` and the month is not 1, `2` comes out and not `True`: it counts as true, but it is still a 2. In the versions we tested no warning appears. The correct way is to repeat the comparison: `month == 1 or month == 2`.

## Decide before testing

Fictional case. The window of a greenhouse stays closed from 18 to 25 degrees, both included. In any other case it opens. Write the condition to **open** it, without using `not`. Note what it gives with 17, 18, 25 and 26. Keep it for the check.

## To take with you

- A condition is a proposition: it gives `True` or `False` with the values of that moment.
- The boundary decides between `>` and `>=`. Look for it in the request and test that exact value.
- With `if` and `elif` the first one that holds wins. With two `if`s, both are looked at.
- Negating “a and b” gives “not a, or not b”. The four-row table checks it.

The Python rules are explained in our own words from [Expressions, sections 6.11 and 6.17](https://docs.python.org/3.14/reference/expressions.html#boolean-operations), by the Python Software Foundation. Link only. The laws are adapted from Wikipedia contributors, [Leyes de De Morgan](https://es.wikipedia.org/w/index.php?title=Leyes_de_De_Morgan&oldid=171562783), in Spanish, and [De Morgan's laws](https://en.wikipedia.org/w/index.php?title=De_Morgan%27s_laws&oldid=1389812199). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, writing with Python operators, our own table, program and examples.
