---
original: 401309fe87ca
---
# What each line leaves

Fictional case. A travel card has a balance of 900 and a trip costs 250. This program shows how much is left. It is written in **Python**, a programming language.

```python
balance = 900
fare = 250
balance = balance - fare
print(balance)
fare = 300
print("Left", balance)
```

In the programs of this class, each line is carried out once, from top to bottom, without skipping any or going back. The first one is line 1.

## Reading an assignment

A line with `=` is an **assignment**. Python carries it out in this order:

1. It works out what is **on the right**, with what the names are worth at that moment.
2. It gives that result to the name **on the left**.

The `=` does not say that two things are equal. It is an order. Read line 3 like this: “`balance` becomes what it was worth minus `fare`”. A name that receives values this way is called a **variable**.

`+`, `-` and `*` add, subtract and multiply.

## Reading a print

`print` shows something on the screen. It does not change any variable.

- Between quotes goes a **string**, a piece of text. It comes out the same, without the quotes.
- Without quotes goes a name or a calculation. Its value comes out.
- With a comma both come out, separated by a space.

## The table

One row per line. I write how everything is left **after** carrying it out. The dash means that the name does not exist yet.

| Line | Instruction | `balance` | `fare` | Out |
| --- | --- | --- | --- | --- |
| 1 | `balance = 900` | 900 | — | |
| 2 | `fare = 250` | 900 | 250 | |
| 3 | `balance = balance - fare` | 650 | 250 | |
| 4 | `print(balance)` | 650 | 250 | `650` |
| 5 | `fare = 300` | 650 | 300 | |
| 6 | `print("Left", balance)` | 650 | 300 | `Left 650` |

On line 3, the calculation uses the 900 and only then does `balance` become 650. That is why the same name can be on both sides.

Line 5 changes `fare` and nothing else. Line 3 has already been carried out and Python does not do it again. `balance` keeps a result, not the calculation that produced it.

## How it is like the machine

**Little Man Computer** is a model of a computer made for teaching. Its memory is a set of numbered **mailboxes**, and each one holds a number. The number of a mailbox is its **address**. Calculations are done in a separate place, the **accumulator**, which has a single number at a time. For this class these instructions are enough. They are carried out in order, one at a time:

- `LDA 20` copies into the accumulator what is in mailbox 20.
- `STA 20` copies the accumulator into mailbox 20. What was there is lost.
- `ADD 20` adds what is in mailbox 20 to the accumulator, and `SUB 20` subtracts it.
- `HLT` stops the machine.

`20  DAT 6` is not an order: it leaves a 6 in mailbox 20 before starting.

| In Little Man Computer | In Python |
| --- | --- |
| `LDA 20` looks up address 20 | `print(balance)` looks up the name `balance` |
| `STA 20` overwrites what was in the mailbox | assigning again overwrites: `balance` no longer gives 900 |
| Reading a mailbox does not empty it | Using a name does not change it |

There is also a difference in size. Line 3 brings two values, subtracts and assigns. In the machine that takes three instructions: `LDA`, `SUB` and `STA`.

The comparison is good to start with, but it does not go all the way. In the next reading you will see where it breaks down.

The Python rules are explained in our own words from [The Python Tutorial, chapter 3](https://docs.python.org/3.14/tutorial/introduction.html), by the Python Software Foundation. Link only. The machine is adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, comparison, our own program, table and example.
