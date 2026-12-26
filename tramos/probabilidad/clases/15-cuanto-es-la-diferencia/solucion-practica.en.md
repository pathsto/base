---
original: 6b9e4e09d25f
---
# To compare your decisions

## 1. Before the data

1. 1,500 ÷ 10,000 = 0.15. The new one pays for itself if it avoids **15 homes with false alarms out of every 100**: 15 points.
2. Several are valid. It's lowered, for example, by the disturbance to the neighbors or by someone no longer paying attention to the alarm. It's raised by the people who teach it having little time.
3. Entirely below: don't change for this reason, even if the difference exists. With the number inside: we don't know whether it reaches it, and the decision depends on what a mistake would cost.

If you put another number in step 1 with a criterion that's clear, use yours in what follows.

## 2. Two bags

1. 16 out of 25 is 64% and 6 out of 20 is 30%. The difference is **34 points**. 16 − 6 = 10 compares counts from groups of different sizes.
2. Any prediction is useful. If you put something like “from 25 to 45”, yours was much narrower than what comes out below. That's very common.
3. The first bag gets 25 slips and the second, 20. With another size, the interval would belong to another test.
4. Your counts may be different from the ones below.
5. The program's three:

| | Usual | New | Difference |
|---|---|---|---|
| A | 15 out of 25 = 60% | 8 out of 20 = 40% | 20 |
| B | 15 out of 25 = 60% | 4 out of 20 = 20% | 40 |
| C | 15 out of 25 = 60% | 7 out of 20 = 35% | 25 |

All three giving 15 in the first bag is a coincidence. With these bags, about 95 out of every 100 differences fall between 5 and 61. One outside that range is unusual, but it's valid: check the counts and leave it as it is.

## 3. A thousand differences

With the 1,000 differences in the table:

- **Bottom:** 20 + 4 = 24, and with the 3 that give 4 we reach 27. The first one left gives **4**.
- **Top:** 21 give 62 or more, and with the 6 that give 61 we reach 27. The last one left gives **61**.

The interval goes **from 4 to 61 points**. If you built the spreadsheet, it may change a little. We repeated the 1,000 resamples 20,000 times: the bottom almost always came out between 1 and 10, and the top, between 57 and 65. If you got something well outside that, check the formulas.

1. It leaves 0 outside and contains 15.
2. It's a case in between and two answers are valid:
   - **Use the new one and keep measuring.** If the real difference were 4 points, it would save 400 pesos per home and spend 1,500: it would lose 1,100. If it were 34, it would gain 1,900.
   - **Draw lots with more homes before changing.** It makes sense if the change is hard to undo.

   “It's proven to pay for itself” doesn't hold up, because values below 15 remain, and neither does “it doesn't work”, because the interval points to an improvement.
3. One version: “In the test, there were false alarms in 64 out of every 100 homes with the usual explanation and in 30 out of every 100 with the new one. With 95% confidence, the new one avoids between 4 and 61 homes with false alarms out of every 100”. The 34 belongs to these 45 homes.

**Can you trust the 95% with 25 and 20 homes?** A program made up a case with real values of 64% and 30% and repeated everything 10,000 times. The interval contained the difference in 9,412. That's a little under 95 out of every 100, and here it's enough to use it. With fewer homes, or with percentages close to 0% or 100%, it can drop further.

## 4. Two averages (optional)

**The minutes that mattered to you.** Any number with a reason works. For example: “3 minutes, because over ten deliveries that saves half an hour”.

With the lists in the instructions, removing 25 from each end leaves −2.47 and 4.40: the interval goes **from −2.5 to 4.4 minutes**. In your spreadsheet, the bottom should be between −2.8 and −1.7, and the top, between 3.8 and 4.8.

A negative number means that the new route takes **longer**. The decision depends on your number:

| Saving that mattered to you | What the interval says |
|---|---|
| More than 4.8 minutes | We don't know whether there's a difference, but a saving like that was left outside. I wouldn't change because of the time, and no more data are needed for that. |
| Less than 3.8 minutes | It contains 0 and your number: more data are needed. Staying with the usual one is fine in the meantime, as long as it's stated that we don't know. |
| Between 3.8 and 4.8 minutes | It falls right on the edge, and another batch of resamples can move it. I'd treat it as “more data are needed”. |

The same data lead to different decisions because what's needed changes. That's why the number is written down beforehand.

There are 15 deliveries per group. In the third reading, with that many, the method got it right 9,315 out of 10,000 times: it's worth saying so.

## 5. Finding a difference (optional)

It helps to have more data and for the real difference to be larger. Poldrack adds a third factor: how many false findings are accepted. If you accept less risk of announcing a difference that doesn't exist, more of the ones that do exist get missed too.

“They take the same time” doesn't follow. That interval contains 0, a saving of 4 minutes and a delay of 2. What can be said is that with 30 deliveries they can't be told apart.

## 6. Three reports

**A. I don't accept the conclusion: more data are needed.** The interval contains 0, and also the 10 points that mattered and up to 35. The messages may do the same or the new one may be much better. I'd draw lots with more customers. It can also stay with the old one if testing is expensive, but the reason would be “we don't know and it isn't worth the expense”, and not “they do the same”.

**B. I accept that there's a difference and not the change.** The interval leaves 0 outside, so the data point to an improvement. All of it falls below 6: with 95% confidence, it's too small to pay for the machines. No more data are needed for that. If the machines have to be changed later for another reason, it's worth installing the new screen: in that case the cost is different.

**C. It's a case in between.** The data point to an improvement, but it isn't proven that it reaches 10: 4 or 7 points are also compatible. The report compared the sample's 16 with the 10 and set the interval aside. Two decisions are valid: move to the new plan, if it doesn't cost much more and can be undone, or draw lots with more people first. Both have to say that we don't know whether it reaches 10.

**What can't be missing:** in A, that it contains what matters as well as 0; in B, that 5 doesn't reach 6; in C, that there are values in the interval below 10.

A and B are resolved the opposite way from what 0 suggests. In A it's inside and the matter shouldn't be closed. In B it's outside and the machines shouldn't be changed.

> **Source:** the three factors in part 5 are told in our own words based on [Statistical Thinking for the 21st Century, §10.3](https://statsthinking21.github.io/statsthinking21-core-site/ci-effect-size-power.html), by Russell A. Poldrack, CC BY-NC 4.0, link only. All the intervals and counts come from our own programs, and the percentages are rounded.
