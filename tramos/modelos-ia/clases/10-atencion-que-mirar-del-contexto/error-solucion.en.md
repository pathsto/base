---
original: 58abfa98a53a
---
# What the calculations support

I would correct **B, E, F and I**.

**A is correct.** The scores are 1 and −1. Each point of difference doubles the power, and two points multiply it by four: 2 against 0.5.

**B is false.** A negative score gives a power that is small but positive: 0.5. The weight is 0.077 and its vector is **added**. The second number is 0.308 × 1 + 0.077 × 1 + 0.615 × (−1) = −0.231. The negative part comes from the vector of `doors`. **Smallest test:** do that calculation term by term. I would sign: “`closes` goes into the average with a small weight, 0.077”.

**C is correct.** Those two rows do not look at the third token. Its vector is not in either calculation.

**D is correct.** The scores 1 and 2 are left, with powers 2 and 4 over 6. `doors` still weighs twice as much as `luis`: taking out a token makes the other weights bigger and keeps the ratio between them.

**E is false.** The part about the weights is true: 5 × 0 + 1 × 1 = 1, and they stay at 0.5 and 0.5. But now another vector is averaged. The result goes from (1, 1) to (2.5, 1). **Smallest test:** redo only the average. I would sign: “The weights of `closes` do not change, and its result does”.

**F is false.** The scores are the same, but the same difference sets them further apart. With *e*, the weights are 0.259, 0.035 and 0.705. **Smallest test:** change the 2 in `2 ** score(...)` to 2.718 and run it. I would sign: “With another base and the same scores, the row `doors` is shared out differently”.

**G is correct.** The score goes from 1 to 2 and the weight, from 0.308 to 0.471. The power does double, but the total grows too.

**H is correct.** Only one thing was changed, and the program always chooses the most likely word, with no draw. The score of (0, −1) with `doors` is 1, the same as before, and that is why the weights do not move. The result does: it becomes (0.615, −0.846). It holds for this sentence and this replacement.

**I has no support.** The weight says that the vector of `doors` goes into the average multiplied by 0.615. It does not say what the later calculations did, which are not shown, or what would have come out with another word. **Smallest test:** change each word separately and compare the probabilities of `slowly`. I would sign: “`doors` weighs most in this average. Which one had more influence on the output is still to be tested”.

## What to look at

B confuses the sign of the score with the sign of the contribution. E looks at the weight and forgets the average. F looks at the score and forgets the base. I goes from a weight to a cause. H also talks about what had an influence, but it comes from a test: changing one thing and running it again.

The sentence and the notes are our own.
