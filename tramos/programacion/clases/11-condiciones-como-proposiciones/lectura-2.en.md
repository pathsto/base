---
original: 14230d2a4ecf
---
# The first one that holds

Fictional case. A parking lot charges 500 up to 1 hour, 1500 up to 4 hours and 3000 for more. Hours are counted whole.

```python
hours = int(input("Hours: "))
if hours <= 1:
    price = 500
elif hours <= 4:
    price = 1500
else:
    price = 3000
print("Price:", price)
```

`elif` is short for “else if”: “if not, and if also…”. Python looks at the conditions from top to bottom. It carries out the branch of the **first** one that gives `True` and skips everything else. The conditions further down are not even worked out. It is the first way of handing out the counters.

| In | Line 2 | Line 4 | Branch | Out |
| --- | --- | --- | --- | --- |
| 1 | `True` | not looked at | line 3 | `Price: 500` |
| 2 | `False` | `True` | line 5 | `Price: 1500` |
| 4 | `False` | `True` | line 5 | `Price: 1500` |
| 5 | `False` | `False` | line 7 | `Price: 3000` |

Look at the first row. `1 <= 4` is also true, but Python never gets to ask. Line 4 is only reached with more than 1 hour. That is why it is enough to write `hours <= 4` there: the “more than 1” part is already guaranteed.

## If the order changes

Suppose someone puts the widest condition first:

```python
if hours <= 4:
    price = 1500
elif hours <= 1:
    price = 500
else:
    price = 3000
```

With 1 hour the first one holds and the price is 1500. The 500 branch is written, but no number reaches it: everything up to 1 is also up to 4. Python does not mark it as an error. You find it by following a value that should land there.

## Two ifs in a row: complete the reason

Now someone goes back to the program at the beginning and changes a single word. Line 4 says `if` instead of `elif`:

```python
hours = int(input("Hours: "))
if hours <= 1:
    price = 500
if hours <= 4:
    price = 1500
else:
    price = 3000
print("Price:", price)
```

They are two separate questions. The second one is **always** asked, whatever happened with the first. The `else` belongs to the second.

Copy this on your sheet and complete it:

- With 1 hour, after line 3 `price` refers to ____. Then Python looks at line 4, which gives ____. In the end ____ comes out.
- With 5 hours ____ comes out, because ____.
- The numbers of hours whose price changes compared with the first program are ____, because ____.

Keep your answers for the check.

The Python rules are explained in our own words from [The Python Tutorial, section 4.1](https://docs.python.org/3.14/tutorial/controlflow.html#if-statements), and [Compound statements, section 8.1](https://docs.python.org/3.14/reference/compound_stmts.html#the-if-statement), by the Python Software Foundation. Link only. The programs and the table are our own.
