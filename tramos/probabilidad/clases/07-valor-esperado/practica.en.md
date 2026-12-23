---
original: 09bb1e74ccc7
---
# One warranty, thirty purchases (110 min)

**Help allowed: no help to calculate and decide.** You can use an ordinary calculator. If you need it for the English in part 1, you can use a dictionary or a translator. All the cases are **fictional**. You can take a break between parts.

**What you need:** paper, a calculator and two dice. If you have only one die, roll it twice for each purchase. If you have none, number six identical slips of paper from 1 to 6, fold them and draw one, **put it back, mix** and draw another.

## 1. A game to practice the calculation (20 min)

In Grinstead and Snell's [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), open §6.1, on page 225 of the book (233 of the PDF). Read only “Average Value”, up to table 6.1 and the calculation after it:

| In the book | What it means |
|---|---|
| *die*, *is rolled* | one of a pair of dice, is thrown |
| *odd*, *even* | 1, 3, 5; 2, 4, 6 |
| *average winnings*, *average gain* | the average of what is won and lost |
| *relative frequency* | how many times it came up, divided by the total |

The game: if an odd number comes up, you win that amount; if it's even, you lose it. We use it to practice the calculation, not as something to play for money.

1. Before reading the result, note whether you think the average will be positive, negative or zero.
2. Calculate the expected value. There are six equally likely results, if the die is fair.
3. The book simulated the game twice: with 100 rolls the average was −0.57 and with 10,000 it was −0.4949. Which one was closer to your calculation? Does the −0.57 show that there's a mistake?

If the PDF doesn't open, do this part anyway: the rule of the game and both averages are here.

**To pick up later:** keep your prediction and the calculation.

## 2. The warranty, by calculation (25 min)

A store sells a washing machine. Assume this:

- 1 out of every 36 fails during the second year, and none fails more than once.
- The repair costs 360 pesos.
- The extended warranty costs 25 pesos and pays for the whole repair.

1. Count 36 purchases. How much do the 36 people spend in total if none has the warranty? And if they all buy it? Divide to get the average spending per person.
2. Write the expected value of **buying the warranty**, with one gain, one loss and their probabilities. It has to match the difference between the two averages.
3. Complete:

| | Without the warranty | With the warranty |
|---|---|---|
| Average spending | | |
| Worst possible spending | | |

4. At what price of the warranty would buying it or not come to the same, on average?
5. Write who needs each row of the table. Would you buy this warranty? Say which of the two numbers you rely on.

**To pick up later:** keep the table and your answer.

## 3. Thirty purchases with dice (30 min)

Each roll of two dice is a purchase by **a different person**, without the warranty. There are 36 combinations and only one is 6 and 6, so the double six stands for a failure: 1 out of every 36. We assume that the dice are fair and that one roll doesn't change the next.

1. **Before rolling**, note how many failures you expect to see in 30 purchases and which average spending would make you doubt the calculation in part 2.
2. Roll 30 times. Write down each roll and mark the double sixes.
3. Calculate the average spending: failures × 360 ÷ 30.
4. Compare it with the expected value from part 2 and with the 25 pesos of the warranty. In your batch, would the 30 people together have spent less with the warranty?
5. Write what your batch shows about the 1 out of every 36 and **what it doesn't show**.

Don't roll again because the result looks odd to you. A batch without failures is valid, and so is one with three or four. If you got five or more, check whether you counted a single six as a failure: it takes two. If you counted right, leave it as it is.

If you have no way to draw at random, use this batch. A program drew it and it's the first one that came up:

```
3-2  4-6  1-1  5-1  3-5  1-5  2-1  1-4  4-1  2-1
5-4  1-5  1-2  6-6  5-1  5-5  4-1  2-1  5-2  3-4
2-5  1-5  3-5  6-2  1-5  5-6  2-3  1-5  6-1  5-1
```

**To pick up later:** keep the 30 rolls, the average and what you wrote in step 5.

## 4. A new case (25 min)

A delivery cooperative has 300 identical bicycles. Replacing one costs 500 pesos. In the area, 4 out of every 100 are stolen per year. Theft insurance costs 28 pesos per bicycle per year and pays for the whole bicycle.

There are three situations:

- **A.** Each person in the cooperative keeps their bicycle at home, in different neighborhoods. The cooperative has 20,000 pesos put aside.
- **B.** Lucía is self-employed and has a single bicycle and 60 pesos put aside.
- **C.** The same cooperative, with the same money put aside, keeps all 300 bicycles in a single shed every night.

Assume that in all three the 4 out of every 100 holds for each bicycle.

For each situation, write what you recommend, the number you rely on and which fact would make you change your mind.

## 5. Compare (10 min)

On the site, paste the table from part 2, the result of your batch with what it shows and doesn't show, and the three recommendations. Before opening the solution, mark the recommendation you're least sure of and write why. Then compare.

> **Source:** the dice game and its two averages are from [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), §6.1, by Charles M. Grinstead and J. Laurie Snell, version of 4 July 2006, under the GFDL license. It's linked and told in our own words. The washing machine, the bicycles and their numbers are our own.
