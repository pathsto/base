---
original: 6fd175942f83
---
# What the rows show

Fictional cases. I would correct **J, K, O and Q**.

## Hardware store

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 14 | | 14 comes in |
| 01 | `STA 20` | 14 | 20: 14 | |
| 02 | `INP` | 50 | | 50 comes in |
| 03 | `STA 21` | 50 | 21: 50 | |
| 04 | `SUB 20` | 36 | | |
| 05 | `OUT` | 36 | | 36 goes out |
| 06 | `LDA 21` | 50 | | |
| 07 | `STA 20` | 50 | 20: 50 | |
| 08 | `HLT` | 50 | | |

**K is false.** The first half is true. The second is not: row 06 loaded 50 after the output. I would sign: “36 goes out and the accumulator ends at 50”. `OUT` copies the number and does not leave it fixed.

**M is correct:** row 07 copies into 20 what was already in 21. Both end at 50.

**O is false.** The program subtracts the first from the second. With 50 and 14, row 04 gives −36. I would sign: “−36 goes out”. In an addition the order would not matter; in a subtraction it does.

**R is correct:** the machine adds 1 to the PC when it reads. It read 08, the PC went to 09 and only then did it stop.

## Bakery

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `LDA 10` | 11 | | |
| 01 | `ADD 11` | 36 | | |
| 02 | `STA 12` | 36 | 12: 36 | |
| 03 | `LDA 12` | 36 | | |
| 04 | `ADD 12` | 72 | | |
| 05 | `OUT` | 72 | | 72 goes out |
| 06 | `HLT` | 72 | | |

**J is false.** `LDA 10` brings the contents of mailbox 10, which is 11, and stops there. The note makes a second visit nobody asked for. I would sign: “Line 00 leaves 11”.

**N is correct:** reading does not change the mailbox. Mailbox 11 does not appear in the memory column on any row.

**P is correct:** the sum fits in the mailbox, so after `STA 12` the accumulator and mailbox 12 hold the same number. Loading it again changes nothing. That is a reason for all those pairs, not a single test. With larger sums this simulator also shows the same, but another version may store another number. Removing line 06 from the hardware store would not be the same: there the accumulator holds 36 and mailbox 21 holds 50.

## Post office

Row 01 writes over line 04 before the PC gets there. The machine reads what is there at that moment, not what the paper said.

| PC | With 211 | With 902 |
| --- | --- | --- |
| 00 | 211 comes in | 902 comes in |
| 01 | 04: 211 | 04: 902 |
| 02 | accumulator 100 | accumulator 100 |
| 03 | accumulator 140 | accumulator 140 |
| 04 | `SUB 11`: 100 | `OUT`: 140 goes out |
| 05 | 100 goes out | 140 goes out |
| 06 | `HLT` | `HLT` |

**L is correct:** 211 is `SUB 11`. It adds 40 and then subtracts it.

**Q is false.** 140 goes out twice, because of rows 04 and 05. The 902 came in as data, but it was left in a mailbox the PC reaches, and there it is read as `OUT`. I would sign: “With 902, 140 goes out twice”. If the number were stored in mailbox 20, the note would be right about a single output, which would be 180.

## What to look at

The hardware store has two false notes and two correct ones; the other programs, one false note each. K mixes a true part with one that is not. Looking for the odd note is not enough: you have to go all the way to the last row.

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own programs, tables and notes.
