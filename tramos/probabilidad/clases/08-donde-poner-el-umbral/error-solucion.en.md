---
original: ae663ab467e0
---
# Two sentences to correct

**Sentence 4.** The 3 errors against 5 are counted correctly. What doesn't follow is that 6 is better “without looking at the costs.” Adding up errors already assumes a cost: the same one for both. Here a missed error costs 15 minutes and an unnecessary check, 2. For these twelve purchases, 3 costs 5 × 2 = 10 and 6 costs 2 × 2 + 1 × 15 = 19. Correction: “Threshold 6 has fewer errors in total than 3, but which one is best depends on what each error costs.”

**Sentence 7.** It's true that with that base rate 9 is best. The “so” is wrong. With 9, 3 of the 4 purchases with an error are missed; with 6, one, and with 3, none. Threshold 9 is the one that misses the **most**. It's best because it avoids unnecessary checks. Per 1000 purchases:

| Threshold | False positives | False negatives | Cost in minutes |
|---|---|---|---|
| 3 | 5 × 120 = 600 | 0 | 1200 |
| 6 | 2 × 120 = 240 | 1 × 10 = 10 | 480 + 150 = 630 |
| 9 | 0 | 3 × 10 = 30 | 30 × 15 = **450** |

Correction: “With that base rate 9 is best, even though it misses more billing errors, because it doesn't check any purchase unnecessarily.” Threshold 9 also wins among all the thresholds.

## Why the others are right

- **Sentence 1** applies the tie rule correctly. The alerts are 6, 7 and 9, with an error, and 6 and 8, without one: five.
- **Sentence 2** counts the ones below 6 among those with an error. There's one, the 3.
- **Sentence 3** describes the change and doesn't say which threshold is better. That's the difference from sentence 4.
- **Sentence 5** also chooses a threshold, but it does so with the costs and limits itself to the twelve purchases: 5 × 2 = 10, 2 × 2 + 15 = 19 and 3 × 15 = 45.
- **Sentence 6** spreads 40 purchases with an error over 4, and 960 without an error over 8. It assumes that scores are spread out in the supermarket as in the test.
- **Sentence 8** doesn't say the threshold is wrong: it says what's missing before trusting it.

If you accepted sentence 7 because its first half is right, read every “so” as a separate sentence: does it follow from what came before? “Best” is about the total cost, not about detecting more.
