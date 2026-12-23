---
original: 21c579afedcc
---
# When none of them failed (9 min)

**Fictional** case. A club bought thousands of emergency lamps. It drew 60 at random, switched each one on and they all worked: **0 failures in 60**. What can it say about the rest?

## The bootstrap has nothing to show

Fill the bag: 60 slips and none of them marked. Whatever you draw, the count is 0. All thousand resamples give 0, both percentiles give 0 and the interval goes “from 0% to 0%”.

That doesn't show that no lamp fails. The method can only repeat what's in the sample, and there are no failures in the sample. If 1 out of every 100 fails, it's easy for none to show up in 60.

## Turning the question around

Let's try different failure percentages. If 2% failed, each lamp would work with probability 0.98. The probability that all 60 work is 0.98 multiplied by itself 60 times. We multiply because we assume the tests are **independent**: one lamp working doesn't change what happens with another.

| If the failure rate were… | 60 tests with no failures would come up in… |
|---|---|
| 1% | 55 out of every 100 samples |
| 2% | 30 out of every 100 |
| 5% | about 5 out of every 100 |
| 10% | 0.2 out of every 100 |

With 1% or 2%, a result like the club's is common. With 10%, it would be extremely rare. The cutoff goes where seeing 0 failures becomes rare, 5 out of every 100 times. Here it falls close to a 5% failure rate. Both numbers being 5 is a coincidence: with a different number of tests, the cutoff falls at another percentage.

## The rule of three

There's a shortcut to find that cutoff. If there were no failures in *n* tests, the 95% interval goes from 0 to **3 divided by *n***. It's called the **rule of three**. It isn't the “rule of three” used to work out proportions.

For the club, 3 ÷ 60 = 0.05. It's written like this:

> None of the 60 lamps drawn failed. With 95% confidence, at most 5% of the ones we bought fail.

The 95% means the same as before: it describes the method. And the 5% is an upper limit, not an estimate. It doesn't say that 5% fail.

**It's approximate.** The exact cutoff for 60 is 4.9%. The source considers it a good approximation when *n* is greater than 30.

**It assumes independent tests, all with the same probability of failure.** Switching the same lamp on 60 times doesn't help you talk about thousands: it's a single lamp. Nor do 60 lamps from one box, if the boxes come from different factories.

**It works for zero cases.** With one failure or more, 3 ÷ *n* no longer applies.

## Your decision

The club wants to write on the sign at the entrance: “We tested 60 lamps and none failed: they all work”. Think about what you'd change and with which number. Then go on to the check.

## Key takeaways

- The bootstrap resamples your data, putting each one back, to estimate how much a percentage can move. It doesn't add data or correct a badly chosen sample.
- The 95% describes the method: with a randomly drawn sample and enough cases of each kind, the interval contains the real value in about 95 out of every 100 samples. It isn't the probability that the value is in yours.
- With 0 cases, the bootstrap always gives 0. With more than 30 independent tests, drawn at random from everything you want to talk about, use the rule of three: the upper limit is about 3 ÷ *n*.

> **Source:** the rule of three, what it assumes and from which *n* it's good are adapted from [Rule of three (statistics)](https://en.wikipedia.org/w/index.php?title=Rule_of_three_(statistics)&oldid=1322415534), by Wikipedia contributors, version of November 16, 2025, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and application to our own case. The table is our own, with *n* = 60 and rounded.
