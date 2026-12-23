---
original: f87b48cb284e
---
# Notes on three branches

Fictional cases. The notebook has **four wrong notes**. The three programs were followed in the class simulator.

**Parking lot.** It has 80 spaces. The number of cars that arrived comes in. The number left outside goes out, or 500 if there is still room.

```
00  INP
01  SUB 20
02  BRP 04
03  LDA 21
04  OUT
05  HLT
20  DAT 80
21  DAT 500
```

**Plant nursery.** It fills trays of 6 plants. The number of plants comes in. The number left loose goes out.

```
00  INP
01  SUB 20
02  BRP 01
03  ADD 20
04  OUT
05  HLT
20  DAT 6
```

**Front desk.** It shows each number that comes in, until a 0 arrives.

```
00  INP
01  OUT
02  BRZ 04
03  BRA 00
04  HLT
```

- **J.** In the parking lot, if 80 comes in, 0 goes out. The branch on line 02 is taken and 03 is not read.
- **K.** In the plant nursery, if 12 comes in, 0 goes out. The rounds end when the accumulator reaches 0.
- **L.** In the parking lot, if 95 comes in, the simulator shows 03 in the PC after carrying out line 02.
- **M.** In the plant nursery, if 14 comes in, line 02 is carried out three times and its branch is taken twice.
- **N.** At the front desk, if the first thing to come in is 0, a 0 goes out and the machine stops without asking for another number.
- **O.** In the parking lot, if 60 comes in, the branch on line 02 is not taken and leaves 60 in the accumulator again.
- **P.** In the plant nursery, with any integer from 0 to 999, in this simulator a number from 0 to 5 goes out.
- **Q.** In the parking lot, with 60 and with 580, 500 goes out. The output alone does not say whether the branch on line 02 was taken.
- **R.** At the front desk, if 5, 5 and 0 come in, the second 5 repeats the situation and the machine never stops.

Write down your verdict on each note before working out the tables. Then work them out and check in the simulator. For each mistake, quote the row that refutes it and write a note you would sign. For each correct note, point to the row or the reason that backs it. If a check does not match your table, look for the first difference before changing the verdict. Keep your verdict before opening the solution.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own programs and notes.
