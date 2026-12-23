---
original: 634f3e2d0b00
---
# One condition, two paths

Fictional case. The sign on a freight elevator says: “Over 300 kilos, the alarm sounds.” This Python program does what the sign asks.

```python
weight = 300
if weight > 300:
    print("Alarm")
else:
    print("Going up")
print("Done")
```

## The condition

`weight > 300` is a **condition**. It states something that, at that moment, is true or false. In logic, a statement like that is called a **proposition**. Python works it out with what `weight` is worth when it reaches that line and gets one of these two values:

- `True`, if it is true.
- `False`, if it is false.

They have a capital letter and no quotes, because they are not strings, that is, pieces of text. Their type is called `bool`, or **Boolean**. Propositions are covered in depth in [Logic class 1](../../logica/01/). You do not need to have done it.

## The branches

- The `if` line has the condition and ends with a colon.
- What depends on it goes underneath, moved in four spaces. That is a **branch**. It is carried out only if the condition gives `True`.
- `else` has no condition. Its branch is carried out when the one in the `if` gives `False`.
- A line that is not moved in no longer depends on the condition. It is always carried out.

| Line | What happens | Out |
| --- | --- | --- |
| 1 | `weight` refers to 300 | |
| 2 | `weight > 300` gives `False` | |
| 3 | it is not carried out | |
| 5 | the `else` branch is carried out | `Going up` |
| 6 | it is always carried out | `Done` |

Line 4 has no row: `else:` only marks where the other branch starts.

## The exact value

With 299 and with 301 there is no doubt. The one that makes you think is 300, the **boundary**.

| Condition | 299 | 300 | 301 |
| --- | --- | --- | --- |
| `weight > 300`, greater | `False` | `False` | `True` |
| `weight >= 300`, greater or equal | `False` | `True` | `True` |
| `weight < 300`, less | `True` | `False` | `False` |
| `weight <= 300`, less or equal | `True` | `True` | `False` |
| `weight == 300`, equal | `False` | `True` | `False` |
| `weight != 300`, different | `True` | `False` | `True` |

`>` and `>=` give the same with 299 and with 301. Only 300 tells them apart. Which one goes there? The request decides. “Over 300” leaves 300 out: use `>`. “From 300 up” includes it: use `>=`.

## One equals sign or two

`=` assigns and `==` compares. If you write `if weight = 300:`, Python gives a `SyntaxError` and carries out no line at all.

A string and a number are never equal: `"300" == 300` gives `False`, with no error. On the other hand, `"300" > 250` stops with a `TypeError`, because there is no way to decide which one is greater. If the value comes in through `input`, convert it before comparing it with a number.

The Python rules are explained in our own words from [The Python Tutorial, section 4.1](https://docs.python.org/3.14/tutorial/controlflow.html#if-statements), [Expressions, section 6.10](https://docs.python.org/3.14/reference/expressions.html#comparisons), and [Built-in Types](https://docs.python.org/3.14/library/stdtypes.html#boolean-type-bool), by the Python Software Foundation. Link only. The program, the tables and the example are our own.
