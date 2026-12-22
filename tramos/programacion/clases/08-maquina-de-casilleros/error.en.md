---
original: 67952d836689
---
# Notes on three programs

Fictional cases. The notebook has **four wrong notes**. The three programs were followed in the class simulator.

**Hardware store.** In come 14 and then 50.

```
00  INP
01  STA 20
02  INP
03  STA 21
04  SUB 20
05  OUT
06  LDA 21
07  STA 20
08  HLT
20  DAT 0
21  DAT 0
```

**Bakery.** Nothing comes in.

```
00  LDA 10
01  ADD 11
02  STA 12
03  LDA 12
04  ADD 12
05  OUT
06  HLT
10  DAT 11
11  DAT 25
12  DAT 0
```

**Post office.** A three-digit number comes in.

```
00  INP
01  STA 04
02  LDA 10
03  ADD 11
04  ADD 11
05  OUT
06  HLT
10  DAT 100
11  DAT 40
```

- **J.** In the bakery, line 00 leaves 25 in the accumulator, because mailbox 10 holds an 11 and mailbox 11 holds a 25.
- **K.** In the hardware store 36 goes out, and at the end the accumulator also holds 36.
- **L.** In the post office, if 211 comes in, 100 goes out.
- **M.** In the hardware store, mailboxes 20 and 21 end with the same number, because line 07 stores in 20 what line 06 brought from 21.
- **N.** In the bakery, mailbox 11 ends with 25, because adding a mailbox does not change what it holds.
- **O.** In the hardware store, if 50 and then 14 come in, 36 goes out too, because the same two numbers are being subtracted.
- **P.** In the bakery, if line 03 is removed and the three that follow move up one place, the output does not change with any pair of numbers in mailboxes 10 and 11 that add up to 999 or less.
- **Q.** In the post office, if 902 comes in, 140 goes out only once, because the 902 is data and data are not carried out.
- **R.** In the hardware store, after carrying out `HLT` the simulator shows 09 in the PC, even though nobody read mailbox 09.

Write down your verdict on each note before working out the tables. Then work them out and check in the simulator. For each mistake, quote the row that refutes it and write a note you would sign. For each correct note, point to the row that backs it. Keep your verdict before opening the solution.

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own programs and notes.
