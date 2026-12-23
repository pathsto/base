---
original: 31b2c9def94a
---
**Help allowed:** no help on your first attempt at each part, with paper and a basic calculator. Afterwards, documentation: the two pages indicated. You don't need to create any account.

# Two ways to the same result

All the cases are **fictional**. Before each calculation, write down what number you expect. Don't erase what went wrong: cross it out and write next to it what changed. Round percentages to one decimal place. A difference in the last decimal is fine. You can stop at the end of any part and continue another day with what you kept under “To pick it up again.”

## Part one: the members of a club (25 min)

A club has 120 members. 54 use the pool, 45 use the gym and 18 use both.

1. Draw the two sets and write how many people go in each of the four regions. Mark in color the region that gets counted twice if you add 54 + 45.
2. A member is picked at random, all with the same chance. Compute P(uses the pool or the gym) with the addition rule. Check it by adding regions of the drawing.
3. Compute the probability that the person uses **exactly one** of the two and the probability that they use **neither**.
4. Each member pays a single fee. 36 pay the youth fee and 30, the retiree fee. Compute the probability that the person pays one of those two. What did you subtract? Why?
5. Read §13.5.3 of [Introduction to Data Science](https://rafalab.dfci.harvard.edu/dsbook/probability.html), by Irizarry. It's three lines long. Write which region of your drawing it refers to when it talks about the intersection. If the page doesn't open, use the formula from the first reading.

**To pick it up again:** keep the drawing with the four regions.

## Part two: nobody matches (30 min)

In “Calculating the probability,” in [Birthday problem](https://en.wikipedia.org/w/index.php?title=Birthday_problem&oldid=1380017441), start at the paragraph that begins “Another way the birthday problem can be solved” and read up to where it says that for 23 people it's about 0.507. Skip the interactive demonstration and the first calculation, which uses permutations. You can also skip the formulas with the “!” sign. If the page doesn't open, go on to item 2: it has what you need.

1. Write down what it computes first, what it subtracts afterwards, which cases it leaves out and what it assumes about the 365 days.
2. Now do it with months. There are four people and you look at the month each one was born in. Assume that the 12 months are equally likely and that one person's month doesn't depend on the other people's. Before computing, write down: do you think it's more likely that at least two share a month, or that they don't?
3. Compute the probability that all four were born in different months. The first can be from any month: 12 out of 12. The second has 11 out of 12 left. Carry on yourself and multiply.
4. Compute the probability that at least two share a month.
5. With how many people does it go over one half?
6. Name one reason why the assumption about the months isn't exact in real life.

**To pick it up again:** keep the sentence you wrote as the complement of “at least two share a month.”

## Part three: three deliveries (45 min)

A bakery makes three deliveries every morning, in three different vehicles. According to its record, delivery 1 fails on 10% of the mornings, 2 on 20% and 3 on 30%. Assume they're independent. Think of 1,000 mornings on which everything turns out like the average.

1. **Complement.** Compute on how many mornings none fails and, with that, on how many at least one fails.
2. **Tree.** Build the tree with eight tips, with the probability on each branch and the mornings at each tip. Add the tips with at least one failure and compare with item 1. If they don't match, first check that the eight tips add up to 1,000. If they do, review which tips you chose.
3. **By number.** On how many mornings does exactly one fail? Exactly two? All three?
4. **Sets.** Draw three overlapping circles, one per delivery, and place the eight tips of the tree. Mark which regions get counted twice and which one gets counted three times if you add 100 + 200 + 300. Show with numbers how you go from 600 to the result of item 1.
5. **Add and subtract in steps.** Use the addition rule for “1 or 2 fails.” Then use it again between that result and 3. Is it the same?

**To pick it up again:** keep the tree and the number from item 1. You're going to compare them.

## Part four: the same truck (35 min)

The bakery switched to a single truck for all three. For 200 mornings it wrote down which deliveries failed:

| Failed | Mornings |
|---|---|
| None | 130 |
| Only 1 | 2 |
| Only 2 | 6 |
| Only 3 | 24 |
| 1 and 2, not 3 | 2 |
| 1 and 3, not 2 | 4 |
| 2 and 3, not 1 | 20 |
| All three | 12 |

1. Check that each delivery still fails on 10%, 20% and 30% of the mornings.
2. Compute on what percentage of the mornings at least one failed, in two ways. Does either of them assume independence?
3. Compare with part three. Which step of that calculation doesn't describe these mornings? Which one still holds?
4. Without looking at the record, just with 10%, 20% and 30%: what's the lowest and what's the highest value that “at least one fails” could have? Tell a story for each extreme.
5. The manager says: “We're better off with a single truck: there are fewer mornings with some failure.” Compare also on how many mornings all three fail. What would you tell them?
6. Write one thing that this record does **not** prove.

**To pick it up again:** keep your answer to the manager.

## Part five: a case with no guiding questions (25 min)

A shop wants a warning when its back door opens. It installed two sensors connected to the same control panel. In 500 test openings, sensor 1 gave no warning in 50, sensor 2 gave no warning in 50, and in 35 neither of the two gave a warning. The case is for practicing the calculation, not for choosing an alarm.

The seller wrote: “Each sensor fails in 1 out of every 10 openings. Both failing is 1 in 100. So at least one gives a warning in 99% of the openings.”

Write an assessment of up to half a page: whether you'd sign that statement, what number you'd give, how you checked it and what it assumes. Someone who hasn't seen this class has to be able to repeat your calculation. Before opening the solution, write down which part of your assessment you're least sure about.

> **Sources:** part two adapts the method in [Paradoja del cumpleaños](https://es.wikipedia.org/w/index.php?title=Paradoja_del_cumplea%C3%B1os&oldid=176609898) (in Spanish), by Wikipedia contributors, version of December 5, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: months instead of days and small groups. The English edition, [Birthday problem](https://en.wikipedia.org/w/index.php?title=Birthday_problem&oldid=1380017441), version of October 13, 2026, has the same license and explains the same method. Irizarry's §13.5.3, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), is only linked. The club, the bakery, the shop and their numbers are our own and fictional.
