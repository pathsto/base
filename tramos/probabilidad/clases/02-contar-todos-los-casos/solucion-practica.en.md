---
original: 70a1196b5aaf
---
# Compare case by case

If your total matches but your list doesn't, look for the difference anyway: you can forget one case and repeat another, and the total still comes out right.

## 1. List, table and tree

1. There are 12 outcomes: 2 sides of the coin times 6 of the die. In the list, each side of the coin has to have six numbers. In the table, no cell can be empty. In the tree, six branches leave each coin branch. Any of the three works if you said how to check it.
2. There are 8, with H for heads and T for tails: HHH, HHT, HTH, HTT, THH, THT, TTH and TTT. Heads can repeat and order matters, because each coin is different: HHT isn't HTH. The table has two sides, one for each choice, and here there are three choices.
3. There are 10 pairs of vegetables: lettuce with tomato, pepper, onion or pickle (4), tomato with the three that follow (3), pepper with the two that follow (2) and onion with pickle (1). With 5 × 4 = 20, each pair is there twice. Sandwiches: 3 × 4 × 4 × 10 = 480. You can multiply because, whatever you choose, the same options are left for what comes next. If you'd assumed the same vegetable can go in twice, there would be 15 pairs and 720 sandwiches. That's also a possible reading of the instructions, but not the one requested here.
4. 3 breads × 4 cheese options, counting “none,” = 12 suit him. The probability is 12/480 = 1/40, or 2.5 out of every 100. It assumes that each bread, each protein and each cheese has the same chance as the others in its group, that the 10 pairs of vegetables do too, and that no choice influences another. In a real shop people don't choose at random, so that number doesn't tell you how many orders like this there will be.

## 2. Shifts and menus

| Case | Repeats? | Does order matter? | Total | How you get there |
|---|---|---|---|---|
| A | No | Yes | 20 | 5 × 4 |
| B | No | No | 10 | 20 ÷ 2, because each pair is there twice |
| C | No | No | 9 | 10 minus the pair Ema and Fede |
| D | Doesn't apply | Doesn't apply | 12 | 3 × 2 × 2 |
| E | Doesn't apply | Doesn't apply | 10 | fish 2, chicken 4 and vegetables 4 |
| F | Yes | Yes | 9 | 3 × 3 |
| G | Yes | No | 6 | 3 bags with two of the same fruit and 3 with different fruits |

- In D and E you choose one thing from each group, and the groups are different. That's why the two questions change nothing. If you answered “no and no,” that's fine too.
- **B, written out:** Ema with Fede, Gabi, Hugo or Inés; Fede with Gabi, Hugo or Inés; Gabi with Hugo or Inés; Hugo with Inés. That's 4 + 3 + 2 + 1.
- **E, written out:** the fish goes with salad and fruit, or with salad and flan. The chicken and the vegetables have four menus each.
- **G, written out:** banana and banana, apple and apple, pear and pear, banana and apple, banana and pear, apple and pear.
- **Multiplying is enough** in A, D and F. In B you have to correct what was counted twice; in C, also remove a pair; in E, count branch by branch; in G, separate the bags with two of the same fruit.
- **Whoever answered 20 in B** counted, for example, “Ema and Fede” and “Fede and Ema.” Any swapped pair works. The 20 is the answer to case A.
- **Whoever divided 9 by 2 in G** assumed that every bag appears twice. The three bags with two of the same fruit appear only once. Of the 9 cells, 3 have the same fruit twice and 6 have different fruits: 3 + 6 ÷ 2 = 6.

## 3. Thirty-six rolls

Probabilities, rounded to the nearest whole number when given out of 100:

| What happens | Cells | Probability | Expected in 36 | In the batch provided |
|---|---|---|---|---|
| The sum is 7 | 6 | 6/36, about 17 out of 100 | 6 | 7 |
| The sum is 9 or more | 4 + 3 + 2 + 1 = 10 | 10/36, about 28 out of 100 | 10 | 11 |
| Both dice show the same number | 6 | 6/36, about 17 out of 100 | 6 | 6 |
| The higher one is 6 | 11 | 11/36, about 31 out of 100 | 11 | 9 |

For “the higher one is 6,” the row for 6 has 6 cells and so does the column for 6, but cell 6-6 is in both. That's 6 + 6 − 1 = 11. If you got 12, you counted it twice.

With the list of 21 unordered pairs, doubles give 6/21, about 29 out of 100. That calculation isn't valid: pairs like “3 and 4” come from two cells and doubles from one, so the 21 don't carry the same weight. The valid one is 6/36, if the dice are fair and one doesn't influence the other.

**To pick up again.** The 8 comes from 5 cells: 2-6, 3-5, 4-4, 5-3 and 6-2. You divide by 36 because the cells carry the same weight and the 21 pairs don't.

**Your batch.** In 36 rolls with fair dice, about 98 out of every 100 batches have between 2 and 11 sums of 7, and the same goes for doubles. For “9 or more,” about 96 out of 100 have between 5 and 15. For “the higher one is 6,” about 97 out of 100 have between 6 and 17. We calculated these with a program. If one of your numbers fell outside, it isn't wrong: it happens sometimes, and more so when you look at four things at once. Check your counting and, if it's right, leave it as it came out.

Not seeing any sum of 2 isn't unusual: it happens in about 36 out of every 100 batches of this size. In the batch provided it came up twice, and the sum 8 came up 8 times, more than 7 did. That doesn't contradict the table. It tells you that 36 rolls are too few to show small differences.

To find out whether there's something odd about the die you need many more rolls. A single batch isn't enough to accuse it or to be sure that it's fair.

## 4. The boxes in the storeroom

Let's call the expired ones V1 and V2, and the good ones B1 and B2.

**Original procedure.** The two boxes are different. With order there are 4 × 3 = 12 cases.

- No expired box: B1-B2 and B2-B1. That's 2 of 12, about 17 out of 100.
- One expired box: V1-B1, V1-B2, V2-B1, V2-B2 and the same four reversed. That's 8 of 12, about 67 out of 100.
- Two expired boxes: V1-V2 and V2-V1. That's 2 of 12, about 17 out of 100.

Without order there are 6 pairs, and the numbers are 1, 4 and 1 of 6: the same probabilities. Both calculations are valid, because each pair comes from two ordered cases. Because of rounding, the three figures add up to 101.

The person in charge counted the three outcomes correctly and gave them the same weight. “One expired” comes from four pairs and “none” from just one.

**If the first box goes back.** Repeats are allowed: 4 × 4 = 16 cases. No expired box: B1-B1, B1-B2, B2-B1 and B2-B2, 4 of 16, 25 out of 100. **It goes up.** When the good box goes back, there are still two good ones among four. In the original procedure there's one good one left among three.

**A possible note.**

> All three outcomes exist, but they aren't equally likely. If we open two different boxes at random, none is expired 1 time in 6, not 1 time in 3. The calculation assumes that all four boxes have the same chance of being chosen. If the two near the door are always opened, counting doesn't help: it depends on who put them there and why.

**What can't be missing.** That the three outcomes don't carry the same weight, the number 1 in 6 (or 2 in 12) and the assumption that the choice is random. On the boxes by the door, it's also valid to say that the calculation would still work if someone had shuffled them beforehand. What isn't valid is giving the same number without saying so.

> **Source:** the first part solves activities from [Grade 7, unit 8, lesson 8](https://im.kendallhunt.com/MS/students/2/8/8/index.html), by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The solutions are our own. The other parts are our own and fictional.
