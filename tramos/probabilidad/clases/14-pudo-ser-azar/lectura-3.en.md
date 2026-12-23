---
original: 150c5ccdaa9a
---
# More shuffles aren't more people (8 min)

**Fictional** case. A bus company draws lots to split 40 passengers between two signs, 20 and 20, asking them to board through the front door. With the first, 13 board there; with the second, 8. The difference is 5.

With 40 cards there are more than a hundred billion ways of dealing them. Instead of writing them all down, you shuffle many times and count. The result is an **approximation** of the p-value.

## How much the approximation moves around

A program calculated the exact value: 20.5 out of every 100. It also calculated between which values the approximation falls in at least 95 out of every 100 attempts:

| Shuffles per attempt | How many count | As a percentage |
|---|---|---|
| 20 | between 1 and 8 | from 5% to 40% |
| 100 | between 13 and 29 | from 13% to 29% |
| 1,000 | between 180 and 230 | from 18% to 23% |

The calculation assumes that each shuffle is fair and doesn't depend on the previous one.

With 20 shuffles, two people with the same cards can write down 5% and 40% without either of them having made a mistake. Twenty are enough to understand the method. To report a number, do many more.

And if none comes up in 20 shuffles, write “0 out of 20”. That doesn't mean it's impossible: with 1,000, several may appear.

## What a thousand shuffles don't fix

**There are still 40 passengers.** Going from 20 to 1,000 shuffles makes the p-value of *this* test firmer. It doesn't add information about the signs. For that you need more passengers.

**The shuffle imitates a draw.** If the groups were formed some other way, the p-value isn't enough to point to the sign. Suppose the first was used on a Monday morning and the second on a Sunday. A small p-value would say that such a difference is rare in a random deal. But what changed could have been the sign, the time or the type of passenger.

**Each card is someone who decides on their own.** If the 40 passengers were 10 families boarding together, shuffling person by person would break up groups that in reality stick together. You'd have to draw and shuffle whole families.

## To decide

**Fictional** case. A school puts one poster at the primary entrance and another at the secondary entrance, so that families leave their bicycles in the bike rack. The difference is large and the p-value, very small. Someone suggests using the primary poster at both doors. Think about what you know, what you don't know and what you'd do first. Then go on to the check.

## To take with you

- Shuffling the cards repeats the draw as if the poster changed nothing. That's how you see which differences chance alone produces.
- The p-value is how often a difference at least as large comes up, in favor of either, **if the poster changes nothing**. It isn't the probability that it was chance or that the poster works.
- A high value doesn't prove that the posters work equally well. There may be too few people. No cutoff, not even 5%, separates true from false on its own.
- More shuffles sharpen the number. They don't add people or replace a draw that wasn't done.

> **Source:** that shuffling assumes the observations can be exchanged, and that this fails with families, is told in our own words, based on [Statistical Thinking for the 21st Century, §9.3.5.4.1](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html), by Russell A. Poldrack, CC BY-NC 2.0. Link only. The cases and the table are our own.
