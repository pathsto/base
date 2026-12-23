---
original: a4f5d05688c7
---
# What comes in is a string

`5` is a number. `"5"` is a string that has one digit. With `print` both come out the same, but `+` treats them differently:

- Between two numbers, it adds. `5 + 3` gives 8.
- Between two strings, it joins them. `"5" + "3"` gives `"53"`.
- Between a string and a number, Python stops with an error.

## Asking for a value

`input` shows a question, waits for someone to type and returns what was typed. **It always returns it as a string**, even if it is digits. `int` makes a whole number out of a string.

Fictional case. Someone types 4.

```python
text = input("Tickets: ")
tickets = int(text)
print(text + text)
print(tickets + tickets)
```

`44` and `8` come out. Line 2 did not change `text`: it made a number and gave it to `tickets`. It can also be written on a single line: `tickets = int(input("Tickets: "))`.

## When Python stops

Start with the **last line** of the message. It says the type of error and what happened. Then look at which line of the program it stopped on.

| Line in the program | Last line of the message |
| --- | --- |
| `print(cpy)`, if only `copy` exists | `NameError: name 'cpy' is not defined. Did you mean: 'copy'?` |
| `print("4" + 1)` | `TypeError: can only concatenate str (not "int") to str` |
| `print(int("4 kg"))` | `ValueError: invalid literal for int() with base 10: '4 kg'` |
| `print("Hello"` | `SyntaxError: '(' was never closed` |

`str` is the type of strings and `int`, the type of whole numbers.

- With a `SyntaxError`, Python could not read the program. **No** line was carried out.
- With the other three, the lines above have already been carried out. What they showed stays on the screen.

The line where it stopped is where the problem showed up. The cause may be further up.

These messages are from Python 3.14.3, and 3.11 gives the same ones. The wording changes between versions: with 3.9.6, the unclosed parenthesis says `unexpected EOF while parsing` and the `NameError` does not suggest another name. Go by the type of error and by the line.

## Decide before testing

Fictional case. Someone types 20.

```python
age = input("Age: ")
print("This year:", age)
print("In a year:", age + 1)
```

Write what comes out, whether the program reaches the end and what you would change. Keep your decision. This program comes back in the check.

## To take away

- In an assignment, the right side is worked out first. Then the name on the left comes to refer to the result.
- A line that has been carried out is not done again. If you change a name, earlier results stay as they were.
- Two names can refer to the same object. Assigning moves only one name.
- `input` returns a string. To do calculations, convert it with `int`.

The Python rules are explained in our own words from [Built-in Functions](https://docs.python.org/3.14/library/functions.html) and [The Python Tutorial, chapter 8](https://docs.python.org/3.14/tutorial/errors.html), by the Python Software Foundation. Link only. The error messages come from running those lines. The programs and examples are our own.
