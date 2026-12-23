---
original: cdaabb41937c
---
# Twenty rolls aren't a hundred (8 min)

An ordinary die has 6 faces. If none has an advantage, rolling a 1 or a 2 has a probability of 2 out of 6: 33 out of 100 rolls, rounded. What do you expect to see in 20?

The calculation gives 20 × 2 ÷ 6 = 6.67. So, 6 or 7 times. But that is what you predict, not a promise. Here are three batches of 20 rolls, drawn with a program that imitates a fair die.

The **frequency** is the share of the rolls that gave what you were looking for: 7 out of 20 is 35%. You measure it in a batch; the probability is what you predict.

| Batch | Times a 1 or 2 came up | Frequency |
|---|---|---|
| First | 7 out of 20 | 35% |
| Second | 5 out of 20 | 25% |
| Third | 6 out of 20 | 30% |

The imitated die was always the same and the frequency still changed. With 20 rolls, more than 90 out of 100 batches give between 3 and 10, counting 3 and 10 themselves: between 15% and 50%. The rest fall outside, and they are batches from a fair die too.

With more rolls, the frequency usually ends up closer. With 200, more than 90 out of 100 batches give between 56 and 78, again counting both ends: between 28% and 39%. “Usually” doesn't mean “always”: a long batch can turn out odd, and a frequency that was close can drift away for a while.

## What was missing isn't made up

Suppose you want an even number, 50 out of 100. In the first 20 rolls it came up 5 times, when you expected 10. You are 5 short. Will the die pay them back?

No: the die keeps no score. For the rolls that follow, the prediction is the same as ever, half. Suppose exactly 40 even numbers come up in the next 80:

| | Even numbers | Frequency | How many short of half |
|---|---|---|---|
| First 20 | 5 | 25% | 5 |
| All 100 | 45 | 45% | 5 |

The frequency got closer to 50% and you are still 5 short. Nothing was paid back: those 5 weigh less among 100 than among 20. In a real batch, the next 80 may give more or fewer than 40; nothing pushes them to even out.

All of this assumes a fair die and rolls where one doesn't change the next.

## Decide on your own

Someone rolled their die 20 times and got a 1 or a 2 on 10 of them. “It's loaded,” they say. Write what you would answer and what you would ask them to do. Keep it for the quick check.

## Take this with you

- You understand a percentage when you know where it comes from and what is being repeated.
- Something with a 30% chance happening or not happening once isn't enough to judge the number.
- You judge a forecast by gathering the cases it announced with the same percentage.
- In 20 repetitions, the frequency can stray quite far from the prediction, and what was missing isn't made up.

> **Source:** the game of rolling a 1 or a 2, comparing the frequency after each roll and the idea that a streak doesn't change the next roll were adapted from [Grade 7, Unit 8, Lesson 4](https://im.kendallhunt.com/MS/students/2/8/4/index.html), by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: batches of 20, and our own tables and text. The ranges were calculated exactly for a fair die, and percentages were rounded to the nearest whole number.
