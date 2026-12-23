---
original: 6d75c670e761
---
# The report on the sixty queries

Fictional case. A library wants a model to answer yes-or-no queries. It tested two with the same 60 and saved the answers. The data is invented; the draws come from running the program in the practice with seed 16 and the cases in the order of the table. The report has **four wrong claims**.

In 38 of the 60 queries, the correct answer is “yes”.

| Queries | Both | Only 1 | Only 2 | Neither | Total |
| --- | --- | --- | --- | --- | --- |
| Opening hours, new | 14 | 3 | 4 | 3 | 24 |
| Opening hours, repeated | 7 | 5 | 0 | 0 | 12 |
| Loans, new | 9 | 3 | 5 | 4 | 21 |
| Loans, repeated | 2 | 1 | 0 | 0 | 3 |

- “Repeated” are the ones that appeared, identical after cleaning, in the text **model 1** was trained with. Model 2’s is not published and could not be checked.
- The rule, set beforehand: prefer the winner if it stops winning in 25 or fewer out of 1000 draws.

| What was drawn | 1 wins | Tie | 2 wins |
| --- | --- | --- | --- |
| All 60, 1000 draws | 707 | 72 | 221 |
| All 60, 10,000 draws | 7105 | 731 | 2164 |
| The 45 new ones, 1000 draws | 169 | 67 | 764 |

The report says:

- **J.** On the 60, model 1 gets 44 right and model 2, 41. Both beat always answering “yes”.
- **K.** Without the 15 repeated ones, model 1 goes from 44 to 29 right answers and falls behind model 2, which gets 32.
- **L.** The 15 repeated ones help model 2 as well: there it gets a higher proportion right than on the 45 new ones.
- **M.** With 10,000 draws model 1 wins 7105 times and not 707: making more draws strengthened the evidence in its favor.
- **N.** On the 60, model 1 stops winning in 293 out of 1000 draws: under the rule that was set, that is not enough to prefer it.
- **O.** Model 1 got the 15 repeated ones right. On the 45 new ones it gets 29 right, about 64%.
- **P.** On the 45 new ones model 2 wins, but it stops winning in 236 out of 1000 draws: that is not enough to prefer it either.
- **Q.** With the 60 queries there is no need to show the groups separately: the same model is ahead on opening hours and on loans.
- **R.** The 45 new ones are queries neither of the two models had seen, so there the comparison is even.

Write down your verdict for each claim before going back to the readings. For each error, show the calculation or the figure that refutes it and write a sentence you would sign. For each correct one, point out what supports it. Save your verdicts before opening the solution.

The case and the calculations are our own.
