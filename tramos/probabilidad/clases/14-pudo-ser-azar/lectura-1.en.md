---
original: 4b7453f89c66
---
# Repeating the draw (9 min)

**Fictional** case. A library wants its books returned on time. It writes two reminder messages and draws lots among 10 people: 5 get message A and 5 get B. This is what happened:

| | Returned on time | Didn't return on time | Total |
|---|---|---|---|
| Message A | 4 | 1 | 5 |
| Message B | 1 | 4 | 5 |

Is message A better, or did it happen to get the people who were going to return the book anyway?

## First, a single number to compare

We're going to look at the **difference**: how many returned the book with A minus how many with B. Here it's 4 − 1 = **3**. If it were −3, the advantage would be B's.

We can subtract counts because both groups have 5 people. With groups of different sizes you'd have to subtract percentages.

## Then, a world where the message changes nothing

Suppose the message makes no difference. Then each person would have done the same with either one. There are 5 who were going to return the book and 5 who weren't, and the only thing chance decided was **which group each one landed in**.

That draw can be repeated with cards:

1. Write “yes” on 5 cards and “no” on 5. They're the answers there were, and they don't change.
2. Shuffle them and deal 5 to A and 5 to B.
3. Calculate the difference and write it down.
4. Gather everything and start again.

With so few cards you don't need to draw: a program can write down all the ways of dealing them. There are 252, equally likely if the draw is fair.

| Difference, A minus B | −5 | −3 | −1 | 1 | 3 | 5 |
|---|---|---|---|---|---|---|
| How many deals | 1 | 25 | 100 | 100 | 25 | 1 |

## Which deals are counted

We want to know how often a difference **like this** comes up. There are two decisions to make, and it's best to make them before seeing the result:

- **At least as large.** If 3 caught our attention, 5 would have caught it more. We count both.
- **In favor of either.** The library didn't know which of the messages was going to win. A 4 to 1 for B would have made it wonder just as much. That's why −3 and −5 count too.

That's 25 + 1 + 1 + 25 = 52 deals out of 252: about **21 out of every 100**.

That number is called the **p-value**. It's how often a difference at least as large as the observed one comes up **if the message changes nothing**. In conditional probability notation:

P(difference of 3 or more, in favor of either | the message changes nothing) ≈ 0.21

The bar is read “given that”, and what's to its right is what is taken for granted.

This method is called a **permutation test**. You'll also see it called a “randomization test”.

In other words: even if the two messages were the same, one out of every five draws would give an advantage like this one. With 10 people, a 4 to 1 looks more impressive than it is as evidence.

> **Source:** the idea of shuffling the answers and dealing them again into two groups follows [§11.2 of Introduction to Modern Statistics](https://openintro-ims.netlify.app/foundations-randomization), by Mine Çetinkaya-Rundel and Johanna Hardin, in English, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary, another case and counting in both directions. The library and its numbers are our own.
