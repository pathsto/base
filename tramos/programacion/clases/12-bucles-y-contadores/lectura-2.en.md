---
original: 3bdc0882ef16
---
# Why it ends and why you believe it

Fictional case. A sensor writes down temperatures. This program counts the ones that reach 30.

```python
temperatures = [28, 31, 30]
high = 0
for degrees in temperatures:
    if degrees >= 30:
        high = high + 1
print("High:", high)
```

`High: 2` comes out. To trust that 2 with any list, you need the two questions you asked about the face-down cards in class 7: what stays true and what decreases.

## What stays true

An **invariant** is a sentence that holds every time the loop is about to decide whether to do another round. With the cards it was “the one I want is not among the face-up cards”. Here it is:

> `high` is the number of temperatures of 30 or more **among those already visited**.

| Already visited | Left | `high` |
| --- | --- | --- |
| none | 3 | 0 |
| 28 | 2 | 0 |
| 28, 31 | 1 | 1 |
| 28, 31, 30 | 0 | 2 |

You defend it in three steps:

1. **At the start.** None has been visited, and among none there are 0. That is why the counter starts at 0 and not at 1.
2. **In each round.** If the new one reaches 30, 1 is added. If not, it stays the same. The sentence holds again, with one more temperature.
3. **On leaving.** The ones already visited are all of them. The sentence now says what you wanted to know.

With the counter inside the loop, step 2 breaks: each round erases what was known about the earlier ones.

## What decreases

The temperatures left go down by one and cannot be fewer than zero. In a `for` over a list that does not change, Python takes care of that: it takes the next element in each round and leaves when there are no more. No line of yours does it, so you cannot forget it either. The loop ends by itself, as long as each round ends.

There is another way to repeat in which that is up to you. `while` looks at the condition before each round, and if it is false, it leaves:

```python
face_down = 3
while face_down > 0:
    print("Left:", face_down)
    face_down = face_down - 1
print("End")
```

`Left: 3`, `Left: 2`, `Left: 1` and `End` come out. What decreases is `face_down`, and it goes down because of line 4. Without that line, the condition would always be true and the loop would never end. In this class, `while` is used only to look at that. To go through a list, use `for`.

The condition “a list that does not change” matters. If the body adds elements to the list being visited, or removes them, elements may be skipped or the loop may not end. Do not do it.

## The empty list: complete the reason

Change line 1 of the first program to `temperatures = []`. Copy onto your sheet and complete:

- The body of the loop is carried out ____ times, because ____.
- ____ comes out. It is correct, because ____.
- If line 2 were also inside the loop, on reaching line 6 `high` ____.
- If you add `print("Last:", degrees)` at the end, with the original list ____ comes out. With the empty one, what happens is that ____, because ____.

Keep your answers for the check.

The Python rules are explained in our own words from [Compound statements, sections 8.2 and 8.3](https://docs.python.org/3.14/reference/compound_stmts.html#the-while-statement), and [The Python Tutorial, section 4.2](https://docs.python.org/3.14/tutorial/controlflow.html#for-statements), by the Python Software Foundation. Link only. The definition of invariant is adapted from [Loop invariant](https://en.wikipedia.org/w/index.php?title=Loop_invariant&oldid=1374771716), introduction, and the quantity that decreases from [Loop variant](https://en.wikipedia.org/w/index.php?title=Loop_variant&oldid=1348317423), introduction, by Wikipedia contributors. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, our own programs, table and examples.
