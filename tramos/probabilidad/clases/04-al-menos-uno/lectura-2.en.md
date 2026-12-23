---
original: 598c669d79c6
---
# First count that it never happens

Back to the **fictional** flower shop. Now it only looks at whether each delivery fails or not. On Saturdays it sends three bouquets, and each delivery fails on 20 out of every 100 mornings. On how many mornings does **at least one** fail?

Adding 20 + 20 + 20 counts too many if on some mornings two or three fail. To subtract properly you'd have to track every overlap. There's a shorter way: count the mornings when **none fails** and subtract them from the total.

## Before multiplying, count

Assume the deliveries are **independent**: knowing what happened with one or two of them doesn't change the probability of the rest. For now it's an assumption, not a fact.

Think of 1,000 mornings on which everything turns out exactly like the average.

- The first one doesn't fail on 80 out of every 100: 800 mornings are left.
- Of those 800, the second one doesn't fail either on 80 out of every 100: 640 are left.
- Of those 640, the third one doesn't fail either on 80 out of every 100: **512** are left.

With probabilities, 0.8 × 0.8 × 0.8 = 0.512. You can use the same 0.8 all three times **because** we assume they're independent. If they weren't, each step would need the probability that that delivery doesn't fail **given** that the previous ones didn't fail. That's written P(B | A) and read “probability of B given A.”

That leaves 1,000 − 512 = **488 mornings with at least one failure**, 48.8%. It's not the 60% the sum gave.

## The complement

“None fails” is the **complement** of “at least one fails”: every morning falls into one of the two, and never into both. That's why they add up to 1:

**P(at least one) = 1 − P(none)**

To find the complement, negate the whole sentence. The opposite of “at least one fails” isn't “at least one doesn't fail.” It's “none fails.”

## Checking it with a tree

The tree splits each morning in two: the delivery arrives fine or it fails. Each branch shows its probability and each box, how many of the 1,000 mornings are left.

```mermaid
flowchart LR
  accTitle: Tree of three deliveries over 1,000 mornings
  accDescr: Out of 1,000 mornings, the first delivery arrives fine on 800 and fails on 200. Splitting by the second leaves 640, 160, 160 and 40. Splitting by the third, the eight tips are 512, 128, 128, 32, 128, 32, 32 and 8. Only the first tip, 512, has no failure.
  R[1000] -->|1 fine · 0.8| B[800]
  R -->|1 fails · 0.2| F[200]
  B -->|2 fine · 0.8| BB[640]
  B -->|2 fails · 0.2| BF[160]
  F -->|2 fine · 0.8| FB[160]
  F -->|2 fails · 0.2| FF[40]
  BB -->|3 fine · 0.8| BBB[512: none]
  BB -->|3 fails · 0.2| BBF[128: one]
  BF -->|3 fine · 0.8| BFB[128: one]
  BF -->|3 fails · 0.2| BFF[32: two]
  FB -->|3 fine · 0.8| FBB[128: one]
  FB -->|3 fails · 0.2| FBF[32: two]
  FF -->|3 fine · 0.8| FFB[32: two]
  FF -->|3 fails · 0.2| FFF[8: three]
```

Group the tips by how many failures they have:

| Failures | Mornings |
|---|---|
| None | 512 |
| Exactly one | 128 + 128 + 128 = 384 |
| Exactly two | 32 + 32 + 32 = 96 |
| All three | 8 |

384 + 96 + 8 = 488. Both ways give the same result.

The most common mistake is to stop at the 384. Those are the mornings with **exactly one** failure. “At least one” also includes the ones with two and with three.

## Complete the case

Another Saturday there are only two independent deliveries, and each one fails on 30 out of every 100 mornings. None fails with probability 0.7 × 0.7 = 0.49, so at least one fails on 51 out of every 100. Adding gave 60. On your sheet, write which mornings explain the difference of 9. Check it with a tree with four tips: they have to add up to 100.

> **Source:** first computing that something doesn't happen and subtracting it from one is adapted from the section “Estimación de la probabilidad,” in [Paradoja del cumpleaños](https://es.wikipedia.org/w/index.php?title=Paradoja_del_cumplea%C3%B1os&oldid=176609898) (in Spanish), by Wikipedia contributors, version of December 5, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: deliveries instead of birthdays, counted cases and our own tree. The English edition explains the same method in “Calculating the probability,” in [Birthday problem](https://en.wikipedia.org/w/index.php?title=Birthday_problem&oldid=1380017441). Multiplication with and without independence is in Rafael A. Irizarry, [Introduction to Data Science, §§13.5.1 and 13.5.2](https://rafalab.dfci.harvard.edu/dsbook/probability.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): it's only linked.
