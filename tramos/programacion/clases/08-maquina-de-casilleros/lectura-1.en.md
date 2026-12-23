---
original: 170b07f9eb64
---
# One row per instruction

Fictional case. A water meter read 12 and now reads 30. A machine receives the two readings, one at a time, and has to show how much was used.

## The machine

**Little Man Computer** (LMC) is a model of a computer made for teaching. Imagine a person shut in an office who carries out instructions to the letter. It has:

- **Mailboxes**, numbered from 00 to 99. They are the memory. The model defines that each one holds a number from 000 to 999, that is, of up to three digits. A simulator may accept others.
- An **accumulator**: the board from the opening. It shows a single number. Adding and subtracting happen there.
- A **program counter** (PC): a counter that says which mailbox the next instruction has to be read from. It starts at 00.
- An **input** and an **output**, to receive and show numbers.

The program is in the mailboxes too: one instruction in 00, another in 01 and so on. These are the ones you will use.

| Instruction | What it does |
| --- | --- |
| `INP` | Puts the incoming number in the accumulator |
| `STA 10` | Copies the accumulator into mailbox 10 |
| `LDA 10` | Copies what is in mailbox 10 into the accumulator |
| `ADD 10` | Adds what is in mailbox 10 to the accumulator |
| `SUB 10` | Subtracts what is in mailbox 10 from the accumulator |
| `OUT` | Shows the accumulator at the output |
| `HLT` | Stops the machine |

`DAT` is not an order for the machine. Writing `DAT 0` on line 10 leaves a 0 in that mailbox before starting.

```mermaid
flowchart TD
  accTitle: What the machine does with each instruction
  accDescr: The machine starts with the PC at 00. It reads the mailbox the PC points to, adds 1 to the PC and asks whether it is HLT. With yes, it stops. With no, it carries out the instruction and goes back to reading the mailbox the PC points to.
  ini([Start with the PC at 00])
  s["Add 1 to the PC"]
  q{"Is it HLT?"}
  l["Read the mailbox the PC points to"]
  fin([Stop])
  e["Carry out the instruction"]
  ini --> l
  l --> s
  s --> q
  q -- yes --> fin
  q -- no --> e
  e --> l
```

## The meter program

```
00  INP
01  STA 10
02  INP
03  SUB 10
04  OUT
05  HLT
10  DAT 0
```

I write one row per instruction. The PC column holds the mailbox **I read it from**. The others, how everything is left **after** carrying it out. I predict that 18 comes out.

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 12 | | 12 comes in |
| 01 | `STA 10` | 12 | 10: 12 | |
| 02 | `INP` | 30 | | 30 comes in |
| 03 | `SUB 10` | 18 | | |
| 04 | `OUT` | 18 | | 18 goes out |
| 05 | `HLT` | 18 | | |

Look at row 02. The 30 erased the 12 from the accumulator. The calculation is possible because earlier, on 01, the 12 had been copied into mailbox 10.

In each row, at most one mailbox changes. Only `STA` writes to memory. When you carry it out, always write down the mailbox, even if it already held that same number.

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, the board, a table of seven instructions, diagram, our own program and example.
