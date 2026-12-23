---
original: bf310fbf9216
---
# How to review the five sheets

Fictional cases. In the first four parts, each pair gives the 3s first and then the 7s. In each row you try zero, one, two and more 7s until the next one would exceed the request. The remainder has to be completable with 3s. **Zero works too.**

## 1. Another list from the counter

| Request | Remainders by increasing number of 7s | Distributions |
|---|---|---|
| 45 | 45, 38, 31, 24, 17, 10, 3 | (15, 0), (8, 3), (1, 6) |
| 48 | 48, 41, 34, 27, 20, 13, 6 | (16, 0), (9, 3), (2, 6) |

Adding a 3 to each payment for 45 gives the second list complete. For 48 there is no payment with only 7s: six give 42 and seven give 49. I can remove a 3 from any payment for 48 and go back to 45. When I put it back I recover that exact payment.

A payment made only of 7s is precisely the one that cannot come from adding a 3. For 49 it exists. This assumes that the previous list was complete and that there was no other restriction.

## 2. Only mixed payments are accepted

| Request | Mixed distribution | Setting one 3 and one 7 apart |
|---|---|---|
| 22 | (5, 1) | 12 |
| 23 | (3, 2) | 13 |
| 24 | (1, 3) | 14 |

From each start I add 3s. The three neighbors become 25, 26 and 27, and so on, without losing either of the two values. For 53 I start at 23 and add ten 3s: (13, 2), because 39 + 14 = 53. I did not claim it is the only mixed payment.

Another proof: to each payment from 12 on I add one 3 and one 7. That gives me a mixed one for every amount from 22 on. If 21 had a mixed one, removing those pieces would leave 11. With zero or one 7, 11 or 4 are left, which do not allow 3s; two 7s go over. The payments for 21 are (7, 0) and (0, 3). I reject the extension, not the ordinary payment.

## 3. Two ways of preparing a request

For 42 the remainders are 42, 35, 28, 21, 14, 7 and 0. The difference is in the last row:

| Payment for 42 | Require mixing before adding | Add and then require mixing |
|---|---|---|
| (14, 0) | Ruled out | (15, 0), ruled out |
| (7, 3) | (8, 3) | (8, 3) |
| (0, 6) | Ruled out | (1, 6) |

The second clerk hands over both mixed payments for 45. The first hands over a correct one, but not both. Only a payment made exclusively of 7s goes from not mixed to mixed when a 3 is added.

From 45 to 48 both hand over (9, 3) and (2, 6). The only payment for 45 that is not mixed uses only 3s and still has no 7s. That the clerks agree this time does not make their plans interchangeable.

## 4. Exactly seven pieces

| 3s | 7s | Cents |
|---|---|---|
| 7 | 0 | 21 |
| 6 | 1 | 25 |
| 5 | 2 | 29 |
| 4 | 3 | 33 |
| 3 | 4 | 37 |
| 2 | 5 | 41 |
| 1 | 6 | 45 |
| 0 | 7 | 49 |

The totals go from 21 to 49 in steps of four, so the interval is not filled. Each number of 7s from zero to seven forces a single way of completing. The total 45 allows (1, 6), but the envelope that was sent could also have been (8, 3) or (15, 0) if nobody checked the requirement. To certify the shipment I would keep the mark “exactly seven: yes or no,” checked when putting it together. It does not let you recover any other number of pieces.

Adding a 3 to (1, 6) keeps the original pieces and gives 48, but now there are eight. The table rules out 48 with seven. Swapping the only 3 for a 7 keeps the number of pieces and gives 49. The swap requires a 3 to be left; with (0, 7) I can no longer repeat it.

## 5. The staircase

Our own fictional case. **The count for 20 is correct. The promise for every destination from 2 on is false.**

| Jumps of 5 | Steps left to reach 20 | Jumps of 2 |
|---|---|---|
| 0 | 20 | 10 |
| 1 | 15 | Cannot be completed |
| 2 | 10 | 5 |
| 3 | 5 | Cannot be completed |
| 4 | 0 | 0 |

Five jumps of 5 already go past 20. In each row the remainder fixes the number of jumps of 2, if there is one. I counted three ways, without telling orders apart. If the order mattered, for example, starting with a jump of 5 or with one of 2 in the mixed row would give different climbs.

Step 2 can be reached, but step 3 cannot: a jump of 2 leaves one step pending, and both another jump of 2 and one of 5 go past it. That is enough to reject the promise, not to rule out every larger destination.

**From 4 on, every step can be reached.** Step 4 is reached with two jumps of 2; step 5, with one of 5. Adding a jump of 2 to each climb gives 6 and 7, then 8 and 9, and so on for each following pair without gaps. This guarantees a climb for every destination from 4 on, not how many there are for each.

Adapted from [Manes ©2018, Problem Bank 15](https://pressbooks.oer.hawaii.edu/mathforelementaryteachers/chapter/problem-bank/), [Abelson and G. J. Sussman with J. Sussman, Counting change; version by Henz and Wrigstad with J. Sussman](https://sicp.sourceacademy.org/chapters/1.2.2.html#h1) and [Levin ©2013–2019, §2.5](https://discrete.openmathbooks.org/dmoi3/sec_seq-induction.html). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Our own tables and proofs. The staircase is our own case.
