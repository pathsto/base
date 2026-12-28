---
original: 32b7c0eedfba
---
# What changed on each line

Fictional cases. The outputs and messages come from running each program with Python 3.14.3. With 3.11.11, 3.12.8 and 3.13.12 the same came out. With an older version the wording of the errors may change.

## 1. Predict and run

| Line | `sheets` | `used` | `left` | Out |
| --- | --- | --- | --- | --- |
| 1 | 120 | — | — | |
| 2 | 120 | 35 | — | |
| 3 | 120 | 35 | 85 | |
| 4 | 120 | 35 | 85 | `Left 85` |
| 5 | 120 | 85 | 85 | |
| 6 | 120 | 85 | 85 | `Left 85` |
| 7 | 120 | 85 | 35 | |
| 8 | 120 | 85 | 35 | `Left 35` |

On rows 5 and 6, `used` and `left` are both worth 85. It is a coincidence: 35 + 50 and 120 − 35. Python Tutor may draw both arrows to the same 85: Python can reuse a number it already has. That does not tie the names together. On line 7 only `left` moves.

**What they believed:** that changing `used` also changes `left`. Line 3 has already been carried out. To see 85, 35 and 35, line 7 has to go before 6. Saying that 6 goes after 7 is the same program. Taking line 4 below 7 also works: the first output is then the one from line 6.

**Without quotes,** Python looks for a name `Left`, with a capital letter, which does not exist. It stops on line 4 and nothing gets to come out:

```text
NameError: name 'Left' is not defined. Did you mean: 'left'?
```

It does not show: that the program works with other amounts. With 100 sheets used on line 2, for example, the last output would be `Left -30`.

## 2. Investigate what changes

| After line | `start` refers to | `end` refers to |
| --- | --- | --- |
| 1 | an 8 | — |
| 2 | that 8 | that same 8 |
| 3 | a 12 | the 8 from before |
| 4 | that 12 | a 20 |
| 5 | the string `"closed"` | that 20 |

`closed 20` comes out.

**How many 8s:** in Python, one, with two arrows. In the machine there would be two, one in each mailbox.

**With lines 2 and 3 swapped** `closed 24` comes out. `start` is already worth 12 when `end` takes it, and 12 + 12 is 24.

**For `end` to finish at 30** it takes a 13. If line 1 gives *n*, `start` becomes *n* + 4 and `end` finishes at *n* + *n* + 4. With 30, twice *n* is 26.

**With `start = "8"`** it stops on line 3, the first one that mixes that string with a number. Nothing comes out:

```text
TypeError: can only concatenate str (not "int") to str
```

Line 2 is carried out without problems: a name can refer to a string.

**The corrected sentence:** “Line 5 moves only `start`. `end` refers to the 20 that line 4 worked out, and nobody did that calculation again.”

It does not show: that two names always refer to the same object when they are worth the same. Here `end = start` guarantees it, not the fact that both are worth 8.

## 3. Mixed lines

**Set A.** It allows a single order:

```python
text = input("Minutes: ")
minutes = int(text)
minutes = minutes + 10
seconds = minutes * 60
print(seconds)
```

| Line | `text` | `minutes` | `seconds` | In or out |
| --- | --- | --- | --- | --- |
| 1 | `"5"` | — | — | `5` comes in |
| 2 | `"5"` | 5 | — | |
| 3 | `"5"` | 15 | — | |
| 4 | `"5"` | 15 | 900 | |
| 5 | `"5"` | 15 | 900 | `900` comes out |

`minutes = text + 10` is left over. In place of the one with `int`, it stops with `TypeError: can only concatenate str (not "int") to str`, because `text` is a string.

It is the only one that shows `900`. If line 4 goes before 3, the program runs without errors and `300` comes out: it multiplies before adding the waiting time. The same happens if `minutes = minutes + 10` is left at the very end. Any other order uses a name that does not exist yet and stops. The fact that an order runs does not mean that it does what was asked.

**Set B.** It allows two:

```python
price = 200
quantity = 3
total = price * quantity
price = 250
print("Before", total, "now", price * quantity)
```

| Line | `price` | `quantity` | `total` | Out |
| --- | --- | --- | --- | --- |
| 1 | 200 | — | — | |
| 2 | 200 | 3 | — | |
| 3 | 200 | 3 | 600 | |
| 4 | 250 | 3 | 600 | |
| 5 | 250 | 3 | 600 | `Before 600 now 750` |

The other one starts with `quantity = 3` and goes on with `price = 200`. Neither of those two uses what the other leaves. `total` needs both, and it has to be worked out before `price` becomes 250.

It does not show: that set A does its job with any input. With `5 min` it stops with a `ValueError`.

## 4. Draw, modify and create

**Draw it and shrink it.**

| Tables | 1 | 2 | 3 | 4 | 25 |
| --- | --- | --- | --- | --- | --- |
| People | 4 | 6 | 8 | 10 | 52 |

