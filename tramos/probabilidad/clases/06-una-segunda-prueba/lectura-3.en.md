---
original: f82e4329218c
---
# When you don’t know the base rate

The fictional stadium’s 2% came from other matches. What if today is different? One person at the club says it could be 1% and another says it could be 4%. Neither knows which.

The way out is to do the whole table twice, with the lowest rate and with the highest. The gate doesn’t change: it beeps for 90 out of every 100 with a flare and for 10 out of every 100 without one.

| Base rate | With a flare, beeps | Without a flare, beeps | After one alert from the gate |
|---|---|---|---|
| Lowest, 1% | 90 out of 100 | 990 out of 9,900 | 90 ÷ 1,080 = 8.3% |
| Highest, 4% | 360 out of 400 | 960 out of 9,600 | 360 ÷ 1,320 = 27.3% |

The answer is a **range**: “between 8.3% and 27.3%, depending on the base rate.” If the rate is between 1% and 4%, the result falls between those two ends, because it goes up when the rate goes up.

## Why not average

The average of the two ends is 17.8%. It looks more precise, but it hides what matters: with the same alarm, the answer can be more than three times as large depending on a figure nobody measured. Averaging also assumes that both rates carry the same weight, and nobody knows that either.

The range helps you decide what to do.

- If you’d do the same thing at both ends, you don’t need to pin down the rate.
- If you’d do different things, what’s missing is a better measurement of the rate. Another calculation with the same data won’t solve it.

You do the same with the second alert: the full table at each end. If the gate beeps and the dog flags, you’re left with 81 and 99 people at the lowest rate, and 324 and 96 at the highest. The range goes from 45.0% to 77.1%, still assuming that, within each row, the dog is right and wrong just as often whether or not the gate beeped.

## Decide in a new case

A fictional mail service. 5,000 packages come through and between 1% and 5% have the wrong label. A reader flags 80 out of every 100 with the wrong label and 10 out of every 100 with the right one. It flags a package. On your sheet, calculate the range and write the sentence you’d give to the person organizing the deliveries. Keep that sheet for the check.

## Takeaways

- The prior probability is what you knew before the data. The posterior probability is what you know after, and it’s the starting point for the next piece of data.
- You can multiply two alerts if you can assume that, within each row, they fail for different reasons. Write the assumption next to the result.
- A detector that repeats the same mistake can give a thousand alerts without adding anything.
- With a doubtful base rate, do the calculation at both ends and report the range.

> **Source.** Our own explanation, with fictional cases, based on the table in the first reading.
