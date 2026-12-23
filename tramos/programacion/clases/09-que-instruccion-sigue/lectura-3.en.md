---
original: 32a5b5e76c2a
---
# What makes it stop

The robot in class 5 stopped on its own: it carried out each instruction once and the strip ran out. Passing through the goal did not hold it back. The machine does not know either whether it has already shown what you wanted. It stops when it reads `HLT`, and a branch backwards can keep it from ever getting there.

## A loop with a way out

Fictional case. A sign shows a countdown.

```
00  INP
01  OUT
02  SUB 10
03  BRP 01
04  HLT
10  DAT 1
```

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 1 | | 1 comes in |
| 01 | `OUT` | 1 | | 1 goes out |
| 02 | `SUB 10` | 0 | | |
| 03 | `BRP 01`, taken | 0 | | |
| 01 | `OUT` | 0 | | 0 goes out |
| 02 | `SUB 10` | −1 | | |
| 03 | `BRP 01`, not taken | −1 | | |
| 04 | `HLT` | −1 | | |

Here you leave the loop when the branch is **not** taken. That is its **stopping condition**: that the subtraction gives a negative number.

To find out whether a program stops, ask:

- **What opens the way out?** Look for the branch that decides and which accumulator lets you leave.
- **What gets closer to the way out in each round?** Here, the number goes down by 1.
- **Can it be skipped over?** Not here: any negative number lets you leave.

## How to show that it never stops

Watching many rounds is not enough: the next one could be the last. There are two ways.

- **The situation repeats.** In the machine, the situation is the PC, the accumulator, the mailboxes the program uses and the inputs still to come. If all of that matches, so does what follows. Repeating only the accumulator is not enough.
- **The way out cannot be reached.** The numbers are always new, but a reason shows that none of them will open it.

In the simulator, use *Next* and not *Run*. When you have your proof, stop pressing and open the page again. If the machine is on `INP`, it has not stopped: it is waiting for an input.

## Decide before testing

Fictional case. Another sign goes down by 3 and has to stop after showing 0.

```
00  INP
01  OUT
02  BRZ 05
03  SUB 10
04  BRA 01
05  HLT
10  DAT 3
```

The person who wrote it tested it with 6: 6, 3 and 0 went out, and it stopped. They want to sign “it stops with any integer from 0 to 999”. Decide whether you would sign. Answer the three questions above for this program and write for which inputs you would put your signature. Keep your decision. In the check it comes back with other inputs.

## To take with you

- A branch only changes the PC. The accumulator and the mailboxes stay as they were.
- `BRZ` is taken with 0. `BRP` is taken with 0 and with positive numbers. With a negative number, in this simulator, neither is taken.
- Work out one table with the branch taken and another without taking it. Compare the PC, not only the accumulator.
- The fact that it stopped with one input does not say what happens with the others. Look for what opens the way out, what gets closer to it and whether it can be skipped over.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, our own programs, table and questions. Of the simulator, with [GPL-3.0 code](https://github.com/Wellingborough/LMC), only its use is described.
