---
original: 2b3e5df5430f
---
# What each row counts

Fictional texts. The outputs are from Python 3.14.3. With 3.13.12, 3.12.8, 3.11.11 and 3.9.6 the result was the same.

## 1. The table by hand

There will be 12 pairs: each word has a token after it. They are `the cat`, `cat eats`, `eats and`, `and the`, `the cat`, `cat sleeps`, `sleeps and`, `and the`, `the dog`, `dog eats`, `eats alone` and `alone <end>`.

| Current | Counts | Total | Proportions |
| --- | --- | --- | --- |
| `the` | `cat` 2, `dog` 1 | 3 | 2/3 ≈ 0.67 and 1/3 ≈ 0.33 |
| `cat` | `eats` 1, `sleeps` 1 | 2 | 1/2 = 0.5 each |
| `eats` | `and` 1, `alone` 1 | 2 | 1/2 = 0.5 each |
| `and` | `the` 2 | 2 | 1 |
| `sleeps` | `and` 1 | 1 | 1 |
| `dog` | `eats` 1 | 1 | 1 |
| `alone` | `<end>` 1 | 1 | 1 |
| `<end>` | none | 0 | there are none |

The order of the rows can be different. The totals add up to 12.

**`eats` and `sleeps`.** `eats` split its two counts between two continuations. `sleeps` had only one, and it took everything. Both add up to 1 because each one shares out **its own** total, whether it is 2 or 1.

**The row for `<end>`.** Turning into proportions is sharing out a total. No pair starts with `<end>`, so the total is 0 and there is nothing to share out. “0 out of 0” has no answer.

**`dog eats` and `cat eats`.** The table answers the same: `and` with 0.5 and `alone` with 0.5. It only looks at the last token, and in both cases it is `eats`. In the text, `cat eats` was followed by `and` and `dog eats` was followed by `alone`. That difference is in the text and not in the table.

It does not show: that the same thing happens in another text. These are twelve made-up words.

## 2. The text, from a file

```text
['the', 'cat', 'eats', 'and', 'the', 'cat', 'sleeps', 'and', 'the', 'dog', 'eats', 'alone', '<end>']
```

**With three lines and extra spaces,** the list does not change. `split` cuts at the spaces and at the line breaks, and several in a row count as one cut. That is why a file of 40 words gives 41 elements, counting `<end>`, however it is divided.

**With `cafe.txt`** five tokens come out both times:

```text
['the', 'café', 'opens', 'today', '<end>']
['the', 'cafÃ©', 'opens', 'today', '<end>']
```

One changed, the one with the accent, and Python did not warn about anything. Getting the expected number of tokens does not prove that it was read correctly.

**With the empty file** `['<end>']` comes out.

It does not show: that any other encoding fails like this. Another combination can give other letters or stop with an error.

## 3. One row per token

The four places are `"<end>"`, `{}`, `current` and `following`. This comes out:

```text
the {'cat': 2, 'dog': 1}
cat {'eats': 1, 'sleeps': 1}
eats {'and': 1, 'alone': 1}
and {'the': 2}
sleeps {'and': 1}
dog {'eats': 1}
alone {'<end>': 1}
<end> {}
```

**The check of the total.** One way, to add at the end:

```python
everything = 0
for token in counts:
    row = counts[token]
    for following in row:
        everything = everything + row[following]
print("Counts:", everything)
```

`Counts: 12` comes out, one less than the tokens in the list.

**With `current = following` inside the `if`,** all the rows come out empty and the total is 0. `current` starts as `""`, so the condition is false in the first round. As the only thing that could change it is inside, it stays false forever. There is no error on the screen.

It does not show: that the program counts any text correctly. It shows that it matches a table made by hand that has a repeated token with different continuations. That uncovers several faults that a text without repetitions would not show.

## 4. Divide, check and ask

One version, to add to `pairs.py`:

```python
def sum_of(row):
    total = 0
    for following in row:
        total = total + row[following]
    return total

def proportions(row):
    total = sum_of(row)
    result = {}
    for following in row:
        result[following] = row[following] / total
    return result

for token in counts:
    if sum_of(counts[token]) == 0:
        print(token, "no counts")
    else:
        shares = proportions(counts[token])
        shown = {}
        for following in shares:
            shown[following] = round(shares[following], 2)
        share_sum = sum_of(shares)
        print(token, shown)
        print("   share_sum", share_sum, share_sum == 1, 0.999999 < share_sum and share_sum < 1.000001)
```

