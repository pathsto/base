---
original: 24652741847f
---
# The report that tells only one (9 min)

**Fictional** case. A basketball club tests 12 new routines for free throws. It compares each one with the usual routine, with a separate draw and different players. Before starting, it sets the rule: a p-value of 5 out of every 100 or less counts as a finding.

The coach receives this message:

> Routine 7 improves free throws. If it changed nothing, a difference like this would come up in 4 out of every 100 draws.

The calculation behind the 4 is right. What's missing is that there were **eleven others**.

## Why it changes how you read it

Suppose no routine does anything. In a single comparison, a finding comes up in 5 out of every 100 cases. In twelve independent ones:

- 12 × 0.05 = 0.6 false findings are expected;
- none appears in 0.95 multiplied 12 times: 54 out of every 100 batches;
- at least one appears in the other **46**.

The same 4 is quite surprising if there was one test and not very surprising if there were twelve. Whoever reads the message can't tell which of the two cases they're in.

One detail: with few people, the rule “5 or less” can let through fewer than 5 out of every 100, because not every p-value is possible. That's why, in tests like this one, the 0.6 and the 46 are a ceiling. At the museum the calculation was exact.

## The same result, told in full

> We compared 12 routines with the usual one. Before measuring we decided to look at those with a p-value of 5 out of every 100 or less. One met the rule, routine 7, with 4. The other eleven gave between 11 and 92. Even if none did anything, we could expect up to 0.6 findings on average, and at least one in up to 46 out of every 100 batches. Routine 7 is a lead. We propose testing it again, on its own and with other players.

It has five facts the first one didn't give: **how many** comparisons there were, which **rule** was used and when it was set, what **the others** gave, what **chance alone** would give and what happens **now**.

It doesn't say that routine 7 is no use. That isn't known either.

## It usually happens unintentionally

Nobody had to lie. Maybe the person who wrote the message thought nobody cared about the other eleven. Or each routine was tested by a different person, and only the one who saw something wrote. That's why it's worth asking “how many did you test?” the way you'd ask for the date: as part of the report, not as an accusation.

## A single calculation can also be many

Suppose the club doesn't calculate twelve p-values. It looks at the table of shots made, sees that routine 7 stands out and calculates **only that one**. Did it avoid the problem?

No. If any of the twelve was going to meet the rule, it's almost always the one that stands out in the table. So a false finding appears almost as often as if the club had calculated all twelve. What matters isn't how many calculations were made, but **how many there were to choose from** when looking at the data.

The same happens when, after looking, you search for the day, the age or the neighborhood where the difference shows most. Every occasion on which you could have kept the result counts, even if some of the data are the same.

The way out is to use the data you've seen to choose the question and **new data** to answer it. With other players and routine 7 set in advance, there's a single comparison. Then the 5 out of every 100 means what it seems to mean again.

## Your turn to complete

**Fictional** case. A radio station compares two time slots for its show in 8 cities, with a separate draw in each. It set the rule of 5 out of every 100. It only reports that one city gave 2. Complete: “We compared ______. The rule was ______ and we set it ______. The other cities ______. If the time slot changed nothing, we'd expect ______ findings on average”. Mark which fact is missing and who you'd ask for it. Write it down before the check.

> **Source:** that each comparison adds a chance of finding something by luck, and that it's easy to make many without noticing, is in [Statistics Done Wrong, “The p value and the base rate fallacy”](https://www.statisticsdonewrong.com/p-value.html), by Alex Reinhart, in English, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, another case and the rewritten report. The cases, the calculations and the part about choosing after looking are our own.
