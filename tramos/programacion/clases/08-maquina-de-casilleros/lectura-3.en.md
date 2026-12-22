---
original: 7ec53f2a00c4
---
# Your table against the machine

The [LMC simulator](https://wellingborough.github.io/LMC/LMC0.3.html) by Mark Gamble, of Wellingborough School, is free and runs in the browser, with no account. It is in English. It is for checking your table, not for writing it.

- **Load.** Open the page again before each program. On row 00 write the mnemonic under *Operator* and the address under *Operand*. Leave *Label* empty. Each `DAT` goes on the row of its mailbox, with the value under *Operand*. Press *Assemble*.
- **Move forward.** Write your complete row and only then press *Next*. It carries out one instruction and takes a few seconds. With `INP` it waits: write the number in *Input* and press *Enter*.
- **Compare.** Look at ACC, the mailbox in MEMORY and *Output*. The PC already shows the following address, because the machine adds 1 to it when reading. It has to match the **next** row of your table.
- **Start again.** *Assemble* returns the PC, the accumulator and the mailboxes with `DAT` to their initial value. The old outputs stay in *Output*. Put a `DAT` in every data mailbox: without it, this simulator does not clear the mailbox, and adding an empty one shows `NaN`, which means it is not a number.

You will see 025 where you wrote `DAT 25`, and 25 if `STA` stored it. It is the same number.

If something does not match, stop at the **first** row that differs. The ones after it inherit that mistake, so correcting them one by one does not tell you what you misunderstood.

## Instructions are numbers too

After *Assemble*, there are no words in the mailboxes of the program. `ADD 10` is stored as 110: the 1 means add and the 10 is the address. `SUB 10` is 210, `STA 10` is 310 and `LDA 10` is 510. `INP` is 901, `OUT` is 902 and `HLT` is 000.

A mailbox does not say whether it holds data or an instruction. If the PC gets there, the machine reads that number as an instruction. If `ADD` gets there, it adds it.

## Decide before testing

Fictional case. Someone wrote this program to show twice 25. It asks for a number and stores it in a mailbox that looked free.

```
00  INP
01  STA 03
02  LDA 10
03  ADD 10
04  OUT
05  HLT
10  DAT 25
```

If 110 comes in, 50 goes out and nobody notices anything. Work out the table for when 902 comes in. Write down what goes out and point to the row where you read something different from what the paper says. Always use three-digit inputs: with fewer digits, this simulator does not fill in zeros and the instruction no longer has the form of the ones above.

Keep your decision. In the check the program returns with another input.

## To take with you

- One row per instruction: where it is read from, which one it is, how the accumulator is left, which mailbox changes and what comes in or goes out.
- The number that goes with the instruction is an address. What is added, subtracted or copied is the contents.
- Reading does not empty. Writing erases what was there. Before writing, ask yourself whether it is the last copy.
- Compare row by row and stop at the first difference. Reaching `HLT` does not prove that the output is the one requested.

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The idea of storing an input on top of the program itself also comes from there. Changes: translation, summary, our own program and example. For the simulator, with [GPL-3.0 code](https://github.com/Wellingborough/LMC), only its use is described.
