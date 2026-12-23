---
original: 961e9abc9a16
---
# A message in numbers

Fictional case. A language model is a calculation: it receives a text and gives a score to each possible continuation. To calculate it needs numbers, so someone split the texts into pieces and gave each piece a number.

This message arrived like this:

```text
3 3 7 12 15 15 21
```

**Before you scroll down,** answer on paper: how many letters does the message have? How many times does the letter `c` appear? Write down what you can know by looking only at the numbers and what you cannot.

Now, this is the table that was used:

| Number | Piece |
| --- | --- |
| 3 | `ca` |
| 7 | `o` |
| 12 | a space |
| 15 | `co` |
| 21 | `a` |

- Rebuild the message and count the `c` letters again.
- Write `coco` in numbers. Is there only one way?
- Try to write `caos` and `taco`. What are you missing?
- Who could have decided that `ca` and `co` deserve a number of their own? Propose a rule that a machine with no knowledge of the language could follow.

Keep the sheet. In this class you will build a rule like that with a pencil, and then with a program.

Case and table written for this class.
