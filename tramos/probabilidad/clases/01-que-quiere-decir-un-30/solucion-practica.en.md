---
original: 93227ac59250
---
# Worked solution

Your wording may differ. Check that each answer includes the fact that supports it.

## 1. Two definitions

1. The one saying that each of the five outcomes has the same chance of occurring. Without that condition, counting 2 out of 5 isn't enough.
2. That it be infinite, that the repetitions be independent and that they happen under the same conditions. Nobody can repeat something infinitely many times. That is why what we measure is a frequency, which comes more or less close to the probability.
3. The second one: you can't count what's inside, but you can take out a bead, put it back and write it down many times.

## 2. The cards

| | Card 1 | Card 2 | Card 3 | Card 4 |
|---|---|---|---|---|
| A | “A 6 comes up” | “Tuesday's 8 o'clock bus arrives more than 10 minutes late” | “It rains in my neighborhood on Saturday from 2 to 8 p.m.” | “The club wins on Sunday” |
| P(A) | 1 out of 6 = 17% | 18 out of 60 = 30% | 20% | No number yet |
| Out of 100 | 17 out of 100 rolls | 30 out of 100 Monday-to-Friday trips at 8 | 20 out of 100 “20%” forecasts from that service | Can't be completed |
| Where it comes from | Symmetry | Record | Forecast | None |
| What it assumes | That no face has an advantage | That Tuesday is like the recorded days: same route, no strike or roadworks | That its “20%” forecasts can be trusted, and that we know what counts as rain | That winning and not winning are equally likely, and nobody gave a reason |

**Card 2.** The right row is Monday to Friday, because Tuesday is like those days. The row for all trips gives 25%: it mixes in Saturdays, which have hardly any delays. With 60 trips, the 30% is an estimate, not an exact value.

**Card 4.** “You either win or you don't” counts two outcomes without showing that they are equally likely. Besides, “you don't win” combines draws and losses. I would ask for the record of similar matches (against opponents of that level, on that field) or a forecast from someone whose track record can be checked. If your card says “forecast, with no reason to back it up,” that is also fine. So is “symmetry, but with no reason to assume it”: that is the calculation the flyer makes. What isn't fine is treating the 50% as supported.

## 3. The weather service

| Announced | Days | It rained on | Out of 100 | Range in the table |
|---|---|---|---|---|
| 30% | 20 | 7 | 35 | 3 to 9: inside |
| 70% | 20 | 9 | 45 | 11 to 17: outside |

- **The “30%” forecasts.** 7 out of 20 is compatible with what was announced. It doesn't prove they can be trusted: with 20 days, a true 40% could also give 7.
- **The “70%” forecasts.** 9 out of 20 is below what you see in more than 90 out of 100 batches. It is a reason for doubt: perhaps it announces more rain than actually falls. It isn't final proof, because some batches fall outside even when the 70% is right.
- **The first day** shows nothing about the quality of the service. A 30% announces that it will rain on some of those days.
- **Rainy spells** make it less firm. If several of those 20 days were in a row, they resemble each other and tell you less than 20 separate days: distant results become more common than the table says. I would ask for more days announced at 70%, from different times of year, with the same definition of rain.

## 4. The rolls

Your batch will be different. The prediction is 6 or 7 out of 20, and anything between 3 and 10, counting 3 and 10 themselves, is no surprise. About 6 out of 100 batches from a fair die fall outside that range: if you got one, you did nothing wrong.

This is a solution with rolls drawn by a program that imitates a fair die:

- First: 3 1 6 1 1 5 6 3 1 5 5 1 5 5 2 6 4 4 4 5
- Second: 2 4 4 4 2 3 3 5 4 6 2 4 3 5 1 6 3 4 2 1

| After | First | Frequency | Second | Frequency |
|---|---|---|---|---|
| 5 rolls | 3 | 60% | 2 | 40% |
| 10 rolls | 4 | 40% | 2 | 20% |
| 15 rolls | 6 | 40% | 4 | 27% |
| 20 rolls | 6 | 30% | 6 | 30% |

Together: 12 out of 40, 30%. In the first 5 the frequency was 60%, far from 33%, and nothing odd was going on.

If you used the batches in the instructions, they give 8 out of 20 (40%) and 6 out of 20 (30%): 14 out of 40, 35%. The cuts are 2, 4, 7 and 8 in the first, and 0, 2, 4 and 6 in the second.

**The prediction for the second batch** is the same, 6 or 7, whatever came up in the first. If you put more to “make up for it,” or less because “it wasn't coming up much,” go back to the example of the even numbers in reading 3.

**The frequency of all 40** may have ended up closer to 33% than the first batch, or further away. With more rolls it usually gets closer, and in a particular case it may not.

**What they show:** how many times A came up in those rolls. **What they don't show:** that the die is fair, or that it is loaded. A slightly uneven die can give the same numbers. If both your batches fell outside the range on the same side, you have a reason to check the die or the mixing and try more rolls, with the number decided in advance.

## 5. The wheel

One possible answer: “Count on about 8 out of 100, not 20. The sign counts 5 sectors as if they were equal, and the prize sector is narrower. It came up 8 times in the last 100 spins. That number assumes it is the same wheel and that people spin it in a similar way, and another 100 spins could give something different. You can still win on the next one: 8 out of 100 isn't zero.”

Counting 1 out of 5 is tempting because it looks like a case of symmetry, and the photo shows it isn't. You can also measure how much of the circle the sector takes up: if it is close to 8 out of 100, the two approaches support each other. Saying only “less than 20%” is correct, but leaves the record unused.

> **Sources:** part 1 uses [Introduction to Data Science, §13.1.1](https://rafalab.dfci.harvard.edu/dsbook/probability.html), by Rafael A. Irizarry, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), link only. Part 4 adapts activity 4.2 of [Grade 7, Unit 8, Lesson 4](https://im.kendallhunt.com/MS/students/2/8/4/index.html), by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The answers are our own.
