---
original: ee2ecfbaade1
---
# What the tables show

Fictional cases. The tables come from running each program, instruction by instruction, in the Wellingborough School simulator.

## 1. Three inputs

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 40 | | 40 comes in |
| 01 | `STA 20` | 40 | 20: 40 | |
| 02 | `INP` | 15 | | 15 comes in |
| 03 | `ADD 20` | 55 | | |
| 04 | `STA 20` | 55 | 20: 55 | |
| 05 | `INP` | 30 | | 30 comes in |
| 06 | `ADD 20` | 85 | | |
| 07 | `OUT` | 85 | | 85 goes out |
| 08 | `HLT` | 85 | | |

**The owner found 55.** The program did not add wrong: the last `STA 20` is on 04, before the third input. The 85 was formed in the accumulator and went out, but nobody stored it.

**The fix:** `STA 20` on 08 and `HLT` on 09. Putting it on 07 and moving `OUT` and `HLT` down one place also works, because neither `STA` nor `OUT` changes the accumulator. In both cases 85 goes out and mailbox 20 ends at 85.

**With 30, 15 and 40**, 85 goes out and mailbox 20 is left at 45. The output adds the three inputs and the order does not matter. The mailbox holds only the first two.

It does not show that the total fits in three digits with larger sales.

## 2. Addresses that look like data

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `LDA 12` | 11 | | |
| 01 | `ADD 11` | 41 | | |
| 02 | `STA 10` | 41 | 10: 41 | |
| 03 | `SUB 12` | 30 | | |
| 04 | `OUT` | 30 | | 30 goes out |
| 05 | `LDA 10` | 41 | | |
| 06 | `OUT` | 41 | | 41 goes out |
| 07 | `HLT` | 41 | | |

Whoever wrote 12 used the address as if it were the data. Row 00 shows it: the accumulator is left at 11, which is the contents of mailbox 12.

| `DAT` that changes | First output | Second output | Why |
| --- | --- | --- | --- |
| Mailbox 10 | same | same | Line 02 erases it before anyone reads it |
| Mailbox 12 | same | changes | It is added in the first calculation and subtracted on 03 |
| Mailbox 11 | changes | changes | It is the first output and it is part of the second |

Possible tests: with 99 in 10, 30 and 41 go out; with 5 in 12, 30 and 35 go out; with 7 in 11, 7 and 18 go out. The outputs not changing with one number says nothing about the others. The reason covers that: no instruction reads 10 before line 02, and adding and subtracting the same number leaves the calculation as it was. It holds as long as the sum fits in three digits.

## 3. The swap

| PC | Instruction | Accumulator | Memory that changes |
| --- | --- | --- | --- |
| 00 | `LDA 10` | 8 | |
| 01 | `STA 11` | 8 | 11: 8 |
| 02 | `LDA 11` | 8 | |
| 03 | `STA 10` | 8 | 10: 8 |
| 04 | `HLT` | 8 | |

**The 3 is lost on row 01.** It was the only copy. The rows that follow cannot recover it.

**Doing it the other way round does not fix it.** Both mailboxes are left at 3. What changes is which number is lost.

A program that does the job:

```
00  LDA 10
01  STA 12
02  LDA 11
03  STA 10
04  LDA 12
05  STA 11
06  HLT
10  DAT 8
11  DAT 3
12  DAT 0
```

| PC | Instruction | Accumulator | Memory that changes |
| --- | --- | --- | --- |
| 00 | `LDA 10` | 8 | |
| 01 | `STA 12` | 8 | 12: 8 |
| 02 | `LDA 11` | 3 | |
| 03 | `STA 10` | 3 | 10: 3 |
| 04 | `LDA 12` | 8 | |
| 05 | `STA 11` | 8 | 11: 8 |
| 06 | `HLT` | 8 | |

Storing 11 in 12 first and going on in the other order is also valid.

