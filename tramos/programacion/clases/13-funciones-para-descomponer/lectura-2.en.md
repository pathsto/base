---
original: 4f262845b7bf
---
# Returning is not showing

These two functions do the same sum. They are the two cards from the opening, without the 3.

```python
def double_a(n):
    return n * 2
def double_b(n):
    print(n * 2)
x = double_a(5)
y = double_b(5)
print("x:", x)
print("y:", y)
```

This comes out:

```text
10
x: 10
y: None
```

- Line 5 shows nothing. `double_a` **returns** the 10 and `x` refers to it.
- Line 6 shows the first `10`, because `double_b` has a `print`. It shows it to whoever is looking at the screen. The program does not receive that 10.
- A function that reaches the end without going through a `return` returns `None`, a Python value used to say “nothing”. That is why `y` refers to `None`.

If you add `print(y + 1)`, Python stops with a `TypeError`: it cannot add `None` and a number. With `x + 1`, 11 comes out.

Which one suits you? If another part of the program needs the result, you need `return`. If it is only for someone to read, `print` is enough. A function can do both things.

## Nothing follows after return

Fictional case. A bookshop charges 700 for delivery. From 5000 up it is free.

```python
def delivery(total):
    if total >= 5000:
        return 0
    return 700
    print("Done")
print(delivery(5000))
print(delivery(4999))
```

`0` and `700` come out.

- With 5000, line 3 is carried out. **The call ends** there: line 4 is not carried out, even though it is not inside the `if`.
- With 4999 the condition gives `False` and line 4 is carried out.
- Line 5 is never carried out. Both paths end before it. Python gives no warning.

That is why no `else` is needed here: line 4 is only reached if the condition gave `False`.

## Complete the reason

Fictional case. A club groups its members by age.

```python
def group(age):
    if age < 12:
        return "child"
    if age < 18:
        return "junior"
print(group(10))
print(group(18))
```

Copy this on your sheet and complete it:

- With 10, ____ comes out. Line 4 is not looked at, even though 10 is also less than 18, because ____.
- With 18, both conditions give ____. The call reaches the end of the body and returns ____.
- For 18 to give `"adult"`, I would add the line ____ at ____.

Keep your answers for the check.

The Python rules are explained in our own words from [The Python Tutorial, section 4.8](https://docs.python.org/3.14/tutorial/controlflow.html#defining-functions), and [Simple statements, the return statement](https://docs.python.org/3.14/reference/simple_stmts.html#the-return-statement), by the Python Software Foundation. Link only. The programs and the outputs are our own.
