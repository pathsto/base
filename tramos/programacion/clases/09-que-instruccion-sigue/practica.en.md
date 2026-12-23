---
original: 2cdbaa792cd2
---
# Two paths per program

**Allowed help: documentation.** The tables of instructions from this class and the previous one, and the simulator’s help. Predictions are done without help. You need paper, a pencil and the [LMC simulator](https://wellingborough.github.io/LMC/LMC0.3.html). If you cannot open it, do everything on paper and compare with the solution after saving your work. All cases are fictional.

**Before pressing *Next***, write the complete table: PC, instruction, accumulator, memory that changes and what comes in or goes out. Next to each branch write “taken” or “not taken”. On the first row also write the output you expect and what would make you change your mind.

**When comparing**, look at the PC and the accumulator after each *Next*. The PC in the simulator has to match the one on your **next** row. The `HLT` row has no next row: the comparison ends there. Stop at the first difference, write what you had understood and do not erase your prediction. Then correct the table from there and start again with *Assemble*.

Open the page again before each program. To test another input with the same one, *Assemble* is enough; *Output* keeps the old outputs. Do not change the programs: the job is to predict them and explain them. If one does not load, check that *Label* is empty and that each `DAT` is on its row. Close each section with something your tests do not show.

## 1. The larger of two (30 min)

Two numbers from 0 to 999 come in. The request is to show the larger one.

```
00  INP
01  STA 20
02  INP
03  STA 21
04  SUB 20
05  BRP 08
06  LDA 20
07  BRA 09
08  LDA 21
09  OUT
10  HLT
20  DAT 0
21  DAT 0
```

In come 35 and then 12. Copy the table, fill in the blanks and go on until `HLT`.

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 35 | | 35 comes in |
| 01 | `STA 20` | 35 | 20: 35 | |
| 02 | `INP` | 12 | | 12 comes in |
| 03 | `STA 21` | 12 | ____ | |
| 04 | `SUB 20` | ____ | | |
| 05 | `BRP 08`, ____ | ____ | | |
| ____ | ____ | ____ | | |

- Work out the table with 12 and then 35. Compare both with the simulator.
- Write which lines are not read on each trip.
- Predict which path it takes with 7 and 7. Is the output enough to know which path it took? What would you look at?
- Someone says: “`BRP 08` compares the two mailboxes.” Correct the sentence.

**To pick up again:** keep the three tables and mark on each one the row where the paths separate.

## 2. Three sheets for a ticket (30 min)

A ticket costs 30. The amount paid comes in. 1 has to go out if it is enough and 0 if it is not.

The light blue sheet:

```
00  INP
01  SUB 20
02  BRP 05
03  LDA 22
04  BRA 06
05  LDA 21
06  OUT
07  HLT
20  DAT 30
21  DAT 1
22  DAT 0
```

The ochre sheet is the same, but 02 says `BRZ 05`. The lilac sheet has the same `DAT` rows and is shorter:

```
00  INP
01  SUB 20
02  LDA 21
03  BRP 05
04  LDA 22
05  OUT
06  HLT
20  DAT 30
21  DAT 1
22  DAT 0
```

- Before testing, fill in a chart with the three sheets and the inputs 45, 30 and 10: whether the branch is taken and what goes out.
- Check the nine predictions. On three trips of your choice, one per sheet, compare the complete table.
- Say which sheets meet the request. For each one that does not, show an input that proves it and another that hides it.
- Line 01 of the lilac sheet does the correct subtraction. Explain why it is of no use.

**To pick up again:** mark the prediction that failed, if there was one. If none failed, mark the one you doubted most.

## 3. The count that waits for a zero (35 min)

A till adds up the day’s sales. Whoever is serving writes each sale and at the end writes 0 to see the total.

```
00  INP
01  BRZ 05
02  ADD 20
03  STA 20
04  BRA 00
05  LDA 20
06  OUT
07  HLT
20  DAT 0
```

- Work out the complete table with 12, 5 and 0. Compare with the simulator.
- How many times is `BRZ 05` carried out? How many sales are added? Explain the difference.
- Predict the output if the first input is 0. Then, if 12, −4 and 0 come in. Does the −4 open the way out?
- With 5, 5 and 0, the PC reads 01 and the accumulator is 5 at two moments. Is it the same situation? Write everything that changed.
- The robot stopped when its strip ran out. What does it depend on that this program stops? What happens if nobody writes a 0?

**To pick up again:** keep your answer about the two times the 5 appears. You will use it in the next section.

## 4. Which one stops? (35 min)

The request: an integer from 0 to 999 comes in, it is shown, 7 is subtracted from it and it goes on being shown while it is 0 or more. After that, the program stops. There are three sheets, all with `DAT 7` in mailbox 10.

| Line | Sheet 1 | Sheet 2 | Sheet 3 |
| --- | --- | --- | --- |
| 00 | `INP` | `INP` | `INP` |
| 01 | `OUT` | `OUT` | `OUT` |
| 02 | `BRZ 05` | `SUB 10` | `BRZ 05` |
| 03 | `SUB 10` | `BRP 01` | `BRA 01` |
| 04 | `BRA 01` | `HLT` | `SUB 10` |
| 05 | `HLT` | | `HLT` |

- For each sheet write what opens the way out, what gets closer to it in each round and whether it can be skipped over.
- Predict how each one ends with 14, with 10 and with 0: **it does the job**, **it ends without doing the job** or **it never stops**.
- Check in the simulator with *Next*. Before starting a trip that you think never stops, write which row will be enough as proof. Stop pressing there.
- For each “it never stops”, say whether a situation repeats or the way out cannot be reached. Show the rows or the reason.
- Someone tested the three sheets only with 0. What would they have signed? Say for which inputs you would sign each sheet.

**To pick up again:** leave the chart of the nine endings with its evidence.

## 5. The score (25 min)

In a contest, whoever gets 60 points or more qualifies. An integer score from 0 to 100 comes in. **A single number** has to go out: 1 if they qualify and 0 if they do not.

```
00  INP
01  SUB 10
02  BRP 05
03  LDA 12
04  OUT
05  LDA 11
06  OUT
07  HLT
10  DAT 60
11  DAT 1
12  DAT 0
```

The report says: “I tested it with 60, with 80 and with 95. 60 is right on the limit. 1 went out and it stopped all three times. It is authorized for any score from 0 to 100.”

Authorize it, reject it or set a condition. Hand over what you would sign, with one table where the branch is taken and another where it is not. Say what the three tests in the report had in common.

**To pick up again:** keep the verdict before opening the solutions. Write down what you expect the solution to confirm or contradict.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own programs, data, tests and jobs.
