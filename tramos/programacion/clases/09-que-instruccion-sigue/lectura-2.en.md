---
original: 081a7fa62182
---
# Zero and negative numbers

A subtraction can give three kinds of result. This is what each conditional branch does in the class simulator:

| The accumulator is | `BRZ` | `BRP` |
| --- | --- | --- |
| positive | not taken | taken |
| 0 | taken | taken |
| negative | not taken | not taken |

The name of `BRP` is misleading: it says “positive”, but it is **also taken with zero**. With zero both are taken.

After a subtraction that gives a negative number nothing special happens. The machine does not stop or warn you. `BRP` is not taken, the PC keeps the next address and the negative number is still in the accumulator.

That is what this simulator does. The description of LMC says less: after a negative subtraction it makes sure that `BRP` is not taken, but it does not define which number is left in the accumulator or what `BRZ` does. Another version may behave differently.

## Two questions in a row

Fictional case. A bus has 40 seats. The number of people waiting comes in. If there are too many people, the number left over goes out. If it is an exact fit, 500 goes out, the signal for “full”. If there are free seats, nothing goes out.

```
00  INP
01  SUB 20
02  BRZ 05
03  BRP 06
04  HLT
05  LDA 21
06  OUT
07  HLT
20  DAT 40
21  DAT 500
```

With 55, the subtraction gives 15.

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 55 | | 55 comes in |
| 01 | `SUB 20` | 15 | | |
| 02 | `BRZ 05`, not taken | 15 | | |
| 03 | `BRP 06`, taken | 15 | | |
| 06 | `OUT` | 15 | | 15 goes out |
| 07 | `HLT` | 15 | | |

Both questions look at the same number, because a branch does not change it.

## Complete the reason

On paper, work out the table with 40 and the table with 25. Then complete:

- With 40, row 01 leaves ____. `BRZ 05` ____ and ____ goes out.
- With 40, line 03 ____ read.
- With 25, row 01 leaves ____. Neither of the two is taken, because ____.

Now look at another version of the sheet. It is the same, but 02 says `BRP 06` and 03 says `BRZ 05`. Predict what goes out with 40. Which number would the accumulator have to hold on reaching 03 for that `BRZ` to be taken? Keep your answer for the check.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). What is left undefined after a negative subtraction also comes from there. Changes: translation, summary, a table of the three cases, our own program and example.
