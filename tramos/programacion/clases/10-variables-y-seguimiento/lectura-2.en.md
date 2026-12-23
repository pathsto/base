---
original: e321a2e9f6e9
---
# A name is not a box

Fictional case. A hall has 40 bookings. Someone notes the amount under another name before adding 5.

```python
bookings = 40
copy = bookings
bookings = bookings + 5
print(copy)
```

In Python, each value is an **object**: this 40, that string. An assignment does not put the object inside the name. It makes the name **refer** to that object, like a label in the opening activity.

| After line | `bookings` refers to | `copy` refers to |
| --- | --- | --- |
| 1 | a 40 | — |
| 2 | that 40 | that same 40 |
| 3 | a 45 | the 40 from before |

Line 2 does not make another 40 and does not tie the two names together either. It looks up what `bookings` refers to **at that moment** and makes `copy` refer to the same thing. Line 3 works out a 45 and moves only one name: the one on the left. `40` comes out.

## Where the comparison breaks down

- **Existing.** Mailbox 20 is there before starting. A name does not exist until something is assigned to it. If you use it earlier, Python stops with a `NameError`. Capital letters count: `copy` and `Copy` are two different names.
- **Copying.** In the machine, `LDA 20` and `STA 21` leave the number written twice, once in each mailbox. After `copy = bookings` there are two names and a single object.
- **What can be there.** A mailbox holds a number. A name can refer to a number and later to a string. Being a number or a string belongs to the object, not to the name.

With numbers and strings, if every name already has something assigned, imagining boxes leads to the same output. Those objects do not change on the inside: `+` gives another result and leaves the originals as they were. Later on you will use values that can change on the inside, such as lists. There, imagining boxes could make you predict wrongly.

## Complete the reason

```python
shift = "morning"
notice = shift
shift = "night"
print(notice)
shift = 3
print(shift)
```

Draw on paper the names and the objects after each line, with an arrow from each name to its object. Then complete:

- After line 2, `shift` and `notice` refer to ____.
- Line 3 does not change the string `"morning"`. It makes ____.
- Line 5 is carried out without problems, although `shift` referred to a string, because ____.

Now cross out line 1. What happens? Keep your answer for the check.

The Python rules are explained in our own words from [Data model, section 3.1](https://docs.python.org/3.14/reference/datamodel.html), and [The Python Tutorial, chapter 3](https://docs.python.org/3.14/tutorial/introduction.html), by the Python Software Foundation. Link only. The machine is adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, comparison, our own programs, table and examples.