**The drawing that contradicts it** is the one with 3 tables: 8 people fit, not 9. So does the one with 1: 4 fit, not 3. With 2 tables it matches by chance.

**The rule:** 2 people per table, plus 2. Each table has one seat on each long side of the row, and the two ends add one each. Multiplying 4 by 25 gives 100 and counts sides where the tables touch.

```python
tables = int(input("Tables: "))
people = tables * 2 + 2
print("People:", people)
```

With 3 it shows `People: 8` and with 25, `People: 52`. With 0 it shows `People: 2`, and that is wrong: with no tables there are no ends. The rule holds from 1 table.

It does not prove: what happens if the tables are put together in another way, for example in two rows.

| Line | `price` | `people` | `total` | `discount` | In or out |
| --- | --- | --- | --- | --- | --- |
| 1 | 1200 | — | — | — | |
| 2 | 1200 | 3 | — | — | `3` comes in |
| 3 | 1200 | 3 | 3600 | — | |
| 4 | 1200 | 3 | 3600 | 500 | |
| 5 | 1200 | 3 | 3100 | 500 | |
| 6 | 1200 | 3 | 3100 | 500 | `To pay: 3100` comes out |

**The modification:** line 4 becomes `discount = 300 * people`. With 3, `To pay: 2700` comes out and with 1, `To pay: 900`. Changing only line 5 to `total = total - 300 * people` also works, although `discount` is left unused.

**With 0 people** the original shows `To pay: -500` and the new version, `To pay: 0`. The problem is the first one: it would owe money to someone who bought nothing. A single test with 3 does not show it.

**The total before:** `print("Without discount:", total)` can go between 3 and 4, or between 4 and 5. Before 3, `total` does not exist. After 5, `total` is already a different one. Working it out again is also valid: `total + discount` after 5, or `price * people` anywhere after 2.

**One possible variant:**

```python
total = 0
points = int(input("Round 1: "))
total = total + points
print("Total:", total)
points = int(input("Round 2: "))
total = total + points
print("Total:", total)
```

| Line | `total` | `points` | In or out | With letters: `total` | With letters: `points` |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | — | | 0 | — |
| 2 | 0 | 12 | `12` comes in | 0 | *a* |
| 3 | 12 | 12 | | *a* | *a* |
| 4 | 12 | 12 | `Total: 12` comes out | *a* | *a* |
| 5 | 12 | 7 | `7` comes in | *a* | *b* |
| 6 | 19 | 7 | | *a* + *b* | *b* |
| 7 | 19 | 7 | `Total: 19` comes out | *a* + *b* | *b* |

With 0 and 5, `Total: 0` and `Total: 5` come out. Starting without the 0 and writing `total = points` after the first input is also valid. Adding the second round without having kept the first one is not: when `points` becomes 7, there is no way to get the 12 back.

After line 3, `total` and `points` are both worth 12 and the two arrows may reach the same object. Line 5 moves only `points`.

The table with letters guarantees it for any pair of whole numbers written with digits. The three tests alone do not.

It does not show: what to do if someone types something else. `twelve` stops the program with a `ValueError`.

## 5. The takings

I would not sign the report as it is. With 10 sold and 2 returned:

| Line | `tickets` | `price` | `revenue` | `returned` | In or out |
| --- | --- | --- | --- | --- | --- |
| 1 | 10 | — | — | — | `10` comes in |
| 2 | 10 | 800 | — | — | |
| 3 | 10 | 800 | 8000 | — | |
| 4 | 10 | 800 | 8000 | 2 | `2` comes in |
| 5 | 8 | 800 | 8000 | 2 | |
| 6 | 8 | 800 | 8000 | 2 | `Tickets: 8` comes out |
| 7 | 8 | 800 | 8000 | 2 | `Revenue: 8000` comes out |

8 tickets were left, which are 6400. Line 3 did the calculation with the 10 of that moment and is not done again when `tickets` changes. The conversions with `int` are fine: the problem is the order.

**What the tests had in common:** zero returns. With 0, line 5 leaves `tickets` as it was and the fault does not show.

Any of these three can be signed, or another one that says the same:

- “Rejected. With 10 and 2 it shows 8000 and 6400 were left.”
- “Authorized only for shows with tickets at 800 and no returns.”
- “Authorized once line 3 goes after 5 and it is tested again with returns, and only with tickets at 800.” With that change, 10 and 2 give `Tickets: 8` and `Revenue: 6400`. Subtracting `returned * price` also works. The program that was handed in is still not authorized.

The price is fixed on line 2. Objecting to “any show” for that reason is also valid, but that objection alone does not find the fault with returns.

Approving it because the number of tickets comes out right does not hold: the request has two parts. Neither does rejecting it because of the conversions.

It does not show: what happens if there are more returned than sold. The program does not check it and would show a negative number.

The programs, tables and verdicts are our own.
