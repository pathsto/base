---
original: 764444b00e19
---
# Two questions before counting

A fictional club with four people: Ana, Beto, Caro and Dani. Two have to be chosen. In how many ways can that be done?

You can't answer yet. Two facts are missing:

1. **Can there be repeats?** Can the same person be chosen both times?
2. **Does order matter?** If I swap the choice around, is it a different answer or the same one?

There's a short test for the second: swap the two people and see whether anything changed in the situation. If Ana opens the club and Beto closes it, swapping them changes who gets up early. If Ana and Beto run a table together, swapping them changes nothing.

You need both questions when you choose more than once from the same group. In the canteen menu, the dish and the drink come from different groups: there's nothing to repeat or swap.

## The same table, different questions

This table has every pair, with the first person in the row and the second in the column. It uses only the initials.

| | A | B | C | D |
|---|---|---|---|---|
| **A** | AA | AB | AC | AD |
| **B** | BA | BB | BC | BD |
| **C** | CA | CB | CC | CD |
| **D** | DA | DB | DC | DD |

**Repeats allowed and order matters.** One person opens on Monday and one opens on Tuesday, and it can be the same person. Every cell counts: 4 × 4 = 16.

**No repeats and order matters.** On the same day, one person opens and a different one closes. The diagonal goes (AA, BB, CC and DD): 16 − 4 = 12. The tree gives the same: 4 people to open and, for each one, 3 left to close, 4 × 3 = 12.

**No repeats and order doesn't matter.** Two different people run a table together. AB and BA are the same pair, so in the 12 cells each pair is there **twice**. That leaves 12 ÷ 2 = 6: AB, AC, AD, BC, BD and CD.

If you answer 12 in the last case, you counted each pair twice. The total doesn't show it. You see it when you write out the cases and find both AB and BA.

## Complete the missing one

One combination is left: **repeats allowed and order doesn't matter**. A fictional ice cream shop has four flavors, A, B, C and D. You order a cup with two scoops. They can be the same flavor, and it doesn't matter which one is on top.

Use the same table. Mark the cells that stand for different cups and write down how many there are. Look at the diagonal: does AA appear twice too? Keep your number for the check.

> **Source:** the condition that two pairs with the same elements don't count as different is inspired by activity 8.3 of [Grade 7, unit 8, lesson 8](https://im.kendallhunt.com/MS/students/2/8/8/index.html), by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: the fictional cases, the table and the two questions are our own.
