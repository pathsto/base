---
original: 3facdadc17ce
---
# Say it before you calculate (9 min)

In the oral a fact changes and you have to say what happens. A useful **prediction** has three parts: which way it moves, roughly how much and why. “It will change” can't fail, so it doesn't teach anything either.

## A worked change

**Fictional** case. At the end of the season, the rink checks its skates. A quick check flags 90 out of every 100 that have a loose blade and, by mistake, 20 out of every 100 that are fine. At that point half of them have a loose blade.

Out of 1,000 skates, it flags 450 of the 500 loose ones and 100 of the 500 sound ones. Of the 550 flags, 450 are true: **82%**.

After the repairs, 1 out of every 20 is still loose. What happens to that 82%?

- **Which way:** it goes down. There are fewer loose ones to find and more sound ones to flag by mistake.
- **How much:** a lot. The loose ones are ten times fewer and the sound ones, almost double.
- **Why:** the check is the same. What changed is what it looks at.

Now, the calculation. Out of 1,000 skates, it flags 45 of the 50 loose ones and 190 of the 950 sound ones. Of the 235 flags, 45 are true: **19%**.

The prediction got the direction and the reason right. If it had said “it goes down to 60”, the direction would be right and the size wouldn't: there's something to review there. Often it's that you thought about the loose ones and not about the sound ones.

## What moves and what stays still

| If this changes… | This moves | This stays still |
|---|---|---|
| How common the thing you're looking for is | What part of the alerts is true and how much the errors cost in total | How much the detector recognizes and how often it's wrong, if the cases are similar |
| How many cases are drawn | The width of the interval: with four times as many, about half | Who the method leaves out |
| How much an error costs | The threshold that's best, or the decision | How many errors each threshold gives |
| How many comparisons you look at | How many false findings to expect | The difference you see in each one |

The last column works as a check. If something that had to stay still moved in your calculation, look for the error there. But it's an assumption too: if the new skates are from another brand, the check may no longer recognize 90 out of every 100.

## Your turn to complete

The rink drew 100 people at random from everyone who skated during the year. 48% would come back at night, with a 95% interval that goes from 37% to 58%. Now it draws **400** and gets 48% again.

Complete it on paper, without calculating: “The new interval goes roughly from ___ to ___, because ___. If the 400 answers came from people who were already at the rink one night, the interval would be ___ wide and I would ___, because ___”.

Keep it for the check.

> **Source:** the case and the tables are our own. The first interval was calculated by our own program with 1,000 resamples.
