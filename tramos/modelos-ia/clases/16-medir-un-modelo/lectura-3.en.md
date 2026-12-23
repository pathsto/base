---
original: dce4e4365750
---
# What if other cases had come up?

Fictional case. Two models answered 12 questions. Model 1 got 8 right and model 2, 6. Is model 1 better, or did it get questions that suited it?

With the saved answers you can test it. Put the 12 cases in a bag, take one out, write it down and **put it back**. Repeat until you have 12. Some come up twice and others do not come up. It is the same method used in statistics to work out how much a percentage can move, and it is called the *bootstrap*. Here it is used to count something else: in how many draws the one that was winning stops winning.

## Each case goes with its two answers

You draw cases, not separate right answers. If case 7 comes up, both models’ answers to case 7 count. That is why only the cases where one was right and the other wrong move the difference:

| What happened | Cases | Does it change the difference? |
| --- | --- | --- |
| Both right | 4 | no |
| Only model 1 | 4 | adds 1 for model 1 |
| Only model 2 | 2 | adds 1 for model 2 |
| Neither | 2 | no |

## A thousand draws

A program made 1000 draws of 12 cases:

| Model 1 wins | Tie | Model 2 wins | Model 1 does not win |
| --- | --- | --- | --- |
| 746 | 104 | 150 | 104 + 150 = **254** |

In one out of every four draws, the one that was winning stops winning. The advantage depends a lot on which cases came up.

Now the same proportion with ten times as many cases: 120 questions, 80 right against 60. Model 1 stops winning in **2** out of 1000. What changed was the number of cases. Making more draws with the same 12 does not add any.

## A rule written beforehand

In this class we use this one: **we prefer the winner only if it stops winning in 25 draws or fewer out of every 1000.** The 25 is a convention, not a law. Someone else can ask for more or less, if they write it down before drawing.

25 out of 1000 is 1 in 40: we ask for the advantage to be lost very few times. That number counts draws made with these cases. **It is not the probability that the other model is better.**

If it is not met, the conclusion is “with these cases there is not enough to prefer one”. It is not “they are the same”: there could be a difference that so few cases do not show.

## What the draw cannot know

The bag has only the cases you put in it. That brings two limits:

- **A few cases can look certain.** If there is no case in the bag that only model 2 got right, model 2 does not win in any draw. That may be because there are few cases.
- **It says nothing about cases of another kind.** If the 120 are additions, a thousand draws of additions say nothing about percentages. Nor does it warn you if the cases were in the training text: that is checked first.

## Decide before going on

Fictional case, with two other models and invented numbers. On 200 questions about opening hours, P beats Q and stops winning in 9 out of 1000 draws. They want to use it to answer complaints. What can you claim and what still has to be measured? Keep your answer for the check.

> **Source:** drawing your own data again, with repetition, is adapted from [Introduction to Modern Statistics, section 12.1](https://openintro-ims.netlify.app/foundations-bootstrapping), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary, comparison of two models and our own cases. The draws come from our own program, with seed 16 and the cases in the order of the table.
