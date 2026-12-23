---
original: e7e390d301f7
---
# The count you defend

## Back to the card sheet (7 min)

Copy your first answer before touching it. Make the table of the program at the end of this page, with the pile from the question: red, black, red, red, black. Then run it. If you cannot, compare it with the table below.

- My first answer said that the final number was… The table shows…
- The change I proposed was… Now I would move…
- The row that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

## Present a loop and its reason (10 min)

Choose one program from the practice with a counter or a dictionary. Attach the table you made **before** running it, with one row per round.

- Write its invariant and defend it at the start, in each round and on leaving. If it is a dictionary that starts empty, it has two parts: the value of each key is the number of those elements among the ones already visited, and a category that is not a key has not come up yet.
- Say which quantity decreases and what makes it go down: the `for` or a line of the body.
- Show what comes out with the empty list and why it is correct or not.
- Point to a line that changes an object on the inside or one that moves a name. If your program has both, mark one of each.

Mark each decision as **backed**, **contradicted** or **without enough proof**. Close with a limit on what you can claim.

## Verification report (8 min)

- I did on my own… I consulted…
- I ran it on… with Python version… If I did not run it, I compared with…
- For each result I expected… I observed… I corrected… This is still not proved…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after making the table

The sheet from the first question, written in Python:

```python
cards = ["red", "black", "red", "red", "black"]
for card in cards:
    counter = 0
    if card == "red":
        counter = counter + 1
print(counter)
```

| Round | `card` | `counter` at the end of the round |
| --- | --- | --- |
| 1 | `"red"` | 1 |
| 2 | `"black"` | 0 |
| 3 | `"red"` | 1 |
| 4 | `"red"` | 1 |
| 5 | `"black"` | 0 |

`0` comes out, and there are three red cards. If the last card were red, `1` would come out: the sheet only says what the last one was like. It is fixed by setting the counter to 0 only once, before the first card. With the empty pile, that version says 0. The original has no counter to say, and in Python it stops with a `NameError`.

Our own template, program and criteria.
