---
original: ed8d83fd146a
---

Part 1 has results. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

## 1. The numbers

| What | Calculation | Result |
|---|---|---|
| May: expected false findings | 6 × 0.05 | **0.3** |
| May: at least one | 1 − 0.95 multiplied 6 times | **26 or 27 in 100** (26.5) |
| June: difference | 20 − 9 tents; 40% − 18% | **11 tents, 22 points** |
| June: p-value | 2 + 11 + 10 + 1 = 24 of 1000 | **2.4 in 100** |
| June: 95% interval | see below | **from 6 to 38 points** |
| July, low ground | 28 of 80 and 10 of 20 | **35% with tarp, 50% without** |
| July, high ground | 2 of 20 and 10 of 80 | **10% with tarp, 12.5% without** |
| July, all | 30 of 100 and 20 of 100 | **30% with tarp, 20% without** |

**The interval.** At the bottom, 16 + 8 = 24: one more is needed to reach 25, and it comes from those that give 6. The first one left gives **6**. At the top, those that give 40 or more are exactly 25. The last one left gives **38**.

**If you got 1.1 in 100,** you counted only the shuffles in favor of the tarp. Before starting they had written down that they would count both sides.

**If you did your own draw,** the p-value can come out between 1.2 and 4.3 in 100, counting both sides. The low end can fall between 2 and 8, and the high end between 36 and 42. We repeated the draw many times with a program to get those margins. The exact p-value, counting every possible split, is 2.7.

## 2. The four conclusions

**1. May.** Six ideas were tried. Even if none worked, 0.3 findings would be expected on average and at least one would appear in about 26 of every 100 sets. The tarp’s 4 is a **lead**: a reason to try it again, not a proof. With 20 tents per group the rule lets through a little less than 5 in 100, so 0.3 and 26 are a maximum.

> I sign it like this: “In May we tried six ideas and the tarp was the only one that met the rule. We chose it for a new trial.”

June counts for more because it was **a single comparison, chosen before seeing the data and with new tents**.

**2. The June p-value.** The calculation starts by assuming that the tarp changes nothing. It cannot say how likely it is to work.

> I sign it like this: “If the tarp changed nothing, a difference of 11 tents or more, in favor of either group, would come up in about 2 of every 100 draws. Chance alone explains it poorly.”

**3. The purchase.** The 0 is outside: the data point to the tarp being of some use. The 10 is inside: it may prevent 6 in every 100, less than they asked for, or 38. The 22 belongs to this trial.

> I sign it like this: “With 95% confidence, the tarp prevents between 6 and 38 wet tents in every 100. We do not know whether it reaches the 10 we asked for.”

There is more than one reasonable decision. Buying some and going on with draws is one. Buying all 400 is another, if they accept the risk that it achieves less than 10. What does not hold is “twice as much is already guaranteed”.

**4. July.** On each kind of ground, fewer tents with a tarp got wet. The total is reversed because **80 of the 100 tarps were on low ground**, where more tents get wet, and only 20 of the 100 tents without a tarp were there. The ground was there first, it matters for getting wet and it also influenced who used a tarp: it is better to separate. With the same mix, 100 tents on each kind of ground, 45 of 200 would get wet with a tarp (22.5%) and about 62 of 200 without one (31%).

> I sign it like this: “In July, on each kind of ground, fewer tents with a tarp got wet. The total is misleading because almost all the tarps were on low ground.”

**What July does not let you conclude.** It does not prove that the tarp works either. Each family chose. Those who used a tarp may also have pitched their tent better, and that was not recorded. The differences also come from few tents in some cells, such as 2 of 20. What counts most in favor of the tarp is June, which had a draw. To know how much it helps on each kind of ground, you would have to **draw lots for who gets it within each one**.

## 3. How to decide

- **Objective 1, achieved:** 22 points, 2.4 in 100 and from 6 to 38 (or within the margins in part 1, if you did your own draw and wrote down that you counted both sides). Your sentence starts with “if the tarp changed nothing” or something that says the same, and says how often a difference that large or larger would come up.
- **Objective 2, achieved:** you said that 0 is outside and 10 is inside, that the 22 belongs to this trial and is not guaranteed, and your decision recognizes that it might not reach 10.
- **Objective 3, achieved:** the six ideas, 0.3 and 26 or 27 in 100 are there, and you say that May left a lead and why June counts for more.
- **Objective 4, achieved:** you compared percentages within each kind of ground, said why the total is reversed (the ground was there first, it matters for getting wet and most of the tarps were on low ground) and named something July does not prove.

<!-- con-niveles
**If you did the essential version,** look only at the purchase: the difference and the interval in objective 1, without the p-value or its sentence, and objective 2 in full. Objectives 3 and 4 do not count.
-->

Writing “correlation is not causation” or “it may be chance” without a detail from the case is **not enough**.

**If any is “not yet”,** fix that part. If you needed to copy, close the solution and write it again another day, without looking.

**If you use an assistant and it tells you something else,** ask it which rows it added up and redo the sum in the table.

> **Source:** the case and the data are our own. A program drew the shuffles and the resamples, and they are the first ones that came out.