| Pair | Original: 10 and 11 at the end | Corrected: 10 and 11 at the end |
| --- | --- | --- |
| 8 and 3 | 8 and 8 | 3 and 8 |
| 5 and 5 | 5 and 5 | 5 and 5 |
| 0 and 6 | 0 and 0 | 6 and 0 |

The pair 5 and 5 does not tell anything apart: swapping two equal numbers and losing one leave the same result.

## 4. Subtraction and addition

In this program, both numbers are needed until the last calculation. If the second one stays only in the accumulator, it is lost when the first one is loaded.

```
00  INP
01  STA 20
02  INP
03  STA 21
04  LDA 20
05  SUB 21
06  OUT
07  LDA 20
08  ADD 21
09  OUT
10  HLT
20  DAT 0
21  DAT 0
```

| PC | Instruction | With 9 and 4 | With *a* and *b* | Memory that changes | Out |
| --- | --- | --- | --- | --- | --- |
| 00 | `INP` | 9 | *a* | | |
| 01 | `STA 20` | 9 | *a* | 20: *a* | |
| 02 | `INP` | 4 | *b* | | |
| 03 | `STA 21` | 4 | *b* | 21: *b* | |
| 04 | `LDA 20` | 9 | *a* | | |
| 05 | `SUB 21` | 5 | *a* − *b* | | |
| 06 | `OUT` | 5 | *a* − *b* | | *a* − *b* |
| 07 | `LDA 20` | 9 | *a* | | |
| 08 | `ADD 21` | 13 | *a* + *b* | | |
| 09 | `OUT` | 13 | *a* + *b* | | *a* + *b* |
| 10 | `HLT` | 13 | *a* + *b* | | |

With 4 and 9, −5 and 13 go out. With 6 and 6, 0 and 12 go out. The table with letters holds for any pair whose results fit in three digits. Negative numbers depend on the simulator: this one shows them.

There are other correct programs. For example, after the first output you can add mailbox 21 twice, without loading again: *a* − *b* + *b* + *b* is *a* + *b*.

**Without line 07**, 5 and 9 go out. Mailbox 20 had been loaded, but 05 already changed the accumulator: it adds *b* to *a* − *b* and gets *a* again. It is not noticed if the second number is 0. With 7 and 0, both programs show 7 and 7.

## 5. One mailbox fewer

I would set a condition. The swap is well reasoned. With letters:

| PC | Accumulator | Memory that changes |
| --- | --- | --- |
| 00 | *a* | |
| 01 | *a* + *b* | |
| 02 | *a* + *b* | 10: *a* + *b* |
| 03 | *a* | |
| 04 | *a* | 11: *a* |
| 05 | *a* + *b* | |
| 06 | *b* | |
| 07 | *b* | 10: *b* |
| 08 | *b* | |

The limit is on row 02: the sum has to fit in a mailbox. The three tests add up to 11, 10 and 6, so none of them puts it in doubt. With 600 and 500 the sum is 1100, which has four digits. **In this simulator it works all the same**: it shows 1100, stores it and ends with 500 and 600. But the description of LMC does not define what happens with a sum of more than three digits, so another version may do something else.

I would sign any of these three:

- “It holds if the sum of the two numbers is 999 or less. In this simulator it also worked with 600 and 500, but that does not guarantee that it works in others.”
- “For any pair, I use the program from section 3 with mailbox 12.” It never adds: it only copies numbers that already fitted.
- “Authorized for any pair from 000 to 999, only in this simulator.” It is backed by the table with letters and a test with 999 and 999, the largest sum: it reaches 1998 and the swap works. It says nothing about other versions.

Rejecting it can also be defended, because the report promises any pair on any LMC. What does not hold up is rejecting it by saying the swap is badly done, or approving the whole sentence because of three tests with small numbers.

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That is where the point comes from that a sum of more than three digits is not defined. Changes: our own programs, tables and verdicts.