Comparing with `== 0` is fine for the counts, because they are whole numbers and are stored exactly. For the proportions you use the tolerance.

**With `cat.txt`** the proportions are the ones from part 1. Python adds `.0` to the whole ones. The seven rows add up to `1.0` and pass both checks. `<end>` comes out as `no counts`.

**With `moon.txt`** there are 17 counts and the rows of the tokens that repeat are:

| Current | Counts | Proportions |
| --- | --- | --- |
| `the` | `girl` 2, `door` 2, `snow` 1, `moon` 1 | 0.33, 0.33, 0.17 and 0.17 |
| `girl` | `opens` 1, `sees` 1 | 0.5 each |
| `door` | `and` 1, `<end>` 1 | 0.5 each |
| `and` | `the` 2 | 1 |

`opens`, `sees` and `guards` go to `the`; `snow` goes to `and`, and `moon` to `guards`, all with proportion 1. The row for `<end>` is left without proportions.

**The row that fails with `==` is the one for `the`:**

```text
the {'girl': 0.33, 'door': 0.33, 'snow': 0.17, 'moon': 0.17}
   share_sum 0.9999999999999999 False True
```

It is away from 1 in the sixteenth digit. If a count were skipped when dividing and the total were still 6, it would be away by 1/6, about 0.17. The tolerance of one millionth separates that case well from rounding. If the count was lost when counting, the total becomes 5 and the sum is 1 again, apart from rounding: you uncover that with the total of counts, which has to be 17, or with the row made by hand.

If you rounded before adding, you got 1 here: 0.33 + 0.33 + 0.17 + 0.17. It is a coincidence: with 1, 4 and 1 it gives 1.01. If you added in another order or with another Python function, `1.0` may come out: that is why the check cannot depend on `==`.

**The division by zero.** For example, with `print(1 / sum_of(counts["<end>"]))`, it ends with `ZeroDivisionError: division by zero`. `proportions(counts["<end>"])` does not let you see it: it returns `{}`, because it never gets to divide. Neither does `counts["<end>"]["the"]`, which stops earlier, with a `KeyError`.

**Your text is solved correctly if:**

- the total of counts is the number of words;
- the row you counted by hand matches the program's, continuation by continuation;
- each row with counts passes the check with tolerance, and `<end>` is left without counts;
- you wrote down the first difference you found, if there was one, and where it came from. A capital letter or an attached comma is the most common.

It does not show: that the proportions work for texts by another person or on another topic.

## 5. The river notice

I would reject it for predicting what comes next. With that function this comes out:

```text
when {}
raining {'when': 1}
the {'raining': 1, 'and': 2}
river {'the': 2}
rises {'river': 1}
and {'rises': 1, 'closes': 1}
bridge {'the': 1}
closes {'bridge': 1}
falls {'river': 1}
<end> {'falls': 1}
```

The row for `the` says that `raining` came after it once and `and` twice. In the text, after `the` came `river` twice and `bridge` once. The table stores what came **before** each token. In the function, the row is chosen with `following` and `current` is added inside it: they are swapped.

The numbers in the report are true. There are 13 counts, the rows with counts add up to 1 and there is a single empty row. What is false is what it concludes: that the empty row is the right one and that the table is ready.

The checks do not uncover it. Turning the pairs around does not change how many there are, and any row of counts divided by its total adds up to 1. The empty row, on the other hand, was in plain sight: it is the one for `when`, the first word, and the one that has to be empty is the one for `<end>`.

You can sign any of these, or another one that says the same:

- “Rejected for predicting what comes next. The row for `<end>` has a count, and nothing comes after the end”.
- “Rejected. In the text, after `the` comes `river` twice and `bridge` once, and the table does not say so”.
- “Approved when the function uses `row = counts[current]` and adds in `row[following]`, and the row for `the` matches one counted by hand”. With that change, the row becomes `{'river': 2, 'bridge': 1}`.

It is also true that 13 words are very few to predict a town's notices. It is a good objection, but on its own it does not find the fault: with a thousand notices, the table would still store what came before. And saying that it works for “what usually comes before” is correct, although it is not what was asked for.

It does not show: that, once corrected, it gets new notices right.

The programs, tables and rulings are our own.
