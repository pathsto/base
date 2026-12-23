---
original: 51d226198ac5
---
# The total changes (8 min)

A probability counted with cases is a part over a total. If a bag has 100 slips of paper and 30 have a mark, drawing a marked one has a probability of 30 out of 100: 30%, or 0.30. The calculation assumes that every slip has the same chance of coming out.

This class is about what happens to that total when you find something out.

## A worked case

**Fictional** case. 200 people work in an office. They answered two questions: whether they live nearby and whether they bike to work. This is a **two-way table**: each person is in just one of the four cells in the middle.

| | Bikes to work | Doesn't bike | Total |
|---|---|---|---|
| **Lives nearby** | 36 | 24 | 60 |
| **Lives far away** | 4 | 136 | 140 |
| **Total** | 40 | 160 | 200 |

You pick one person at random from the 200. How likely is it that they bike to work?

It's 40 out of 200, that is, 20 out of 100. If we call "bikes to work" A, we write **P(A) = 40/200 = 0.20**.

Now someone tells you that the person you picked lives nearby. The 140 who live far away are ruled out. You're no longer picking from 200, but from 60. Of those 60, 36 bike to work.

It's 36 out of 60, that is, 60 out of 100. If we call "lives nearby" B, we write **P(A | B) = 36/60 = 0.60**, read "the probability of A given B." It's a [conditional probability](https://en.wikipedia.org/wiki/Conditional_probability): the probability of A when you know that B holds.

The bar separates two roles:

- **On the right** goes the given fact, what you already know. It decides the total: only the cases where B holds count.
- **On the left** goes what you're asking. You count it within that total.

Nobody moved house or bought a bike. The table is the same. What changed is the group you're looking at.

## It isn't the same as "both things"

**P(A and B)** is the probability that the person bikes to work **and** lives nearby, without knowing anything beforehand. The part is 36 again, the intersection of the two groups. The total is 200.

| Question | Part | Total | Result |
|---|---|---|---|
| P(A): bikes to work | 40 | 200 | 20% |
| P(A and B): bikes to work and lives nearby | 36 | 200 | 18% |
| P(A given B): bikes to work, knowing they live nearby | 36 | 60 | 60% |

The last two have the same 36 on top and give very different results. That's why it's worth always writing the whole fraction before the percentage. An "18%" or a "60%" on its own doesn't say which total it came from.

## What this calculation assumes

- That you pick at random from those 200 people, all with the same chance.
- That each one is in just one cell and nobody was left without answering.
- That you're talking about that office. The table doesn't say how many people bike to work in another one.
- That at least one case meets the given fact. If nobody lived nearby, the total would be zero and P(A | B) couldn't be computed.

> **Source:** the definition of conditional probability is adapted from Wikipedia contributors, [Conditional probability](https://en.wikipedia.org/w/index.php?title=Conditional_probability&oldid=1384913535), version of November 10, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, explanation with counted cases and our own example. The office survey is fictional.
