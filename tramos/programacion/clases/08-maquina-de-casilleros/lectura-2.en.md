---
original: 3e62dad111e2
---
# The number outside and the number inside

Each mailbox has two numbers. The one outside says **which** mailbox it is and is called its **address**: it does not change. The one inside is its **contents** and can change. In `ADD 11`, the 11 is always an address. The machine does what Beto did: it goes to mailbox 11 and adds what it finds.

It is easier to notice when the contents of one mailbox look like another address.

```
00  LDA 10
01  ADD 11
02  STA 12
03  LDA 11
04  OUT
05  HLT
10  DAT 11
11  DAT 30
12  DAT 0
```

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `LDA 10` | 11 | | |
| 01 | `ADD 11` | 41 | | |
| 02 | `STA 12` | 41 | 12: 41 | |

`LDA 10` brings the 11 that is inside mailbox 10. It does not travel on to mailbox 11: it makes a single visit.

## Copying does not empty, writing erases

- Reading a mailbox with `LDA`, `ADD` or `SUB` leaves it as it was.
- `STA` copies: afterwards, the number is in the mailbox **and** in the accumulator.
- Whatever arrives in a place erases what was there. `STA` erases the previous contents of the mailbox. `LDA` and `INP` erase the accumulator. `ADD` and `SUB` replace it with the result.

A number is lost when the **last** copy of it is erased.

## Complete the reason

Work out rows 03, 04 and 05 on paper. Then complete:

- The output is ____ and not 41, because `LDA 11` ____ the accumulator.
- The 41 was not lost, because ____.
- At the end, mailbox 11 holds ____, even though it was used twice.

Now cover line 02 with your finger, as if it were not there. Does the output change? Which number would no longer be stored anywhere?

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, our own program, copying rules and example.
