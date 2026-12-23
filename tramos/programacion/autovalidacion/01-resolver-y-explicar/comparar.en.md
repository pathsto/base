---
original: d7ddef3bcc79
---

# For comparison · Solve and explain with the four steps

**Open it once your work is finished.** It contains the solution. Each part first says what the answer is and then how to decide whether yours is enough.

Use it to validate your work without an agent, or to review what an agent told you.

## 1. Understand and plan

- **What is being looked for:** all the different stacks that use 30 cans. A single one does not meet the request.
- **Which fact is not needed:** the weight. With cans of 400 grams or of a kilo, the stacks are the same. The window being large does not change anything either: it only says that there is no limit on rows. Naming either one is enough.
- **A plan:** try 2 rows, then 3, then 4 and so on, until not even the smallest stack fits in 30.

It also works to separate them by the top row: starting with 1, with 2, with 3 and so on, until two rows already go over.

**Objective 1 is “achieved”** if you wrote all three things and your plan says in what order you go through the possibilities. “I try several” does not say it.

## 2. Thirty cans

There are **three**:

- `9, 10, 11`
- `6, 7, 8, 9`
- `4, 5, 6, 7, 8`

**Why none are missing.** The smallest stack for each number of rows starts with 1. The others come from adding the same number of cans to each row. So what is missing to reach 30 has to be shared out equally among the rows.

| Rows | The smallest uses | Missing to reach 30 | Does it share out exactly? | Stack |
| --- | --- | --- | --- | --- |
| 2 | 1 + 2 = 3 | 27 | 27 between 2, no | |
| 3 | 6 | 24 | 8 to each | `9, 10, 11` |
| 4 | 10 | 20 | 5 to each | `6, 7, 8, 9` |
| 5 | 15 | 15 | 3 to each | `4, 5, 6, 7, 8` |
| 6 | 21 | 9 | 9 between 6, no | |
| 7 | 28 | 2 | 2 between 7, no | |
| 8 | 36 | already over | | |

With more than 8 rows, the smallest one uses even more cans. That is where you can stop.

**A trap:** ruling out four rows “because 30 cannot be divided by 4”. The rows are not equal to each other, so that calculation does not decide anything.

**Objective 2 is “achieved”** if all three are true:

- You have those three stacks and no others.
- Your reason says why there is none with 2, 6 or 7 rows. If you separated by the top row, it says what happens with each start, from 1 to 14.
- Your reason says why it is safe to stop looking.

## 3. Four rows

**The manager is not right.** 12 is even and does not work: the smallest stack, `1, 2, 3, 4`, uses 10, and the next one, `2, 3, 4, 5`, uses 14.

**10, 14, 18, 22 and so on work, four at a time. No others.**

- **Why those do.** I start with `1, 2, 3, 4`, which uses 10. If I add one can to each row, the difference between rows stays the same and I use 4 more. I can repeat this as many times as I like.
- **Why the others do not.** I take any stack of four rows. If the top row has more than one can, I take one from each row: it is still a stack and uses 4 fewer. I repeat until there is one at the top. That is always `1, 2, 3, 4`. So every stack of four rows uses 10 plus some groups of 4.

With letters it takes one calculation. If the top row has *a* cans, the total is *a* + (*a* + 1) + (*a* + 2) + (*a* + 3) = 4 × *a* + 6. With *a* from 1 up this gives 10, 14, 18… and nothing else. That calculation alone covers both parts.

**Objective 3 is “achieved”** if all three are true:

- Your rule says yes to 10, 14, 26, 30 and 50, and no to 6, 12, 16, 20 and 28.
- You explain why all the ones you name can be reached, without making a list of trials.
- You explain why there are no others. “I could not do 12” is only about 12.

## 4. The notebooks

**A is not enough.** `9, 10, 11` and `6, 7, 8, 9` leave the same thing written down: 30. Any pair of different stacks with the same total works, such as `4, 5` and `2, 3, 4`.

**B is enough.** I start from the bottom row and go up, taking away one can per row, while I add. I stop when I reach the total. Each row adds cans, so the sum reaches the total only once. There are not two places to stop, and that is why there are not two possible stacks.

For example, with a total of 30 and 9 at the bottom: 9, 17, 24, 30. The stack is `6, 7, 8, 9`.

**Objective 4 is “achieved”** if both are true:

- For A, you wrote two stacks that follow the rules and have the same total.
- For B, your reason holds for any stack. “I tried the three for 30 and it worked” is not enough.

## How to go on

- **All four objectives “achieved”:** the challenge is complete.
- **Any of them “not yet”:** fix that part and compare again. If you needed to read the solution, close it and write your reason another day, without looking. To test yourself, use 45 cans in part 2: there are five stacks, `22, 23`, `14, 15, 16`, `7, 8, 9, 10, 11`, `5, 6, 7, 8, 9, 10` and `1, 2, 3, 4, 5, 6, 7, 8, 9`.
- **If an agent told you something else,** add up the rows and go over the table in part 2. If your calculation matches this page, the agent was wrong.

> **Source:** the case, the tables and the reasons are our own.
