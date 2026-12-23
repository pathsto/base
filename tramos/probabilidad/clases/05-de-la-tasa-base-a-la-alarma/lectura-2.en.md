---
original: 08f51c9ea9ef
---
# The same reader at another terminal

The fictional case continues. The reader is the same: it turns on the light for 90 out of every 100 expired passes and, by mistake, for 5 out of every 100 valid ones. It’s moved to a terminal B, where the pass system has just changed and many people haven’t renewed yet. There, the base rate is 20 out of every 100.

Out of 1,000 people, 200 have an expired pass and 800 a valid one. The light goes on for 180 of the 200 and for 40 of the 800.

| | Base rate | True alerts | False alerts | Of the alerts, how many are true |
|---|---|---|---|---|
| Terminal A | 2 out of every 100 | 18 | 49 | 18 out of 67, 27% |
| Terminal B | 20 out of every 100 | 180 | 40 | 180 out of 220, 82% |

The reader didn’t get better. The people going through changed. At A almost everyone has a valid pass, so that 5 out of every 100 applies to a crowd and adds up to more alerts than the few expired passes do. That’s why you can’t take a percentage of true alerts measured in one place to another without asking about the base rate.

## Choosing the total

The total is up to you: pick one that doesn’t leave people in pieces. If you multiply every box by the same number, the percentage doesn’t change.

Try a base rate of 5 out of every 1,000 and the same reader.

| Total number of people | True alerts | False alerts |
|---|---|---|
| 1,000 | 4.5 | 49.75 |
| 10,000 | 45 | 497.5 |
| 100,000 | 450 | 4,975 |

In all three rows the same 8% of the alerts are true. The last one is the easiest to count, because it has no decimals. The rule: **if a box comes out with a decimal point, multiply the total by 10 and redo the table.**

## Complete the case

At a terminal C the base rate is 10 out of every 100. Before you calculate, write down whether you expect a percentage closer to A’s or to B’s.

| | Expired pass | Valid pass | Total |
|---|---|---|---|
| **Alert** | 90 | | |
| **No alert** | | | |
| **Total** | 100 | 900 | 1,000 |

Copy the table on paper and complete it. Check that each row and each column adds up to its total; if they don’t, look first at the false positives box. Then work out what part of the alerts are true. Keep the result for the check.

> **Source.** Original material with a fictional case. The idea that the same detector gives more or less believable alerts depending on the base rate is in [Falacia de la frecuencia base](https://es.wikipedia.org/w/index.php?title=Falacia_de_la_frecuencia_base&oldid=170569549), by Wikipedia contributors, version of November 19, 2025, in Spanish, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), which compares one city with another. The [English edition](https://en.wikipedia.org/w/index.php?title=Base_rate_fallacy&oldid=1392870499) makes the same comparison.
