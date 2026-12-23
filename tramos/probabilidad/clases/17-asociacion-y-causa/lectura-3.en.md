---
original: 71141d2c837f
---
# The worst improve on their own (10 min)

**Fictional** case. In a basketball league, the coach calls in the players with the lowest scores in the first round and gives them a talk. In the second, almost all of them improve. Was it the talk?

## A world without any cause

Let's build a dice league, where nobody gives talks. The average of all the players is 7. We look only at the ones who scored **4 or less** in the first round: they average 3.3. What do we expect from them in the second?

| How the score is made | First round | Second, on average |
|---|---|---|
| All luck: two new dice each time | 3.3 | **7** |
| Half and half: one die that stays fixed, which is her skill, and another rolled again each time | 3.3 | **5.2** |
| All skill: two dice that stay fixed | 3.3 | **3.3** |

In the first two rows they improve, and nobody did anything. In the middle one, a player who scores 4 or less usually has little skill **and** had a bad day. The skill stays. The bad day, as a rule, isn't repeated.

That's **regression to the mean**: those chosen for an extreme result usually end up closer to the average the next time. It happens if there was some luck in that result, and it happens more the more that luck weighed. The best ones go the opposite way.

It's a tendency of the group. One particular player can score 3 again.

## How to tell it apart from the talk

Comparing “before” and “after” doesn't work, because the improvement was expected anyway. You need a group that also came out very low and did **not** get the talk. If you draw lots among the worst to decide who gets it, both groups rise for the same reason. Whatever the group with the talk rises **beyond** that is what can be credited to it, with the doubt that chance leaves.

## What a random draw fixes

| Problem | What the draw does |
|---|---|
| A confounder, known or not | It spreads it without looking at who gets it. The groups end up similar **on average**; in one particular draw they can differ. |
| Reverse causation | It cuts it: the result can't have decided who went to each group. |
| Regression to the mean | It doesn't prevent it. It makes it apply to both groups. |

## What it doesn't fix

- **Chance.** With small groups, one can come out better by coincidence. That's why the difference is reported with its p-value (how often chance alone would give a difference at least as large) or with an interval, which says between which values the real difference may be.
- **What happens afterwards.** If many people drop out of one group and few out of the other, the ones who remain are no longer the groups that were drawn.
- **Who it represents.** Drawing lots among volunteers says what happened to them. It doesn't say it's the same for everyone else.

And there are things that can't or shouldn't be decided by a draw, such as exposing someone to harm. There, you work with what was observed: you look for similar cases, you look at what came first and you say which explanations are still standing.

## To decide

**Fictional** case. A city puts speed bumps on the 15 streets with the most noise complaints of the year. The following year, complaints go down on 11 of the 15. Think about which two explanations fit that fact and which comparison tells them apart. Then go on to the check.

## To take with you

- If each side received a different share of hard cases, the total can contradict the groups. Compare with the same mix.
- It's best to split by something that was already there, matters for the result and may have ended up spread differently on each side. If it came afterwards and was moved by what you're comparing, splitting by it misleads.
- Those chosen for an extreme result usually move closer to the average, if there was some luck. Compare them with others who are just as extreme.
- A random draw cuts reverse causation and spreads what was already there. It doesn't erase chance, it doesn't keep people from dropping out and it doesn't say who the data represent.

> **Source:** the idea of building a score from skill and luck is adapted from [“Regression toward the mean”](https://en.wikipedia.org/w/index.php?title=Regression_toward_the_mean&oldid=1368360447), by Wikipedia contributors, version of August 8, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: dice instead of exams, and our own table. What a random draw lets you conclude is adapted from [Introduction to Modern Statistics, §§2.2 and 2.3](https://openintro-ims.netlify.app/data-design), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary and other examples. The cases are our own; the averages come from counting the 36 combinations of two dice.
