---
original: 3195d838a083
---
# What the arrows show

Fictional cases. I would correct **L, M, N and Q**. The outputs are from Python 3.14.3, and with 3.11.11 they were the same.

## Pool

| Line | `capacity` | `free` | Out |
| --- | --- | --- | --- |
| 1 | 50 | — | |
| 2 | 50 | 50 | |
| 3 | 70 | 50 | |
| 4 | 70 | 35 | |
| 5 | 70 | 35 | `70 35` |

**J is correct.** `free = capacity` makes the two names refer to the same object. In Python Tutor you see two arrows to a single 50.

**M is false.** Row 3 shows that `free` is still at 50. They referred to the same 50, but line 3 moves only the name on the left. I would sign: “`70 35` comes out, because line 3 changes only `capacity`.”

**P is correct.** Line 3 uses and changes `capacity`. Line 4 uses and changes `free`. Neither needs what the other leaves, so `70 35` comes out in both orders.

**R is correct.** With that change, `capacity` is already worth 70 when `free` takes it, and 70 − 15 is 55. M and R name the same output, but one is about the original program and the other, about the changed one.

## Sign

| Line | `floor` | `door` | Out |
| --- | --- | --- | --- |
| 1 | `"4"` | — | |
| 2 | `"4"` | 4 | |
| 3 | `"4"` | 4 | `4 4` |
| 4 | `"4B"` | 4 | |
| 5 | `"4B"` | 4 | `4B` |

**K is correct.** `print` takes the quotes off. To know which one is the string you have to look at the assignment or the drawing.

**N is false.** `floor` is a string and `door`, a number. `+` neither joins them nor adds them. After showing `4 4`, the program stops on line 4 and line 5 is not carried out:

```text
TypeError: can only concatenate str (not "int") to str
```

I would sign: “With `floor + door` it stops on line 4.” `44` would come out if `door` were `"4"`.

**Q is false.** `floor = 7` is carried out without problems. Being a string belongs to the object `"4B"`, not to the name `floor`. I would sign: “After `floor = 7`, `floor` refers to a number.” The note mixes up two similar things: assigning a number is allowed, and adding a number to a string is not.

## Scale

| Line | `reading` | `weight` | In or out |
| --- | --- | --- | --- |
| 1 | `"30"` | — | `30` comes in |
| 2 | `"30"` | 30 | |
| 3 | `"30"` | 30 | `Reading: 30` comes out |
| 4 | `"30"` | 32 | |
| 5 | `"30"` | 32 | `With box: 32` comes out |

**L is false.** `int(reading)` makes a new number and leaves the string as it was. I would sign: “`weight` refers to a number and `reading`, to a string.” The output of line 3 does not give it away, for the same reason as in K. If you add `print(reading + 2)` at the end, the program stops there with a `TypeError`.

**O is correct.** `int` cannot read `30 kg` as a whole number:

```text
ValueError: invalid literal for int() with base 10: '30 kg'
```

Line 3 is further down and never gets carried out. The question from line 1 did show.

## What to look at

A note about an output is reviewed with the output. A note about what each thing is needs the table with quotes or the drawing. In the two notes about changes of order, the question was the same: does either of the two lines use what the other leaves?

The programs, tables and notes are our own.
