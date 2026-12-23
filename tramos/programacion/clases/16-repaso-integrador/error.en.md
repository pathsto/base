---
original: c4bc6eb8c827
---
# The workshop’s notes

**Allowed help: no help.** Fictional case.

A pottery workshop has a card reader at the door. It asks for this: **“Each person taps their card when they come in and when they leave. You receive the taps in order, with the workshop empty at the start. Return how many people are still inside according to those taps”**.

```python
def inside(taps):
    is_in = {}
    how_many = 0
    for p in taps:
        if p in is_in and is_in[p]:
            is_in[p] = False
            how_many = how_many - 1
        else:
            is_in[p] = True
            how_many = how_many + 1
    return how_many
```

On line 5, if `p` is not in the dictionary, Python does not work out the second part of the `and`. That is why there is no `KeyError`.

On Monday, the taps were `["Ana", "Leo", "Tina", "Leo", "Ana"]`. At night, the person who locks up counted 2 people in the workshop.

Sol reviewed the function and left nine notes. **Three are wrong.**

- **J.** At the end of each round, `how_many` is the number of people who have `True` in `is_in`.
- **K.** If the list has an odd number of taps, at least one person is still inside.
- **L.** The function returns 1 with Monday’s taps and the person who locks up counted 2, so it does not meet the request.
- **M.** If line 5 said only `if p in is_in:`, with Monday’s taps the same would come out as now.
- **N.** You cannot be sure that the loop ends, because `how_many` sometimes goes up and sometimes down.
- **O.** If the list has an even number of taps, the number of people still inside is even.
- **P.** Monday’s taps are not enough to know why the person who locks up counted one more person.
- **Q.** With the change in note M the same would come out for any list: nobody leaves without having come in.
- **R.** With double the taps, the loop does double the rounds, no matter how many people there are.

Write your verdict for each note before making any table. Then check with a pencil or on Python Tutor. For each mistake, show **the list, the sentence from the request or the quantity that refutes it**, and write a note that you would sign. For each correct one, say what backs it up. Before opening the solution, mark which one made you doubt most.

> **Source:** that `and` does not work out the second part when the first is false is in the [Python reference, section 6.11](https://docs.python.org/3.14/reference/expressions.html#boolean-operations). Link only. The program and the notes are our own.
