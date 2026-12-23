---
original: 305c74a48174
---
# The hypothesis before looking

Fictional case. A hardware store asks for this: **“Each meter of rope costs 80. From 20 meters up, 300 is taken off. Cutting adds 150”**.

```python
def goods(meters):
    return meters * 80
def discount(meters):
    cut = 0
    if meters >= 20:
        amount = 300
    return cut
def charge(meters):
    amount = goods(meters)
    cut = discount(meters)
    return amount - cut + 150
print(charge(5), 550)
print(charge(20), 1450)
```

As in class 14, each `print` shows what the function returns and the expected result, which comes from the request. `550 550` and `1750 1450` come out. The second test does not match and the request confirms it: the program does not meet the request. We still have to find out **which line** the mistake is in.

## Where it shows is not where it starts

A mistake in the code is called a ***bug***. The **failure** is what you see: a result that is not the right one. It shows on line 11, which returns 1750. That does not say that line 11 is wrong. Perhaps it did its calculation properly with a value that was already wrong. **Debugging** is going from where the failure shows to where it starts, and correcting it there.

## A hypothesis that can fall

Before looking at anything, write a **hypothesis**: a possible explanation, with a place. It has to say three things:

1. **Where** the failure would start.
2. **What value you would see** if it were true.
3. **What value rules it out.**

“There is something odd in the discounts” is no use: no value rules it out.

First, compare each hypothesis with what you already know. “Line 11 adds the cut instead of subtracting it” would give 1600 + 300 + 150 = 2050. 1750 came out. It is ruled out without running anything.

Two are left. Write them in a **log**:

| Hypothesis, with 20 meters | If it is true, you see | Ruled out by |
| --- | --- | --- |
| `goods` is wrong | `amount` other than 1600 | `amount` at 1600 |
| `discount` is wrong | `cut` other than 300 | `cut` at 300 |

## Looking without touching

Both values exist after line 10. There, before the `return`, add a `print` with names:

```python
    print("amount", amount, "cut", cut)
```

Run **only the test that fails**. This comes out:

```text
amount 1600 cut 0
1750 1450
```

- `amount` is at 1600: the first hypothesis is ruled out.
- `cut` is at 0: the second one **still stands**.

The fact that it still stands does not prove it yet. It narrows the place: the failure starts in `discount` or in what `discount` received. It received a 20, as it should. On line 5, `20 >= 20` gives `True`. Line 6 stores the 300 in `amount`, a name inside the function that nobody uses, and `cut` is still 0. The bug is there: it should be `cut = 300`.

That `print` is for looking. It changes no value and it is taken out at the end.

If instead you had written `- 150` on line 11, `charge(20)` would give 1450. And `charge(5)`, which worked, would give 250.

> **Source:** the idea that a failure may show far from where it starts, and the order of studying the data, writing a hypothesis with its prediction, looking without altering and taking notes, adapt [Reading 13: Debugging](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/), from MIT course 6.031. The name *bug* comes from Wikipedia contributors, [Software bug](https://en.wikipedia.org/w/index.php?title=Software_bug&oldid=1392617408). Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, the three parts of the hypothesis, program, log and examples of our own.
