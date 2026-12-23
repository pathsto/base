---
original: 2356d1342f1b
---
# Counting the paths (9 min)

**Fictional** case. Vera plays basketball. In practice she made 140 of her last 200 free throws: 70 out of every 100. Today she takes a set of four. How many will she make?

There isn't a single answer. It can be 0, 1, 2, 3 or 4. What can be calculated is how often each thing happens if she repeats the set many times.

## What we assume

1. **The same probability on all four shots:** 0.70. It comes from her record.
2. **Independent shots:** having made or missed one doesn't change the probability of the next.

These are assumptions, not data. In reading 3 you'll see a real case where one of them doesn't hold.

## Sixteen paths

The tree splits each shot in two: H for a hit, M for a miss. Each path, from left to right, is one possible set.

![Tree of four shots with sixteen paths. Each shot splits into H, a hit, or M, a miss. At the end of each path is the number of hits: one path ends with 4, four with 3, six with 2, four with 1 and one with 0.](img/tree-four-shots.svg)

Count the endings. There are six with exactly two hits: HHMM, HMHM, HMMH, MHHM, MHMH and MMHH. They are six different ways of reaching the same result.

## How much each path weighs

Think of 10,000 sets in which everything comes out exactly as the average, and follow HHMM. In 7,000 she makes the first. Of those, in 4,900 she makes the second too. Of those, in 1,470 she misses the third. Of those, in **441** she misses the fourth.

With probabilities, 0.7 × 0.7 × 0.3 × 0.3 = 0.0441.

HMHM has the same four numbers in a different order, so it weighs the same. All the paths with two hits weigh 441. Those with a different number of hits have a different weight.

| Hits | Paths | Sets per path | Sets out of 10,000 |
|---|---|---|---|
| 0 | 1 | 81 | 81 |
| 1 | 4 | 189 | 756 |
| 2 | 6 | 441 | 2,646 |
| 3 | 4 | 1,029 | 4,116 |
| 4 | 1 | 2,401 | 2,401 |

The last column adds up to 10,000: every set is there. So P(exactly 3 hits), the probability that she makes exactly three, is 0.4116: about 41 out of every 100 sets.

## Two things to notice

- **The heaviest path doesn't give the most frequent result.** HHHH is the path with the most sets, 2,401. But three hits can be reached by four paths, and together they add up to more.
- **If you forget to count the paths, the sum shows it.** With a single path per row, the five rows add up to 4,141 instead of 10,000.

This table, which says how much goes to each number of hits when an attempt is repeated independently and with the same probability, is called a **binomial distribution**.

> **Source:** repeating an attempt with two results, the same probability and no influence of one on another, and adding up the paths of the tree, is told in our own words from [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), §3.2, pages 96 and 97, by Charles M. Grinstead and J. Laurie Snell, version of July 4, 2006, GFDL. Link only. Vera, her numbers and the drawing are our own.
