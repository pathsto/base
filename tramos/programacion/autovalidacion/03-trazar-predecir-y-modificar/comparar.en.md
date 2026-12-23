---
original: e7d4c2285626
---

# For comparison · Trace the machine, predict and modify a program

**Open it once your work is finished.** It contains the solution. If you got stuck in one part, read only that one.

Use it to validate your work without an agent, or to review what an agent told you.

## 1. The table with 8

| PC | Instruction | Accumulator | Memory that changes | Comes in or goes out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 8 | | 8 comes in |
| 01 | `STA 20` | 8 | 20: 8 | |
| 02 | `LDA 21` | 0 | | |
| 03 | `ADD 22` | 1 | | |
| 04 | `STA 21` | 1 | 21: 1 | |
| 05 | `LDA 20` | 8 | | |
| 06 | `SUB 23` | 2 | | |
| 07 | `STA 20` | 2 | 20: 2 | |
| 08 | `BRP 02`, jumps | 2 | | |
| 02 | `LDA 21` | 1 | | |
| 03 | `ADD 22` | 2 | | |
| 04 | `STA 21` | 2 | 21: 2 | |
| 05 | `LDA 20` | 2 | | |
| 06 | `SUB 23` | −4 | | |
| 07 | `STA 20` | −4 | 20: −4 | |
| 08 | `BRP 02`, does not jump | −4 | | |
| 09 | `LDA 21` | 2 | | |
| 10 | `OUT` | 2 | | 2 goes out |
| 11 | `HLT` | 2 | | |

**Objective 1 is “achieved”** if you have all 19 lines, in that order and with those numbers. If something does not match, stop at the first line that is different and fix it from there: the ones after it carry the same mistake.

## 2. Where it fails

**It fails with 0, 6, 12, 18, 24 and 30.** It shows one cabin too many for all of them.

| Comes in | Requested | Goes out |
| --- | --- | --- |
| 0 | 0 | 1 |
| 6 | 1 | 2 |
| 12 | 2 | 3 |
| 18 | 3 | 4 |
| 24 | 4 | 5 |
| 30 | 5 | 6 |

**Why with 6, 12 and the other multiples.** Line 08 decides it. When the last cabin fills up exactly, the accumulator reaches 08 with 0. `BRP` jumps with 0 too, so the program does another round and counts a cabin for nobody. With 6 this happens in the first round; with 30, in the fifth.

**Why with 0.** The program adds a cabin in lines 02 to 04, before asking whether anyone is left. With 0, line 06 leaves −6 and 08 does not jump, but the cabin has already been counted.

**Why not with the others.** If the last cabin does not fill up, the accumulator goes from a positive number to a negative one without ever holding 0. It stops right after counting the last one that was needed. 8 and 13 are like that.

**Objective 2 is “achieved”** if you have the six inputs and no others, you said what goes out, and your reason names line 08 and the accumulator at 0. It also has to explain the 0, which fails for a different reason. “The multiples of 6, because it is the limit” is not enough.

## 3. The modified program

**With one more line.** Before counting a cabin, it asks whether nobody is left:

```
00  INP
01  STA 20
02  BRZ 10
03  LDA 21
04  ADD 22
05  STA 21
06  LDA 20
07  SUB 23
08  STA 20
09  BRP 02
10  LDA 21
11  OUT
12  HLT
20  DAT 0
21  DAT 0
22  DAT 1
23  DAT 6
```

Line 02 is always reached with the people still to be carried in the accumulator. If there are 0, no other cabin is counted. Since the question comes before counting, it also solves the input 0.

**Another way.** It subtracts 1 at the start, so an exactly full cabin leaves a negative and not a 0:

```
00  INP
01  SUB 22
02  BRP 06
03  LDA 21
04  OUT
05  HLT
06  SUB 23
07  STA 20
08  LDA 21
09  ADD 22
10  STA 21
11  LDA 20
12  BRA 02
20  DAT 0
21  DAT 0
22  DAT 1
23  DAT 6
```

**A fix that looks good and fails:** putting the `BRZ` after subtracting, right before the `BRP`. It works with 6 and with 12, but with 0 it still shows 1.

**Test yours** on paper or in the simulator:

| Comes in | 0 | 1 | 5 | 6 | 7 | 12 | 13 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Has to go out | 0 | 1 | 1 | 1 | 2 | 2 | 3 | 5 |

**Objective 3 is “achieved”** if all eight outputs match, a single number goes out each time, the machine stops and you can say what the accumulator holds at each jump when the last cabin fills up exactly. Eight tests do not prove that it works up to 999: that is why the last condition matters.

## 4. The sign

| `people` | `wait` | `people < 6` | `wait < 10` | Comes out | The sign asks for |
| --- | --- | --- | --- | --- | --- |
| 6 | 0 | `False` | `True` | `Go` | `Go` |
| 3 | 10 | `True` | `False` | `Go` | `Go` |
| 5 | 9 | `True` | `True` | `Wait` | `Wait` |
| 0 | 15 | `True` | `False` | `Go` | `Wait` |

It fails with 0 people and 10 minutes or more: it sends an empty cabin.

**Line 3, fixed:**

```python
if people < 6 and (wait < 10 or people == 0):
```

It has to wait when the cabin is not full and, in addition, either it has waited a short time or there is nobody. These also work:

- `if people == 0 or people < 6 and wait < 10:`. Python groups the `and` first.
- `if not (people == 6 or wait >= 10 and people > 0):`. It is the condition for going, negated as a whole.

With your line 3, the program has to give this:

| `people` | `wait` | Has to come out |
| --- | --- | --- |
| 0 | 0 | `Wait` |
| 0 | 9 | `Wait` |
| 0 | 10 | `Wait` |
| 1 | 9 | `Wait` |
| 1 | 10 | `Go` |
| 5 | 9 | `Wait` |
| 5 | 10 | `Go` |
| 6 | 0 | `Go` |
| 6 | 10 | `Go` |

**Objective 4 is “achieved”** if your first table matches and your line 3 is right in all nine lines. Both sides of each edge are there: 0 and 1 people, 5 and 6, 9 and 10 minutes.

## How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your programs.
- **Any of them “not yet”:** fix it and repeat that part. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an agent told you something else,** take its input, work out the expected result from the request and follow the program on paper or in the simulator. If it matches this page, the agent was wrong.

> **Source:** the programs, the tables and the reasons are our own. The machine and its instructions are an adaptation of [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), by Wikipedia contributors. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, our own programs and tables.
