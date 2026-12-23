---
original: 0477837dc4e7
---
# Twenty paintings and no effect (10 min)

**Fictional** case. A museum wants people to look at its paintings more calmly. It tests a sign with a question next to each of its 20 paintings.

It runs a separate test for each painting. It picks 6 visitors who don't take part in any other test and draws lots: 3 see the painting with the sign and 3 see it without. It measures how many seconds each one stays. This is what happened with painting 8:

| | Seconds |
|---|---|
| With the sign | 48, 61, 75 |
| Without the sign | 20, 33, 41 |

The three who stayed longest are exactly the three who saw the sign.

## One comparison

Before measuring, the museum had set a **rule**: take a sign seriously only if the three people who see it stay longer than the other three. It wasn't interested in the opposite case.

How often does that happen if the sign changes nothing? Put the 6 visitors in order, from the one who stayed the shortest time, 1, to the one who stayed the longest, 6, with no ties. The draw picks three for the sign, and there are 20 possible trios:

```
123  124  125  126  134  135  136  145  146  156
234  235  236  245  246  256  345  346  356  456
```

If the sign changes nothing, all 20 are equally likely. Only one meets the rule: 456. That's 1 in 20, or **5 out of every 100**.

That's the **p-value** of painting 8: how often a result like this one, or a more striking one, comes up *if the sign changes nothing*. We'll call a result that meets the rule a **finding**. If it comes up only because of the draw, it's a **false finding**, a kind of **false positive**.

Other tests count the differences in favor of either group, because nobody said beforehand which one mattered. Here only one side counts because the museum chose it **before** measuring. If it had chosen it on seeing the data, trio 123 would have to count too, and the p-value would be 10 out of every 100.

## Twenty comparisons

Running many tests and looking at which ones stand out brings a problem called **multiple comparisons**. To see it, suppose that none of the 20 signs does anything. Each painting still has 5 chances in 100 of giving a finding.

**How many are expected?** Imagine 1,000 museums doing the same. That's 20,000 comparisons. 5% of them give 1,000 false findings, one per museum on average:

20 × 0.05 = **1**

**In how many museums does none appear?** A painting gives no finding in 95 out of every 100 cases. For none of them to give one, that has to happen 20 times in a row. If the tests are **independent**, that is, if knowing what one gave says nothing about the others, you multiply:

0.95 × 0.95 × … (20 times) = 0.358

| False findings | Museums out of every 1,000 |
|---|---|
| None | 358 |
| One | 377 |
| Two | 189 |
| Three | 60 |
| Four or more | 16 |

Expecting 1 on average doesn't mean that 1 always comes up. In about 36 out of every 100 museums none appears, and in the other **64 at least one appears**, even if no sign does anything.

## The museum chose the 5%

It isn't a property of the paintings or of chance. It comes from the rule. If the museum also took the opposite case seriously, the three with the sign staying *less*, two trios would count: 123 and 456. That would be 10 out of every 100. You'd expect 2 false findings per museum, and in only about 12 out of every 100 would none appear.

## What each number assumes

Both numbers assume that no sign changes anything. But they don't rest on the same things.

Imagine that the museum uses **the same 6 visitors** for all 20 paintings, with a single draw. Someone who looks slowly looks slowly at everything. In the extreme case, the order of the six people is identical for every painting. Then, out of every 1,000 museums:

- in 50, the sign goes to the three slowest people, and all **20** paintings give a finding;
- in 950, none does.

The average is still 1: 50 × 20 = 1,000 findings in 1,000 museums. But now 950 end up at zero, not 358.

- **The expected 1** holds even if the comparisons are related.
- **The 36%** needs them to be independent.

> **Source:** the calculation for 20 comparisons with a 5% cutoff, and the 64% chance of finding something by chance, are in [Statistics Done Wrong, “The p value and the base rate fallacy”](https://www.statisticsdonewrong.com/p-value.html), by Alex Reinhart, in English, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: another case, counted trios, the full distribution and the case of the same visitors. The museum and its numbers are our own.
