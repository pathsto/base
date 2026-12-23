---
original: f250a00b9bb5
---
# Compare your calculations

The calculations were redone with a program, using exact fractions. Percentages are rounded to one decimal place.

## The members of a club

1. Only pool, 54 − 18 = 36. Both, 18. Only gym, 45 − 18 = 27. Neither, 120 − 81 = 39. The region that gets counted twice is the one with the 18.
2. 54 + 45 − 18 = 81. P(pool or gym) = 81 ÷ 120 = **67.5%**. By regions, 36 + 18 + 27 = 81.
3. Exactly one: 36 + 27 = 63 members, **52.5%**. Neither: 39 members, **32.5%**. Notice that 67.5% and 32.5% add up to 100%. The complement of “at least one” is “neither,” not “exactly one.”
4. 36 + 30 = 66 members, **55%**. There's nothing to subtract: nobody pays two fees, so the two things can't happen at once.
5. The intersection is the region with the 18, the people who use both. The book subtracts that region once because the sum counted it twice.

## Nobody matches

1. It first computes the probability that nobody shares a birthday and then subtracts it from 1. It leaves out leap years and twins. The English page also leaves out selection bias and variations in birth rates. It assumes that the 365 days are equally likely.
2. Any prediction is valid. It's there to see how far it is from the calculation.
3. 12/12 × 11/12 × 10/12 × 9/12 = 0.5729: **57.3%**. Each fraction takes for granted that the previous people already took different months.
4. 1 − 0.5729 = 0.4271: **42.7%**. With four people it's still more likely that they don't match.
5. With **five**. You multiply once more, by 8/12: 0.3819 that nobody matches and 61.8% that at least two share a month.
6. Months don't have the same number of days. It's also valid that in many places more people are born in some months than in others, or that there are twins in the group.

The complement of “at least two share a month” is “everyone was born in a different month.” If you wrote “nobody was born in my month,” that's another question: it compares everyone with a single person.

## Three deliveries

1. None fails: 0.9 × 0.8 × 0.7 = 0.504, that is, 504 mornings. At least one fails on 1,000 − 504 = **496 mornings, 49.6%**.
2. The eight tips:

| 1 | 2 | 3 | Calculation | Mornings |
|---|---|---|---|---|
| fine | fine | fine | 0.9 × 0.8 × 0.7 | 504 |
| fails | fine | fine | 0.1 × 0.8 × 0.7 | 56 |
| fine | fails | fine | 0.9 × 0.2 × 0.7 | 126 |
| fine | fine | fails | 0.9 × 0.8 × 0.3 | 216 |
| fails | fails | fine | 0.1 × 0.2 × 0.7 | 14 |
| fails | fine | fails | 0.1 × 0.8 × 0.3 | 24 |
| fine | fails | fails | 0.9 × 0.2 × 0.3 | 54 |
| fails | fails | fails | 0.1 × 0.2 × 0.3 | 6 |

All eight add up to 1,000. The seven with some failure add up to 56 + 126 + 216 + 14 + 24 + 54 + 6 = **496**. It's the same as the complement.

3. Exactly one: 56 + 126 + 216 = 398. Exactly two: 14 + 24 + 54 = 92. All three: 6. If you answered 398 in item 1, you left out the 98 mornings with two or three failures.
4. Each circle adds up to its own: 100, 200 and 300.

![Diagram with three overlapping circles, one per delivery. Only in 1, 56. Only in 2, 126. Only in 3, 216. In 1 and 2, 14. In 1 and 3, 24. In 2 and 3, 54. In the center, 6. Outside the circles, 504.](img/tres-conjuntos.svg)

When you add up to 600, the regions with 14, 24 and 54 go in twice, one time too many. The region with 6 goes in three times, two too many. So 600 − 92 − 2 × 6 = **496**.

5. 1 or 2: 0.1 + 0.2 − 0.1 × 0.2 = 0.28. With 3: 0.28 + 0.3 − 0.28 × 0.3 = 0.28 + 0.3 − 0.084 = **0.496**. It's the same. Both multiplications assume independence. The second one needs 3 not to depend on what happened with the other two together.

## The same truck

1. Delivery 1: 2 + 2 + 4 + 12 = 20, 10%. Delivery 2: 6 + 2 + 20 + 12 = 40, 20%. Delivery 3: 24 + 4 + 20 + 12 = 60, 30%.
2. 1 − 130 ÷ 200 = **35%**. Adding the other seven rows, 2 + 6 + 24 + 2 + 4 + 20 + 12 = 70, and 70 ÷ 200 = **35%**. Neither of them assumes independence: the mornings are counted.
3. The calculation in part three gave 49.6%. Multiplying 0.9 × 0.8 × 0.7 doesn't describe these mornings: it predicts about 101 out of 200 without failures, and there were 130. Subtracting “none” from the total still holds.
4. Between **30% and 60%**. The lowest: every morning that 1 or 2 fails, 3 fails too. The highest: at most one fails each morning, and 10 + 20 + 30 = 60. Other stories are valid if in them the failures coincide as much as possible or never coincide. Notice that 35% falls inside.
5. In the new record, at least one fails on 35% of the mornings. The earlier 49.6% wasn't measured: it's what you'd get if the three vehicles were independent. If they were, there are now fewer mornings with some failure, but all three fail together on 12 out of 200, 6%, against 0.6%. If they weren't, there's no way to know: with 10%, 20% and 30%, it could have been anything between 30% and 60% before. To say that things improved you need the earlier record, morning by morning. And which is better depends on what costs the bakery more: several mornings with one problem or one morning without any delivery. Any answer that uses both numbers and says that the earlier ones are calculated is valid. It's also valid to answer that these data can't tell you whether things improved.
6. For example, that the truck is the **cause** of their failing together: it could also have been the weather in those weeks. It doesn't prove either that the coming mornings will be the same, or that the deliveries were truly independent before: that was an assumption.

## A case with no guiding questions

One possible version:

> I wouldn't sign the statement. “At least one gives a warning” is the opposite of “neither gives a warning.” In the tests, neither gave a warning in 35 out of 500 openings, 7%. So at least one gave a warning in 465 out of 500, **93%**, and not in 99%.
>
> The seller multiplied 0.1 × 0.1. That assumes the sensors fail independently. If that were so, we'd expect both to fail in about 5 openings out of 500, and it was 35. They're connected to the same control panel and that could explain it, but the tests don't prove it.
>
> Check: at least one failed in 50 + 50 − 35 = 65 openings. Both gave a warning in 500 − 65 = 435. Only one gave a warning in 15 + 15 = 30. And 435 + 30 = 465.
>
> The 93% comes from these tests. It assumes that everyday openings are like the ones in the test.

What can't be missing: the 93% or the 465 out of 500, that it comes from the 35 counted, and that multiplying needs independence. The check can be a different one.

If you got 87%, you computed that **both** give a warning: 435 out of 500. If you got 13%, you computed that at least one **fails**. Both calculations are right, but they answer another question.

> **Source:** our own solution. The method in part two is adapted from [Paradoja del cumpleaños](https://es.wikipedia.org/w/index.php?title=Paradoja_del_cumplea%C3%B1os&oldid=176609898) (in Spanish), by Wikipedia contributors, version of December 5, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
