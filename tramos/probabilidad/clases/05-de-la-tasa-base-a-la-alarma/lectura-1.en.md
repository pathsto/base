---
original: f4507c229a97
---
# What does it mean when the light goes on?

Fictional case. At the turnstiles of a ferry terminal, a reader checks each person’s pass. When it takes a pass to be expired, it turns on a light. An earlier test showed this:

- Out of every 100 people with an expired pass, the light goes on for 90.
- Out of every 100 people with a valid pass, it goes on by mistake for 5.

The light goes on for Vera. How likely is it that her pass is expired? Those two facts aren’t enough to tell. One is missing: how many people travel with an expired pass. That is the **base rate**: what part of the group has what you’re looking for, before you look at any alert. At this terminal, a check by hand last week found 2 out of every 100.

## A worked case

Imagine 1,000 people going through, and count them.

1. **Split them with the base rate.** 2 out of every 100 is 20 people with an expired pass. The other 980 have a valid one.
2. **Divide up the 20.** The light goes on for 90 out of every 100: 18 people. For the other 2, it doesn’t.
3. **Divide up the 980.** It goes on by mistake for 5 out of every 100: 49 people. For the other 931, it doesn’t.
4. **Add up each row.** There are 18 + 49 = 67 alerts and 2 + 931 = 933 people with no alert.

| | Expired pass | Valid pass | Total |
|---|---|---|---|
| **Alert** | 18 | 49 | 67 |
| **No alert** | 2 | 931 | 933 |
| **Total** | 20 | 980 | 1,000 |

The four boxes in the middle have names.

- **True positive**: there is an alert and the pass is expired. There are 18.
- **False positive**: there is an alert and the pass is valid. There are 49.
- **False negative**: there is no alert and the pass is expired. There are 2.
- **True negative**: there is no alert and the pass is valid. There are 931.

“Positive” means there was an alert, not that it’s good news. “False” means the reader got it wrong.

## Two questions that get mixed up

**Of the 20 people with an expired pass, how many get an alert?** 18 of them: 90%. This is about how much the reader catches.

**Of the 67 people who got the alert, how many have an expired pass?** 18: 27%. This is Vera’s question.

The 18 is the same. What changes is the group you count within, which is the number you divide by. In symbols, P(A | B) is read “the probability of A given B,” and B, the part after the bar, is that group.

- P(alert | expired) = 18 / 20 = 90%
- P(expired | alert) = 18 / 67 ≈ 27%

There’s a third number that also gets mistaken for the answer. The reader is right about 18 + 931 = 949 people out of 1,000, almost 95%. That number lumps everyone together, and most of them never got an alert.

The alert still tells you something. Before the light, Vera’s pass had 2 chances in 100 of being expired. Afterward, about 27.

## What the calculation assumes

- That the people traveling today are similar to last week’s: that’s where the 2 out of every 100 comes from.
- That Vera went through like anyone else. If she was sent to that turnstile because her pass looked old, she belongs to a different group.
- That these are expected amounts, that is, averages. On a real day there could be 14 true alerts, or 21.

In this class, percentages are rounded to the nearest whole number unless stated otherwise. If yours differs in the last decimal, that’s fine.

> **Source.** Counting people instead of using formulas adapts the drivers example from [Falacia de la frecuencia base](https://es.wikipedia.org/w/index.php?title=Falacia_de_la_frecuencia_base&oldid=170569549), by Wikipedia contributors, version of November 19, 2025, in Spanish, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [English edition](https://en.wikipedia.org/w/index.php?title=Base_rate_fallacy&oldid=1392870499) has the same example. Changes: a different, fictional case, with false negatives and with the four-box table.
