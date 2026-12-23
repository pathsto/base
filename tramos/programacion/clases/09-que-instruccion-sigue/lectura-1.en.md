---
original: 5c40b9bf76c0
---
# A branch changes the PC

Fictional case. A bookshop charges 8 for shipping if the purchase is less than 50. From 50 on, shipping is free. The amount comes in and the shipping cost has to go out. Two paths are needed in one program.

## Three new instructions

Until now the program counter (PC) moved forward one at a time. The machine reads the instruction, adds 1 to the PC and only then carries it out. A **branch** uses that last moment: it writes another address in the PC.

| Instruction | What it does |
| --- | --- |
| `BRA 06` | Puts 06 in the PC, always |
| `BRZ 06` | Puts 06 in the PC if the accumulator is 0. If not, it does nothing |
| `BRP 06` | Puts 06 in the PC if the accumulator is 0 or positive. If not, it does nothing |

The names come from *branch always*, *branch if zero* and *branch if positive*. `BRA` is an **unconditional** branch. The other two are **conditional**: sometimes they are taken and sometimes they are not. When a branch is not taken, the program goes on with the line below (*falling through*).

A branch does not change the accumulator or the mailboxes. It only decides which line is read next. The number that goes with it is an address, just as in `LDA 06`, but it is not used to bring a piece of data: it says where to go on reading.

## Two trips through the same sheet

```
00  INP
01  SUB 10
02  BRP 05
03  LDA 11
04  BRA 06
05  LDA 12
06  OUT
07  HLT
10  DAT 50
11  DAT 8
12  DAT 0
```

It is the usual table: the PC column holds the mailbox I read from. Next to each branch I write whether it is taken. With 30 I predict that 8 goes out.

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 30 | | 30 comes in |
| 01 | `SUB 10` | −20 | | |
| 02 | `BRP 05`, not taken | −20 | | |
| 03 | `LDA 11` | 8 | | |
| 04 | `BRA 06`, taken | 8 | | |
| 06 | `OUT` | 8 | | 8 goes out |
| 07 | `HLT` | 8 | | |

With 70 I predict that 0 goes out.

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 70 | | 70 comes in |
| 01 | `SUB 10` | 20 | | |
| 02 | `BRP 05`, taken | 20 | | |
| 05 | `LDA 12` | 0 | | |
| 06 | `OUT` | 0 | | 0 goes out |
| 07 | `HLT` | 0 | | |

The branch shows in the PC of the **next** row. After 02 comes 03 on one trip and 05 on the other. On the row of the branch, the accumulator stays as it was.

Line 04 is needed. Without that branch, with 30 the machine would also carry out 05, which erases the 8 and puts in 0. The machine does not know that that line “was for the other case”.

## In the simulator

After carrying out line 02, the PC shows 03 with input 30 and 05 with input 70. Until it stops, the simulator shows the address it is about to read. Compare that number with the PC on your next row. After `HLT` it shows 08, but it no longer reads it.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The names conditional and unconditional branch are adapted from [Salto (informática)](https://es.wikipedia.org/w/index.php?title=Salto_(inform%C3%A1tica)&oldid=117920562), by Wikipedia contributors, in Spanish, with the same license. Changes: translation, summary, our own program, tables and example.
