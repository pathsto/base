---
original: f423c09b8193
---

<!-- con-niveles
If you did the essential version, go straight to part 4.
-->

If you got stuck in one part, read only that one. If you use an assistant, it also helps you review what it tells you.

## 1. The table with 8

| PC | Instruction | Accumulator | Memory that changes | Comes in or goes out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 8 | | 8 comes in |
| 01 | `STA 20` | 8 | 20: 8 | |
| 02 | `LDA 21` | 0 | | |
| 03 | `ADD 22` | 1 | | |
| 04 | `STA 21` | 1 | 21: 1 | |
| 05 | `LDA 20` | 8 | | |
| 06 | `SUB 23` | 3 | | |
| 07 | `STA 20` | 3 | 20: 3 | |
| 08 | `BRP 02`, jumps | 3 | | |
| 02 | `LDA 21` | 1 | | |
| 03 | `ADD 22` | 2 | | |
| 04 | `STA 21` | 2 | 21: 2 | |
| 05 | `LDA 20` | 3 | | |
| 06 | `SUB 23` | −2 | | |
| 07 | `STA 20` | −2 | 20: −2 | |
| 08 | `BRP 02`, does not jump | −2 | | |
| 09 | `LDA 21` | 2 | | |
| 10 | `OUT` | 2 | | 2 goes out |
| 11 | `HLT` | 2 | | |

**Objective 1 is “achieved”** if you have all 19 rows, in that order and with those numbers. If something does not match, stop at the first row that is different and fix it from there: the ones after it carry the same mistake.

## 2. Where it fails

**It fails with 0, 5, 10, 15, 20, 25 and 30.** It shows one cabin too many for all of them.

| Comes in | Requested | Goes out |
| --- | --- | --- |
| 0 | 0 | 1 |
| 5 | 1 | 2 |
| 10 | 2 | 3 |
| 15 | 3 | 4 |
| 20 | 4 | 5 |
| 25 | 5 | 6 |
| 30 | 6 | 7 |

**Why with 5, 10 and the other multiples.** Line 08 decides it. When the last cabin fills up exactly, the accumulator reaches 08 with 0. `BRP` jumps with 0 too, so the program does another round and counts a cabin for nobody. With 5 this happens in the first round; with 30, in the sixth.

**Why with 0.** The program adds a cabin in lines 02 to 04, before asking whether anyone is left. With 0, line 06 leaves −5 and 08 does not jump, but the cabin has already been counted.

**Why not with the others.** If the last cabin does not fill up, the accumulator goes from a positive number to a negative one without ever holding 0. With 1 to 4 it is already negative the first time. It stops right after counting the last one that was needed. 8 and 13 are like that.

**Objective 2 is “achieved”** if you have the seven inputs and no others, you said what goes out, and your reason names line 08 and the accumulator at 0. It also has to explain the 0, which fails for a different reason. “The multiples of 5, because it is the limit” is not enough.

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
23  DAT 5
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
23  DAT 5
```

**A fix that looks good and fails:** putting the `BRZ` after subtracting, right before the `BRP`. It works with 5 and with 10, but with 0 it still shows 1.

**Test yours** on paper or in the simulator:

| Comes in | 0 | 1 | 4 | 5 | 6 | 10 | 11 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Has to go out | 0 | 1 | 1 | 1 | 2 | 2 | 3 | 6 |

**Objective 3 is “achieved”** if all eight outputs match, a single number goes out each time, the machine stops, each data mailbox has its `DAT` and you can say what the accumulator holds at each jump when the last cabin fills up exactly. Eight tests do not prove that it works up to 999: that is why the last condition matters.

## 4. The sign

| `people` | `wait` | `people < 5` | `wait < 10` | Comes out | The sign asks for |
| --- | --- | --- | --- | --- | --- |
| 5 | 0 | `False` | `True` | `Go` | `Go` |
| 3 | 10 | `True` | `False` | `Go` | `Go` |
| 4 | 9 | `True` | `True` | `Wait` | `Wait` |
| 0 | 15 | `True` | `False` | `Go` | `Wait` |

It fails with 0 people and 10 minutes or more: it sends an empty cabin.

**Line 3, fixed:**

```python
if people < 5 and (wait < 10 or people == 0):
```

It has to wait when the cabin is not full and, in addition, either it has waited a short time or there is nobody. These also work:

- `if people == 0 or people < 5 and wait < 10:`. Python groups the `and` first.
- `if not (people == 5 or wait >= 10 and people > 0):`. It is the condition for going, negated as a whole.

With your line 3, the program has to give this:

| `people` | `wait` | Has to come out |
| --- | --- | --- |
| 0 | 0 | `Wait` |
| 0 | 9 | `Wait` |
| 0 | 10 | `Wait` |
| 1 | 9 | `Wait` |
| 1 | 10 | `Go` |
| 4 | 9 | `Wait` |
| 4 | 10 | `Go` |
| 5 | 0 | `Go` |
| 5 | 10 | `Go` |

**Objective 4 is “achieved”** if your first table matches and your line 3 is right in all nine rows. Both sides of each edge are there: 0 and 1 people, 4 and 5, 9 and 10 minutes.

## How to go on

- <!-- con-niveles **The objectives of your version “achieved”:** the challenge is complete. That means all four in the full version, and objective 4 in the essential one.--><!-- sin-niveles -->**All four objectives “achieved”:** the challenge is complete.<!-- /sin-niveles --> Keep your programs.
- **Any of them “not yet”:** fix it and repeat that part. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** take its input, work out the expected result from the request and follow the program on paper or in the simulator. If it matches this solution, the assistant was wrong.

> **Source:** the programs, the tables and the reasons are our own. The machine and its instructions are an adaptation of [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), by Wikipedia contributors. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, our own programs and tables.
