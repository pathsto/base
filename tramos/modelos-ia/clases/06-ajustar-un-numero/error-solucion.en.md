---
original: 4cfaef9ec1b2
---
# What each note said

Fictional case. I would correct **B, D and E**.

**A is correct.** 2.054 → 1.248 → 1.000. From 0.5, the neighbors are 0.3, which gives 1.004, and 0.7, which gives 1.248. Neither goes below 1.000.

**B is false.** The table gives 1.004 at 0.3 and 1.000 at 0.5. The valley is not symmetrical: it rises faster towards 0 than towards 1, because the bottom is closer to 0. The shortest test is reading those two columns. I would sign: “They are at the same distance from 0.4 and 0.5 gives a bit less”. That is why the place with the least surprise among the ones tried is not always the one closest to the proportion.

**C is correct.** 0.979 and 0.978 are greater than 0.971. As there is only one valley, the bottom is between 0.35 and 0.45. C does not say that it is exactly at 0.4: that is known from the count of 2 out of 5.

**D is false.** 0.971 is the bottom of the valley for this row. There are cases of both kinds, and no p gives little surprise to both at once: what lowers one raises the other. The shortest test is running `adjust(0.4, 0.01, 2, 3)`: it gives `[0.4, 0]`. With a smaller step it does not move either, and since there is only one valley, there is no lower place far from there. (Rounded to three decimals, 0.39, 0.40 and 0.41 all give 0.971: the difference shows up in the fourth.) I would sign: “0.971 is the least a single number can give with these five cases. It would get close to 0 only if the same thing always came next”.

**E is false.** `going` starts as `True`, so the body runs once. In that round 0.6 and 0.2 are measured, neither improves, `best` stays equal to p and `going` becomes `False`. The shortest test is putting a `print("round")` as the first line of the body: it comes out once. I would sign: “There was one round and no moves”. Counting moves is not counting rounds: there is always one more, the one that checks that it has to stop.

**F is correct.** From 0.95, the neighbor above is 1 and is left out, and 0.90 gives more. It looks like D because it talks about getting close to an edge. Here all five cases pull the same way and the surprise does go down towards 0 as p goes up.

**G is correct.** The first neighbor is 0.9 + 0.2 = 1.1. “Near” gets 1 − 1.1, which is negative, and `math.log2` accepts neither 0 nor negative numbers.

**H is correct.** The two neighbors are compared with the best one found so far. In each round of this run at most one neighbor improves, so the order does not change which one wins.

## What to look at

The three false notes start from something true: the distance is the same, the surprise did not reach 0 and there were 0 moves. The jump is in what they conclude. Before accepting a conclusion, look for the value that would have to hold and measure it.

The data and the notes are our own.
