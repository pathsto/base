---
original: 6301a14dbc2a
---
# What the p-value says and what it doesn't (10 min)

**Fictional** case. A gym draws lots to split 30 people who stopped going, 15 and 15, and sends them two different invitations to come back. With the first, 11 come back. With the second, 5. The difference is 6 people.

A program counted all the possible deals. If the invitation changes nothing, a difference of 6 or more, in favor of either, comes up in about **7 out of every 100**.

## Three sentences with the same 7

| Sentence | Does the calculation support it? |
|---|---|
| “If the invitations worked equally well, a difference at least this large would come up in about 7 out of every 100 draws.” | Yes. It's what was counted. |
| “There are 7 chances in 100 that the invitations work equally well, that is, that it was chance.” | No. It reverses the condition. |
| “There are 93 chances in 100 that the first invitation works better.” | No. It subtracts the previous sentence, already wrong, from 100. Besides, if they didn't work equally well, the better one could be the second. |

The second one is a frequent confusion. The calculation **starts by assuming** that the invitations work equally well. It can't say afterwards how likely that is.

## Why it can't be reversed

Take a coin out of your pocket and toss it five times. Suppose the same side comes up all five times. With a fair coin, that happens in 2 out of every 32 batches: about 6 out of every 100.

Would you say there are 94 chances in 100 that the coin is rigged? No, because hardly any pocket coin is. To answer, you need to know how common rigged coins are, and that figure wasn't part of the calculation.

The same goes for posters. To know how likely it is that one works better, you'd also have to know how often a change like that does any good.

## A high value doesn't prove they're the same

Look at two tests, also fictional, with the same percentages:

| People in each group | With the first | With the second | P-value |
|---|---|---|---|
| 10 | 6 (60%) | 4 (40%) | 66 out of every 100 |
| 100 | 60 (60%) | 40 (40%) | less than 1 out of every 100 |

In the first row, the p-value is high because there are few people: with 10 and 10, chance alone gives a difference of 2 or more in two out of every three draws. It doesn't show that the posters work equally well. It shows that this test **isn't enough to tell them apart**.

## There's no magic number

You'll read that a result “is statistically significant” if the p-value is below 5 out of every 100. It's a convention in many fields, and each one can choose another cutoff. A 4.9 and a 5.1 say almost the same, even if they fall on different sides.

Besides, “significant” doesn't mean important. The p-value doesn't say whether the difference is large or whether it's worth what it costs.

So, instead of “it passed” or “it didn't pass”, write three things: the difference, the p-value and how many people there were. Then decide according to what being wrong costs. Changing the text of one poster is cheap. Changing all the posters in a city isn't.

## Your turn to complete

**Fictional** case. A café draws lots to split 20 people between two chalkboard signs and gets a p-value of 35 out of every 100. Complete: “This test doesn't show that ______, and it doesn't show that ______ either, because ______”. Write it down before the check.

> **Source:** that the p-value is calculated assuming there's no difference, that it isn't the probability of that assumption and that it doesn't measure importance is told in our own words, based on [Statistical Thinking for the 21st Century, §9.3.7](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html), by Russell A. Poldrack, CC BY-NC 2.0. Link only. That 5% is a convention that can change with the field is in [§11.3 of Introduction to Modern Statistics](https://openintro-ims.netlify.app/foundations-randomization), by Mine Çetinkaya-Rundel and Johanna Hardin, in English, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The cases and the calculations are our own.
