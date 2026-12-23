---
original: b80891794dea
---
# What the paths show

Fictional cases. I would correct **K, L, O and R**.

## Parking lot

| PC | Instruction | With 80 | With 95 | With 60 | With 580 |
| --- | --- | --- | --- | --- | --- |
| 00 | `INP` | 80 | 95 | 60 | 580 |
| 01 | `SUB 20` | 0 | 15 | −20 | 500 |
| 02 | `BRP 04` | 0, taken | 15, taken | −20, not taken | 500, taken |
| 03 | `LDA 21` | not read | not read | 500 | not read |
| 04 | `OUT` | 0 goes out | 15 goes out | 500 goes out | 500 goes out |
| 05 | `HLT` | 0 | 15 | 500 | 500 |

**J is correct:** row 01 leaves 0 and `BRP` is taken with 0.

**L is false.** With 95, row 01 leaves 15 and the branch is taken. I would sign: “After 02, the simulator shows 04 in the PC.” 03 would appear with 60.

**O is false.** The first half is true. The second is not: a branch does not change the accumulator, whether it is taken or not. I would sign: “The branch on 02 is not taken and the accumulator is still −20.”

**Q is correct:** the 500 for 60 is the signal that 03 loaded; the one for 580 is the calculation 580 − 80. To tell them apart you have to look at the PC after 02.

## Plant nursery

| PC | Instruction | With 14 | With 12 |
| --- | --- | --- | --- |
| 00 | `INP` | 14 | 12 |
| 01 | `SUB 20` | 8 | 6 |
| 02 | `BRP 01` | 8, taken | 6, taken |
| 01 | `SUB 20` | 2 | 0 |
| 02 | `BRP 01` | 2, taken | 0, taken |
| 01 | `SUB 20` | −4 | −6 |
| 02 | `BRP 01` | −4, not taken | −6, not taken |
| 03 | `ADD 20` | 2 | 0 |
| 04 | `OUT` | 2 goes out | 0 goes out |
| 05 | `HLT` | 2 | 0 |

**K is false.** 0 goes out, but the rounds do not end there: with 0 `BRP` is taken, one more subtraction is done and −6 is left. Only then is it not taken. I would sign: “0 goes out. The rounds end with the first negative number, −6, and line 03 gives back the 6.”

**M is correct:** 02 appears three times, with 8, 2 and −4. The last one is not taken.

**P is correct:** the rounds end with the first negative number. One step earlier, the number was from 0 to 5, because subtracting 6 made it negative. Line 03 adds those 6 and gets it back. It is a reason for every input and not a list of tests. The note says “in this simulator” for a reason: the description of LMC does not define what is left in the accumulator after a negative subtraction, and this program uses that number.

## Front desk

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 5 | | 5 comes in |
| 01 | `OUT` | 5 | | 5 goes out |
| 02 | `BRZ 04`, not taken | 5 | | |
| 03 | `BRA 00`, taken | 5 | | |
| 00 | `INP` | 5 | | 5 comes in |
| 01 | `OUT` | 5 | | 5 goes out |
| 02 | `BRZ 04`, not taken | 5 | | |
| 03 | `BRA 00`, taken | 5 | | |
| 00 | `INP` | 0 | | 0 comes in |
| 01 | `OUT` | 0 | | 0 goes out |
| 02 | `BRZ 04`, taken | 0 | | |
| 04 | `HLT` | 0 | | |

**N is correct:** it is what the last four rows show. The 0 goes out because `OUT` comes before the question.

**R is false.** The PC and the accumulator repeat, but not the inputs still to come: the first time a 5 and a 0 were left; the second time, only a 0. I would sign: “5, 5 and 0 go out, and it stops.” If everything repeated, including the inputs still to come, it would never stop.

## What to look at

K gets the output right and the reason wrong. O starts with something true. Checking only what goes out is not enough to review a note about the path: you have to look at which line followed each branch.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). What is left undefined after a negative subtraction also comes from there. Changes: our own programs, tables and notes.
