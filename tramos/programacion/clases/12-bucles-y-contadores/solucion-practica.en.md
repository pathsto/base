---
original: 7a9df6808736
---
# What each round counted

Fictional cases. The outputs and the messages come from running each program with Python 3.14.3. With 3.11.11, 3.12.8 and 3.13.12 the same came out.

## 1. Predict and run

| Round | `amount` | `days` | `books` |
| --- | --- | --- | --- |
| before the loop | — | 0 | 0 |
| 1 | 4 | 1 | 4 |
| 2 | 0 | 2 | 4 |
| 3 | 7 | 3 | 11 |
| 4 | 2 | 4 | 13 |
| 5 | 0 | 5 | 13 |

`Days: 5` and `Books: 13` come out. `days` is the counter: it adds 1 per round. `books` gathers the total number of books.

**With line 3 inside,** `Days: 5` and `Books: 0` come out. In each round `books` goes back to 0 and then adds that day’s amount. At the end the last one is left, which was 0. `days` does not change, because it still starts outside.

**A list that hides the fault:** any with the first four days at 0, such as `[0, 0, 0, 0, 6]`. There the sum and the last number are the same.

**With lines 7 and 8 in the body** ten lines come out, two per round. The last two are `Days: 5` and `Books: 13`, the correct ones. Looking only at the end does not show the problem. If you add spaces only to line 8, it does not run: `IndentationError: unexpected indent`.

**With the empty list,** the original shows `Days: 0` and `Books: 0`. With line 3 inside, `Days: 0` comes out and then the program stops with a `NameError`, because `books` does not exist. The body was never carried out, so nobody created it.

It does not show: that the data were written down correctly. A day entered twice is counted twice.

## 2. Investigate why it works

| Already visited | Left | `tall` |
| --- | --- | --- |
| none | 4 | 0 |
| 12 | 3 | 0 |
| 12, 25 | 2 | 1 |
| 12, 25, 20 | 1 | 2 |
| 12, 25, 20, 9 | 0 | 2 |

`Tall: 2` comes out. The 20 counts, because the request is “20 or more”.

**The invariant:** “`tall` is the number of plants of 20 centimeters or more among those already visited”. At the start none has been visited and there are 0. In each round 1 is added only if the new one reaches 20, so the sentence holds again. On leaving, the visited ones are all of them.

**Sentence 1** fails in the second row: one round was done and `tall` is 0. It is not an invariant.

**Sentence 2** holds in all the rows, so it is an invariant. But it is not enough. On leaving it says that `tall` does not go above 4, and a program that always shows 0 would also meet that. A sentence being true in each round does not guarantee that it is useful.

**What decreases:** the plants left. No line of the body makes them go down. The `for` does it, by taking the next one in each round.

**The tank:**

| Round | `liters` from 6 | `liters` from 5 |
| --- | --- | --- |
| before the loop | 6 | 5 |
| 1 | 4 | 3 |
| 2 | 2 | 1 |
| 3 | 0, it leaves | −1 |
| 4 | | −3 |

With 6 it ends and `Empty` comes out. With 5 it goes from 1 to −1 without being worth 0. From there it moves away and does not end.

Going down is not enough: there has to be a floor where the loop stops. `liters != 0` stops at a single number, and going down by 2 can skip it.

**It ends** with 0 and with the positive even numbers: 0, 2, 4, 6… With 0 it does no rounds. With odd numbers and with negative ones it does not end.

**The corrected condition:** `while liters > 0:`. With 5 it does three rounds, finishes with `liters` at −1 and `Empty` comes out. It ends with any whole number, although it still does not prevent taking out more liters than there are. Any other one that asks for `liters` to be greater than a fixed number, such as `liters >= 1`, also works.

It does not show: that the program represents a tank well. Ending and doing what was asked are two different things.

## 3. Mixed lines

**Set A.** One of the orders:

```python
sales = [300, 1500, 1000, 40]
large = 0
total = 0
for amount in sales:
    total = total + 1
    if amount >= 1000:
        large = large + 1
print("Large:", large, "of", total)
```

| Round | `amount` | `total` | `large` |
| --- | --- | --- | --- |
| before the loop | — | 0 | 0 |
| 1 | 300 | 1 | 0 |
| 2 | 1500 | 2 | 1 |
| 3 | 1000 | 3 | 2 |
| 4 | 40 | 4 | 2 |

`    large = 0`, the one with spaces, is left over. If you use it as the first line of the body, `Large: 0 of 4` comes out: the last sale does not reach 1000 and erases what came before.

**There are 12 orders.** The three strips that go before the `for` can be placed in 6 ways, because none uses what the others leave. And `    total = total + 1` can go before the `if` or after `        large = large + 1`: that is 2 more ways. 6 × 2 = 12. It cannot go between the `if` and its line: the `if` would be left without a body.

**Set B:**

```python
orders = ["tea", "coffee", "tea"]
count = {}
for order in orders:
    if order in count:
        count[order] = count[order] + 1
    else:
        count[order] = 1
print(count)
```

| Round | `order` | Is it there? | `count` |
| --- | --- | --- | --- |
| before the loop | — | | `{}` |
| 1 | `"tea"` | no | `{'tea': 1}` |
| 2 | `"coffee"` | no | `{'tea': 1, 'coffee': 1}` |
| 3 | `"tea"` | yes | `{'tea': 2, 'coffee': 1}` |

**With the two strips swapped** it stops in the first round with `KeyError: 'tea'`. The key is not there, so it goes to the `else`, and there it tries to add 1 to something that does not exist.

**It allows 2 orders:** the first two strips can be swapped. The others have only one place.

It does not show: that `Tea` and `tea` are counted together. They are two different strings and would be two keys.

