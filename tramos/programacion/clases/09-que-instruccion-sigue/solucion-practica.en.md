---
original: cf8875d2e42b
---
# Which path each one took

Fictional cases. The results come from running each program, instruction by instruction, in the Wellingborough School simulator.

## 1. The larger of two

With 35 and 12:

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 35 | | 35 comes in |
| 01 | `STA 20` | 35 | 20: 35 | |
| 02 | `INP` | 12 | | 12 comes in |
| 03 | `STA 21` | 12 | 21: 12 | |
| 04 | `SUB 20` | −23 | | |
| 05 | `BRP 08`, not taken | −23 | | |
| 06 | `LDA 20` | 35 | | |
| 07 | `BRA 09`, taken | 35 | | |
| 09 | `OUT` | 35 | | 35 goes out |
| 10 | `HLT` | 35 | | |

With 12 and 35:

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 12 | | 12 comes in |
| 01 | `STA 20` | 12 | 20: 12 | |
| 02 | `INP` | 35 | | 35 comes in |
| 03 | `STA 21` | 35 | 21: 35 | |
| 04 | `SUB 20` | 23 | | |
| 05 | `BRP 08`, taken | 23 | | |
| 08 | `LDA 21` | 35 | | |
| 09 | `OUT` | 35 | | 35 goes out |
| 10 | `HLT` | 35 | | |

**Lines that are not read:** 08 with 35 and 12; 06 and 07 with 12 and 35. The paths separate on row 05 and it shows in the PC that follows.

**With 7 and 7** the subtraction gives 0 and `BRP` goes to 08. 7 goes out. The output does not say which path it took, because both mailboxes hold 7. The PC after row 05 does: it shows 08.

**The corrected sentence:** “`SUB 20` subtracts the two numbers and `BRP 08` looks only at the result, which is in the accumulator.” The branch does not read any data mailbox.

The tests do not show that it works for every pair: two or three do not cover them all. What covers them is the reason: if the second one is greater or equal, the subtraction gives 0 or more and the second one is loaded; if not, the first one is loaded.

## 2. Three sheets for a ticket

| Comes in | Light blue | Ochre | Lilac |
| --- | --- | --- | --- |
| 45 | taken, 1 goes out | not taken, 0 goes out | taken, 1 goes out |
| 30 | taken, 1 goes out | taken, 1 goes out | taken, 1 goes out |
| 10 | not taken, 0 goes out | not taken, 0 goes out | taken, 1 goes out |

**The light blue one does the job.** If the amount paid is 30 or more, the subtraction gives 0 or more and 1 goes out. If it is less, it gives a negative number and 0 goes out.

**The ochre one does not do the job.** It only accepts the exact payment. 45 proves it: the accumulator is 15, `BRZ` is not taken and 0 goes out. With 30 and with 10 it is not noticed.

**The lilac one does not do the job.** 1 always goes out. 10 proves it:

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 10 | | 10 comes in |
| 01 | `SUB 20` | −20 | | |
| 02 | `LDA 21` | 1 | | |
| 03 | `BRP 05`, taken | 1 | | |
| 05 | `OUT` | 1 | | 1 goes out |
| 06 | `HLT` | 1 | | |

Line 01 calculates correctly, but 02 erases the −20 before anyone asks. In this simulator, `BRP` looks at the number that is in the accumulator **when it is carried out**, not at the result of the last subtraction. With 45 and with 30 it is not noticed.

It does not show: what another version of LMC would do with the lilac sheet. The description says that a negative subtraction sets a signal and that `BRP` depends on that signal. It does not make clear whether `LDA` clears it. Asking right after the subtraction avoids the doubt.

## 3. The count that waits for a zero

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 12 | | 12 comes in |
| 01 | `BRZ 05`, not taken | 12 | | |
| 02 | `ADD 20` | 12 | | |
| 03 | `STA 20` | 12 | 20: 12 | |
| 04 | `BRA 00`, taken | 12 | | |
| 00 | `INP` | 5 | | 5 comes in |
| 01 | `BRZ 05`, not taken | 5 | | |
| 02 | `ADD 20` | 17 | | |
| 03 | `STA 20` | 17 | 20: 17 | |
| 04 | `BRA 00`, taken | 17 | | |
| 00 | `INP` | 0 | | 0 comes in |
| 01 | `BRZ 05`, taken | 0 | | |
| 05 | `LDA 20` | 17 | | |
| 06 | `OUT` | 17 | | 17 goes out |
| 07 | `HLT` | 17 | | |

**`BRZ` is carried out three times and two sales are added.** The third question is the one that opens the way out. The 0 is a signal and is not added.

**With 0 first**, 0 goes out. **With 12, −4 and 0**, 8 goes out. The −4 does not open the way out: `BRZ` is not taken with negative numbers in this simulator. It is added like any other input.

