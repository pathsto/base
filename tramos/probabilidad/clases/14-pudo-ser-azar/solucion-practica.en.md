---
original: 50225093f7c3
---
# To compare your calculations

## 1. The case

1. 9 − 4 = **5 people** in favor of A. In percentages, 75% against 33%: about 42 points.
2. Any prediction is good for comparing. What you can expect is below.
3. **No.** There are 13 “yes” answers. For the difference to be 0 they'd have to be split equally, and 13 is odd. That's why the differences go in steps of two: … −3, −1, 1, 3, 5…

## 2. The twenty shuffles

The differences in the program's batch are:

```
-1   1  -1  -1   1  -1   3   3  -1   3
 3   1  -1  -1   5   5  -3   5   1   3
```

There are **3 out of 20**, 15%. All three are in favor of A, and that's a coincidence: you were also looking for the ones of −5 or less.

Your number may be different. This is what a program calculated, assuming fair shuffles:

| Shuffles that count, out of 20 | Out of every 100 batches of 20 |
|---|---|
| 0 | 12 |
| 1 | 27 |
| 2 | 29 |
| 3 | 19 |
| 4 | 9 |
| 5 or more | 4 |

With 0 to 5 you're within what's common. Six is rare and can happen. With seven or more, check whether you counted the 3s or mixed too little; if everything is right, your batch is valid.

The program drew another ten batches of 20. The counts were 1, 3, 2, 0, 1, 2, 2, 1, 0 and 3.

## 3. The thousand shuffles

In the program's batch, 8 + 34 + 41 + 5 + 1 = **89 out of 1,000** count: 8.9%, about 9 out of every 100.

The **exact value** comes from counting all the deals: 269,152 out of 2,704,156, that is, 9.95%, about **10 out of every 100**. In at least 95 out of every 100 batches of 1,000, the count falls between 81 and 118. If you got less than 70 or more than 130, check the formulas: that happens in about 1 out of every 800 batches.

| | Between which values it almost always falls |
|---|---|
| 20 shuffles | from 0 to 5: from 0% to 25% |
| 1,000 shuffles | from 81 to 118: from 8.1% to 11.8% |

Compare your five repetitions with the second row. Your predictions are there too: with 1,000 shuffles, the percentage changes less from one batch to the next than with 20. They all come from the same 24 data points. What moves around is the approximation, not what the people did.

**If you got close to 50 out of 1,000**, you counted only the shuffles in favor of A. The exact value for a single side is 4.98%, half. Look at what happens if someone uses 5% as a cutoff: with one side it “passes” and with both it doesn't, and the data are the same. That's why the side is decided beforehand.

**If you got close to 12 out of 1,000**, you used “greater than 5” and left out the ones that give exactly 5.

**If B4 ended up far from 0**, the formulas in A aren't looking at the right columns: the “yes” cards go from C to O.

The spreadsheet assumes that the random numbers are fair and independent. The case assumes that the draw for the posters really took place and that each person decided on their own.

## 4. The book

- **Poldrack** scrambles which group each of 10 simulated athletes belongs to, 5 and 5, and repeats it 10,000 times. It counts a single side: the `>` sign takes the values of *t* above 8.01 and leaves out the ones below −8.01. It does so because its question was whether one group lifted **more** than the other. It compares with another measure, called *t*, instead of the difference.
- **Introduction to Modern Statistics** shuffles 150 cards into two stacks of 75 and repeats it 1,000 times. It also counts a single side: 6 of the 1,000 gave a difference of 20 points or more.

In both, the answers are kept and who is in each group is drawn again, as in your bag. What's different is that here you counted both sides, because the library hadn't said which one was going to win.

## 5. What it means

One possible answer, with the program's batch:

> With poster A, 9 out of 12 people signed up, and with B, 4 out of 12. With 1,000 shuffles, the p-value was 8.9%. If the poster changed nothing, a difference of 5 people or more, in favor of either, would come up in about 9 out of every 100 draws.

**Sentences that don't follow**, among others:

- “There's a 9% probability that it was chance.”
- “There's a 91% probability that A works better.”
- “As it's over 5%, the posters are the same.”
- “A gets twice as many people to sign up”, as if 24 people were enough to settle that number.

**What to do.** Several decisions hold up, if they say the cost:

- Use A while testing goes on. If both cost the same and A gains nothing, little is lost.
- Repeat the draw with more people before choosing, if printing is expensive or if the poster is going to stay up for years.

What doesn't hold up is saying that A was proven to be better, or that it was proven to make no difference.

## 6. The two reports

**The ice cream shop.** It can be claimed that 21 out of 30 ordered the new flavor on Saturday and 12 out of 30 on Monday, and that a random deal of those answers gives a difference like this in about 4 out of every 100 cases. It **can't** be claimed that it was the poster: there was no draw, and the days also change the customers, the time and how much people feel like ice cream. Before printing 50, it's best to draw lots for the poster, for example by person or by time slot, within the same days.

**The club.** It can be claimed that with 28 people the invitations can't be told apart. It **can't** be claimed that they work equally well: a real difference might not show with so few people. Using either one for now is fine. If it matters which is better, more people have to be included in a draw. If it doesn't matter, they can stop testing, but that's the reason and not that “they work equally well”.

**It can't be missing:** for the ice cream shop, that the groups didn't come from a draw; for the club, that a high p-value doesn't prove equality.

The smaller p-value is in the report with the worse design. If you believed the ice cream shop more because 4 is less than 5, that's the mistake this part was looking for.

> **Source:** the data in part 4 come from [Statistical Thinking for the 21st Century, §9.3.5.4](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html), by Russell A. Poldrack, CC BY-NC 4.0, link only, and from [Introduction to Modern Statistics, §11.2](https://openintro-ims.netlify.app/foundations-randomization), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The other calculations and batches come from our own programs.