## 4. Modify and make

**First change:**

```python
votes = ["square", "river", "square", "museum", "square"]
total = 0
for vote in votes:
    if vote == "square":
        total = total + 1
print("Votes:", total)
```

`Votes: 3` comes out. If nobody votes for the square, `Votes: 0` comes out. It is worth changing the text of the `print` too: now they are not all the votes.

**Second change:**

```python
votes = ["square", "river", "square", "museum", "square"]
count = {}
for vote in votes:
    if vote in count:
        count[vote] = count[vote] + 1
    else:
        count[vote] = 1
print(count)
```

| Round | `vote` | Is it there? | `count` |
| --- | --- | --- | --- |
| before the loop | — | | `{}` |
| 1 | `"square"` | no | `{'square': 1}` |
| 2 | `"river"` | no | `{'square': 1, 'river': 1}` |
| 3 | `"square"` | yes | `{'square': 2, 'river': 1}` |
| 4 | `"museum"` | no | `{'square': 2, 'river': 1, 'museum': 1}` |
| 5 | `"square"` | yes | `{'square': 3, 'river': 1, 'museum': 1}` |

**The invariant:** the value of each key is the number of votes for that place among those already visited, and a place that is not a key has had no votes yet. At the start there are no keys and no votes visited. In each round, 1 is added to the key of the vote, or the key is created with 1. On leaving, the ones visited are all of them.

With the empty list `{}` comes out.

**With the club line,** first the dictionary comes out and then the program stops with `KeyError: 'club'`. Nobody voted for it, so the key does not exist.

**To see the places without votes too,** line 2 becomes `count = {"square": 0, "river": 0, "museum": 0, "club": 0}`. `{'square': 3, 'river': 1, 'museum': 1, 'club': 0}` comes out. A vote for `"bar"` depends on the rest. If you left the `if` and the `else`, the key is added with 1. If you took them out and left only the addition, the program stops with a `KeyError`. Both meet the request. Which one is better depends on whether an unexpected vote is accepted or has to be noticed.

**With `draft`** `{'square': 3, 'river': 2, 'museum': 1}` comes out. There is a single list and two arrows that reach it. `append` changes it on the inside, so the loop goes through six votes. It is not changing a list while visiting it: the `append` is carried out before the loop starts.

**One possible variant:**

```python
sizes = ["M", "S", "XL", "M", "S", "M"]
count = {"S": 0, "M": 0, "L": 0}
others = 0
for size in sizes:
    if size in count:
        count[size] = count[size] + 1
    else:
        others = others + 1
print(count)
print("Others:", others)
```

| Round | `size` | Is it there? | `count` | `others` |
| --- | --- | --- | --- | --- |
| before the loop | — | | `{'S': 0, 'M': 0, 'L': 0}` | 0 |
| 1 | `"M"` | yes | `{'S': 0, 'M': 1, 'L': 0}` | 0 |
| 2 | `"S"` | yes | `{'S': 1, 'M': 1, 'L': 0}` | 0 |
| 3 | `"XL"` | no | `{'S': 1, 'M': 1, 'L': 0}` | 1 |
| 4 | `"M"` | yes | `{'S': 1, 'M': 2, 'L': 0}` | 1 |
| 5 | `"S"` | yes | `{'S': 2, 'M': 2, 'L': 0}` | 1 |
| 6 | `"M"` | yes | `{'S': 2, 'M': 3, 'L': 0}` | 1 |

With the empty list `{'S': 0, 'M': 0, 'L': 0}` and `Others: 0` come out.

With `["L", "XS", "XL", "L"]`, `{'S': 0, 'M': 0, 'L': 2}` and `Others: 2` come out. This list exposes a program that recognizes only XL as another size, or one that forgets L. With the list in the instructions, both look right.

Leaving the `else` with `count[size] = 1` does not meet the request: `'XL': 1` appears in the dictionary and there is no number for the others. Nor does starting with `{}`: `'L': 0` is missing.

**The invariant:** the sum of the three values plus `others` is the number of garments already visited. In row 4, 1 + 2 + 0 + 1 = 4. It helps you discover lost garments. It does not say whether each one went to its size: for that you need the other sentence, the one about the value of each key.

It does not show: that the sizes are written correctly. `"m"` ends up in `others`.

## 5. Closing time at the grocery

I would not sign the report as it is. With the three sales, the program shows:

```text
At opening: {'bread': 7, 'milk': 3}
At closing: {'bread': 7, 'milk': 3}
```

At opening time there were 9 loaves of bread and 4 cartons of milk. Line 2 did not keep a copy: `opening` and `stock` refer to the same dictionary. Each sale changes it on the inside and is seen through both names.

**What the report left out:** with the sales entered it only tells about the closing. It looked at both lines together with the empty list, and with no sales the opening and the closing are the same.

What it says about the loop is true: the sales list does not change and it ends. What it says about the `KeyError` holds for those two products, not for any day.

You can sign any of these three, or another that says the same:

- “Rejected. With three sales it shows 7 and 3 at opening, and there were 9 and 4”.
- “Authorized only for days without sales”.
- “Authorized once the opening line is shown before the loop, it is tested again with sales, and only if all the products sold are in the dictionary”. With that change `{'bread': 9, 'milk': 4}` and `{'bread': 7, 'milk': 3}` come out. The program handed in is still not authorized.

To correct it you can also write another dictionary in line 2, with the same numbers: `opening = {"bread": 9, "milk": 4}`.

It is also true that the program stops if something that is not there is sold, and that it can give a negative number if more is sold than there was. They are valid objections to “any day”. On their own, they do not find the opening fault.

It does not show: that the stock written down is what was on the shelves.

The programs, tables and rulings are our own.