**With 5, 5 and 0** it is not the same situation. The first time, mailbox 20 holds 0 and a 5 and a 0 are still to come. The second time, it holds 5 and only the 0 is still to come. The program stops and 10 goes out.

**Whether it stops depends on whoever is writing.** The robot had all its instructions on the strip. Here nothing in the program gets closer to the way out: an input opens it. If nobody writes 0, it goes on asking for numbers and does not reach `HLT`. When it is held at `INP`, it is waiting; it has not stopped.

It does not show: that the total is correct with sales that add up to more than 999. This simulator shows them, but the model defines mailboxes of up to three digits.

## 4. Which one stops?

| Sheet | What opens the way out | What gets closer | Can it be skipped over? |
| --- | --- | --- | --- |
| 1 | an exact 0 | it goes down by 7 | yes, if the input is not a multiple of 7 |
| 2 | any negative number | it goes down by 7 | no |
| 3 | an exact 0 | nothing: the subtraction is never carried out | it does not even get closer |

| Comes in | Sheet 1 | Sheet 2 | Sheet 3 |
| --- | --- | --- | --- |
| 14 | does the job: 14, 7, 0 | does the job: 14, 7, 0 | never stops: 14, 14, 14… |
| 10 | never stops: 10, 3, −4, −11… | does the job: 10, 3 | never stops: 10, 10, 10… |
| 0 | does the job: 0 | does the job: 0 | does the job: 0 |

**Sheet 1 with 10:** the way out cannot be reached. No situation repeats, because each number is new. The reason: 10 is not a multiple of 7, and subtracting 7 does not change that. As 0 is a multiple of 7, the number is never 0. The first row that condemns it is the one that shows −4: the request said to show only numbers that are 0 or more. What makes sure that it never stops is the reason, not that row.

**Sheet 3 with 14:** the situation repeats. Comparing the first and the last of these rows is enough:

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 01 | `OUT` | 14 | | 14 goes out |
| 02 | `BRZ 05`, not taken | 14 | | |
| 03 | `BRA 01`, taken | 14 | | |
| 01 | `OUT` | 14 | | 14 goes out |

The PC and the accumulator are the same, no mailbox changed and the program does not expect any more inputs. Line 04 is written, but no path reaches it.

**With 0 alone**, the three sheets show 0 and stop. Whoever tested that way would have signed all three.

**My signatures:** sheet 2, for any integer from 0 to 999: it goes down by 7, so at some point it is negative, and the first negative number opens the way out. Sheet 1, only for multiples of 7, including 0. Sheet 3, only for 0.

It does not show: what sheet 1 would do with a number that is not a multiple of 7 in another version of LMC, where the result of a negative subtraction may not be defined. Sheet 3 does not depend on that, because it never subtracts.

## 5. The score

I would not sign the report as it stands. With 60 the branch is taken:

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 60 | | 60 comes in |
| 01 | `SUB 10` | 0 | | |
| 02 | `BRP 05`, taken | 0 | | |
| 05 | `LDA 11` | 1 | | |
| 06 | `OUT` | 1 | | 1 goes out |
| 07 | `HLT` | 1 | | |

With 40 it is not taken:

| PC | Instruction | Accumulator | Memory that changes | In or out |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 40 | | 40 comes in |
| 01 | `SUB 10` | −20 | | |
| 02 | `BRP 05`, not taken | −20 | | |
| 03 | `LDA 12` | 0 | | |
| 04 | `OUT` | 0 | | 0 goes out |
| 05 | `LDA 11` | 1 | | |
| 06 | `OUT` | 1 | | 1 goes out |
| 07 | `HLT` | 1 | | |

Two numbers go out, 0 and 1, and the request was a single one. Having shown the result does not hold the machine back: after 04 comes 05.

**What they had in common:** in the three tests the branch was taken. 60 is a good limit, but it is on the same side as 80 and 95. 59 was missing.

Any of these three can be signed, or another that says the same:

- “Rejected. With 40, 0 and 1 go out.”
- “Authorized only for scores from 60 to 100. With less than 60 two numbers go out.” The reason supports it: with 60 or more the subtraction gives 0 or more and the branch is always taken.
- “Authorized once line 04 says `BRA 06` and it is tested again with 59 and with 60.” With that branch, the 0 reaches `OUT` on 06 and 05 is not read: a single number goes out. The program as delivered is still not authorized.

Authorizing it for all of them because “the first number that goes out is correct” does not hold up: the request said a single one. Neither does rejecting it by saying that it fails at the limit: with 60 it works.

It does not show: what happens with inputs outside 0 to 100.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). What is and is not defined after a negative subtraction also comes from there. Changes: our own programs, tables and verdicts.
