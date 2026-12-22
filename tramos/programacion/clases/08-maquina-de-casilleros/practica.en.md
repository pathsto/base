---
original: 2375b5979f5e
---
# From the row to the program

**Allowed help: documentation.** The table of instructions from the class and the simulator’s help. Rows and programs are done without help. You need paper, a pencil and the [LMC simulator](https://wellingborough.github.io/LMC/LMC0.3.html). If you cannot open it, do everything on paper and compare with the solution after saving your work. All cases are fictional.

**Before pressing *Next***, write the complete row: PC, instruction, accumulator, memory that changes and what comes in or goes out. On the first row of each program also write the final output you expect and what would make you change your mind.

**When comparing**, mark the first row that differs and write what you had understood. Do not erase your prediction. After a correction, start again with *Assemble*. Close each section with something your tests do not show.

To change a program, rewrite the instruction rows that move. Do not use the simulator’s keys for deleting or inserting a row: they also shift the `DAT` rows and change their addresses.

## 1. Three inputs (30 min)

A kiosk writes down its morning, afternoon and evening sales. The program shows the total.

```
00  INP
01  STA 20
02  INP
03  ADD 20
04  STA 20
05  INP
06  ADD 20
07  OUT
08  HLT
20  DAT 0
```

In come 40, 15 and 30, in that order. Copy the table, fill in the blanks and go on until `HLT`.

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 40 | | 40 comes in |
| 01 | `STA 20` | ____ | ____ | |
| 02 | `INP` | 15 | | ____ comes in |
| 03 | `ADD 20` | ____ | | |
| 04 | ____ | 55 | ____ | |

- Compare with the simulator, row by row.
- The owner opens mailbox 20 at the end and says the program added wrong. What number did they find and why?
- Add a single instruction so that the total is also left in mailbox 20. Say which lines move and check it.
- Predict the output and mailbox 20 of the **original** program if 30, 15 and 40 come in. Which of the two changes?

**To pick up again:** keep the table with its corrections. Open the simulator page again.

## 2. Addresses that look like data (30 min)

```
00  LDA 12
01  ADD 11
02  STA 10
03  SUB 12
04  OUT
05  LDA 10
06  OUT
07  HLT
10  DAT 12
11  DAT 30
12  DAT 11
```

- Work out the complete table. Then compare.
- Someone wrote 12 in the accumulator of the first row. Write what they mixed up and which row you would show them.
- You are going to change **only one** `DAT` to another number. Decide, without testing, which ones you can change without changing the first output and which ones without changing either of the two. Write the reason for each one.
- Check each answer with one change in the simulator. Say why that test alone is not enough for every number and which part of your reason covers what is missing.

**To pick up again:** mark the row that explains your answer about the `DAT` rows.

## 3. The swap (35 min)

Mailboxes 10 and 11 hold two numbers. The request is to swap them. You are given this:

```
00  LDA 10
01  STA 11
02  LDA 11
03  STA 10
04  HLT
10  DAT 8
11  DAT 3
```

- Work out the table and point to the exact row where a number is lost.
- A colleague suggests copying mailbox 11 into 10 first and then 10 into 11. Predict how the mailboxes are left. Does it fix the failure?
- Write a program that does the job. You can use mailbox 12. Work out its table before testing it.
- Test the original program and yours with three pairs: 8 and 3, 5 and 5, 0 and 6. Say which pair is no use for telling them apart and why.

**To pick up again:** leave the two programs and their tests together.

## 4. Subtraction and addition (40 min)

Two numbers come in, one at a time. The program has to show first **the first minus the second** and then **the sum**. Use data mailboxes from 20 on.

- Write the plan in words: which number you need to store and until when.
- Write the program and work out the table with 9 and 4. Then check with 9 and 4, with 4 and 9, and with 6 and 6.
- Repeat the table with letters: call the first number *a* and the second one *b*. Use it to say for which pairs the output is the requested one, and defend it.
- This is the end of someone else’s program. Mailbox 20 holds *a* and mailbox 21 holds *b*:

```
04  LDA 20
05  SUB 21
06  OUT
07  LDA 20
08  ADD 21
09  OUT
10  HLT
```

Someone wants to remove line 07 “because 20 was already loaded on 04” and move up the ones that follow. Predict the two outputs with 9 and 4. Find a pair of inputs with which the change would not be noticed.

**To pick up again:** keep the table with letters. Use a clean sheet for the last job.

## 5. One mailbox fewer (25 min)

A company wants to swap mailboxes 10 and 11 without using up another one. A colleague hands over this program:

```
00  LDA 10
01  ADD 11
02  STA 10
03  SUB 11
04  STA 11
05  LDA 10
06  SUB 11
07  STA 10
08  HLT
10  DAT 8
11  DAT 3
```

Their report says: “I tested it with 8 and 3, with 5 and 5, and with 0 and 6. It is approved for any pair of numbers from 000 to 999, on any LMC.”

Authorize it, reject it or set a condition. Hand over what you would sign, with your evidence and its limit.

**To pick up again:** keep the signed verdict before opening the solutions. Write down what you expect the solution to confirm or contradict.

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own programs, data, tests and jobs.
