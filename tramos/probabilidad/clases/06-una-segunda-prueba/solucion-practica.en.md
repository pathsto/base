---
original: a1d284a038b7
---
# Compare with your first attempt

## The two terms, on two pages

**1 and 2.** The prior probability is P(A): in the stadium, 2%. The posterior probability is P(A | B): 15.5%. The other item on the list is P(B | A), the probability of the alert if there is a flare: 90%.

**3.** P(B) is the proportion of all the people who make the gate beep, with or without a flare: 1,160 out of 10,000, or 11.6%.

**4.** Any estimate is valid. Many people expect more than 90%.

**5.** The last column has more decimals so you can see the change.

| | With an explosive | Without an explosive | With an explosive, out of every 100 flagged |
|---|---|---|---|
| Before | 1 | 999,999 | 0.0001 |
| One alert | 0.99 | 9,999.99 | 0.0099 |
| Two alerts | 0.9801 | 99.9999 | 0.97 |
| Three alerts | 0.970299 | 0.999999 | 49.2 |

**6.** The book gives 0.492, which is the same as 49.2%. They match.

**7.** It’s the sentence that says each test can be treated as a Bernoulli trial and modeled with a binomial distribution. A Bernoulli trial is a trial with two possible outcomes. The binomial counts successes in trials that don’t influence one another. The book doesn’t say that this is an assumption, and doesn’t discuss it. It doesn’t hold if something in the bag sets off the device every time, for example a product that the device mistakes for an explosive.

**8.** It stays at 0.0099%, the same as after a single alert. That’s 0.99 bags with an explosive and 9,999.99 without one, and alerts two and three don’t separate any of them.

There’s a huge difference between 0.0099% and 49.2%, and it depends only on why the device gets it wrong. The book has no data to tell which of the two cases is closer to a real device, and neither does this class.

## Purchases with a stolen card

**1.** Prior, 400 ÷ 20,000 = 2%. Posterior, 320 ÷ 2,280 = 14.0%.

**2.** Both give an alert for 338 purchases, and 240 are stolen: 71.0%.

| Out of the 2,280 flagged by A | B alerts | B doesn’t alert |
|---|---|---|
| 320 stolen | 240 | 80 |
| 1,960 legitimate | 98 | 1,862 |

We assume that, among legitimate purchases, B is wrong just as often with people who are traveling as with people who are at home, and that among stolen ones it’s also right just as often. It could fail if people who travel buy from a borrowed or brand-new phone. Any reason that would make both checks give an alert at once is valid.

**3.** 80 ÷ (80 + 1,862) = 80 ÷ 1,942 = 4.1%. It dropped a lot from 14.0%, but it’s still above 2%. B’s silence doesn’t erase A’s alert.

**4.** Check A looks at the same data and gives the same answer.

| Out of the 2,280 flagged by A | A alerts again | A doesn’t alert |
|---|---|---|
| 320 stolen | 320 | 0 |
| 1,960 legitimate | 1,960 | 0 |

That leaves 320 ÷ 2,280 = 14.0%, the same as before.

**5.** They’re left with 256 stolen and 196 legitimate: 256 ÷ 452 = 56.6%. It isn’t valid because it assumes that only 10 out of every 100 people who are traveling will be flagged again. All 1,960 are still traveling, so A flags every one of them again.

**6.** The two ends:

| Rate | After A | After A and B |
|---|---|---|
| 1%: 200 stolen, 19,800 legitimate | 160 ÷ 2,140 = 7.5% | 120 ÷ 219 = 54.8% |
| 4%: 800 stolen, 19,200 legitimate | 640 ÷ 2,560 = 25.0% | 480 ÷ 576 = 83.3% |

The ranges are 7.5% to 25.0% with one alert and 54.8% to 83.3% with both. Make clear which purchases each one refers to: the ones flagged by A, or the ones flagged by both. The second also needs the assumption from item 2. A number in the middle, such as 69%, hides the fact that the answer changes by almost 30 points depending on the rate.

## The sensor installer’s letter

One possible opinion:

> The 47.7% in the letter doesn’t match the log. In 10,000 days, the two sensors went off together 882 times, and in 90 of them there was a leak: 10.2%. When sensor 1 goes off, whatever the other one does, there are 95 leaks in 1,085 days: 8.8%. The second sensor’s alert adds almost nothing.
>
> The percentages for each sensor are right. The problem is that the letter multiplies them. If they went wrong separately on days without a leak, they would have gone off together on 99 of those days, 10% of 10% of 9,900. They went off together on 792. One possible explanation is humidity, which wets the floor and sets them both off. The log doesn’t record humidity, so that still has to be checked.
>
> I wouldn’t install a second sensor like this one to confirm sensor 1’s alerts, if the other warehouses are like these. I’d look for one that doesn’t depend on water on the floor, for example one that measures how much water flows through the pipe, and I’d record how often it goes off together with sensor 1 before calculating anything.

**Where the 47.7% comes from.** With a leak, 100 × 0.95 × 0.95 = 90.25. Without a leak, 9,900 × 0.10 × 0.10 = 99. So 90.25 ÷ 189.25 = 47.7%. The calculation is done correctly and the assumption doesn’t hold.

**What yours can’t leave out:** the counted 10.2%, a comparison showing that, on days without a leak, the sensors don’t fail separately, and an answer about the second sensor that says what it would be used for. You don’t have to suggest the same device.

**What else is valid.** The recommendation depends on what the second sensor is for. Installing it also holds up in these two cases, if you show the calculation and the cost:

- **So that no leak is missed.** Sensor 1 alone detects 95 of the 100. If someone checks whenever either one goes off, all 100 are detected. In exchange, 1,288 days have to be checked instead of 1,085: 203 more to find 5 more leaks.
- **To rule out alerts.** If only sensor 1 goes off, the probability is 5 ÷ 203 = 2.5%, instead of 8.8%. Not checking on those days saves 203 visits, but it misses 5 of the 100 leaks. And 2.5% is still more than the 1% of any given day.

What doesn’t hold up is installing it because two alerts together give 47.7%.

**What no calculation says.** 10.2% doesn’t mean the alarm should be ignored. Whether it’s worth going to check also depends on how much it costs to go and how much is lost if there’s water.

**To make the two alerts together worth more,** one option is to lower “Both go off” from 792 to 99. For each sensor to keep going off on 990 days, “Only 1” and “Only 2” go up by 693 each, and “Neither” goes down by 693. The row becomes 99, 891, 891 and 8,019. With both alerts, the probability becomes 90 ÷ 189 = 47.6%. Any number below 792 that keeps the totals is valid.

> **Source.** Our own solution. The result for the three alerts was compared with [Statistical Thinking for the 21st Century, §11.3.5](https://statsthinking21.github.io/statsthinking21-core-site/bayesian-statistics.html), by Russell A. Poldrack, CC BY-NC 2.0, link only.
