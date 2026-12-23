---
original: 8a3c8c1ec8af
---
# Defining is not calling

Fictional case. A shop rents out bikes at 400 per hour, plus a fixed 1000 for the helmet.

```python
def cost(hours):
    total = hours * 400
    return total + 1000
print("Start")
payment = cost(3)
print("To pay:", payment)
```

## Two moments

- **Defining.** Line 1 starts with `def` and ends with a colon. It makes the name `cost` refer to a **function**: some lines kept to be used later. Those lines are moved in and form the **body**. When defining, Python does not carry out the body.
- **Calling.** `cost(3)`, with the name and the parentheses, asks the function to work. Python leaves line 5 waiting, carries out the body and goes back to line 5.

## What goes in and what comes back

- `hours` is the **parameter**: the name that appears in the definition.
- 3 is the **argument**: the value passed when calling. When the call starts, `hours` refers to that 3.
- `return` ends the call and **returns** a value. On line 5, `cost(3)` becomes worth 2200.

If there is a calculation between the parentheses, Python does it first and passes the result. If there are two parameters, the first argument goes to the first one and the second, to the second. If one is missing, the program stops with a `TypeError`.

## The order in which it happens

| Step | Line | Inside `cost` | Outside | Out |
| --- | --- | --- | --- | --- |
| 1 | 1 | — | `cost` exists | |
| 2 | 4 | — | | `Start` |
| 3 | 5 | the call starts: `hours` is 3 | line 5 waits | |
| 4 | 2 | `total` is 1200 | | |
| 5 | 3 | returns 2200 | | |
| 6 | 5 | the call is over | `payment` is 2200 | |
| 7 | 6 | — | | `To pay: 2200` |

Lines 2 and 3 are written above, but they are carried out after line 4.

## Inside and outside

`hours` and `total` are created in the call and can only be used in the body. If you add `print(total)` at the end, Python stops with a `NameError`: no `total` exists outside. Another call starts with new names.

What if there is a name outside that is spelled the same? It is another name. In the programs of this class, if you assign something to a name inside, that name moves and the one outside stays where it was.

The only thing that comes back by itself is the value of `return`. A line that says just `cost(3)` does the calculation and loses the 2200, because nobody keeps it or uses it.

With a list something else can happen: if the function changes it on the inside, it is seen from outside even without `return`. You will investigate it in the practice.

The Python rules are explained in our own words from [The Python Tutorial, section 4.8](https://docs.python.org/3.14/tutorial/controlflow.html#defining-functions), and the [Programming FAQ](https://docs.python.org/3.14/faq/programming.html#what-is-the-difference-between-arguments-and-parameters), by the Python Software Foundation. Link only. That the caller pauses and then picks up again comes from Wikipedia contributors, [Subrutina](https://es.wikipedia.org/w/index.php?title=Subrutina&oldid=176135466), in Spanish. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, and our own program, table and examples.
