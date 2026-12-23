---
original: e3604548e80e
---
# When it stops

In the previous block, p stopped at 0.7 and the counted proportion was 0.667. Stopping does not mean having landed exactly. This block sets the rules for stopping and says what each one guarantees.

## Rule 1: move only if it improves

p moves only if a neighbor gives **less** average surprise. If neither gives less, it stops. If one gives the same, it also stays: a tie is not an improvement.

What do you know when it stops? Look at the same row, 2 “cold” and 1 “hot”, with all the values in the table:

| p | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Average surprise | 2.265 | 1.655 | 1.330 | 1.127 | 1.000 | 0.932 | 0.922 | 0.989 | 1.209 |

It goes down, reaches a bottom and goes up. With this measure and a single number there is **only one valley**, and the bottom is at the counted proportion. That is why both neighbors can never improve at once. And that is why, if neither improves, the bottom is somewhere between the two: **no more than one step away from p**.

That is all you know. The bottom may be at p, a bit before or a bit after. With step 0.1, the numbers between 0.6 and 0.7 were never looked at.

Having only one valley holds for this case. Do not take it for granted in any model.

## Rule 2: stay inside

A neighbor is tried only if it is **greater than 0 and less than 1**. Beyond that there are no probabilities. And the edges do not work either: with p = 1, “hot” would get 0, and no number of halvings goes from 1 to 0. There would be no surprise to calculate.

Fictional case: after “very”, “good” came all 4 times. With p = 0.8 and step 0.1:

- 0.9 gives 0.152, less than the 0.322 of 0.8. p moves.
- From 0.9, the neighbor above is 1 and it is not tried. The one below gives more. It stops at **0.9**.

The counted proportion is 1. The method never gets there: it stays at the last place allowed.

## A case to complete

Fictional case. After “rains”, “hard” came 1 time and “lightly” 2 times. p is the probability of “hard”, it starts at 0.5 and the step is 0.15.

| Probability | 0.20 | 0.35 | 0.50 | 0.65 | 0.80 |
| --- | --- | --- | --- | --- | --- |
| Surprise | 2.322 | 1.515 | 1.000 | 0.621 | 0.322 |

Copy and complete on your sheet, with three decimals:

- At 0.50 the average surprise is 1.000. At 0.65 it is ____ and at 0.35 it is ____. p goes to ____.
- From there, only ____ is left to measure, because ____. It gives ____.
- p stops at ____, because ____.
- Without counting, I know that the bottom is between ____ and ____.

Keep the sheet for the check.

The idea of repeating until the error stops going down is from [Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent), by Google for Developers, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: rules for a single number between 0 and 1, our own tables and examples. That *cross-entropy* does not go below what the real proportions give is in Jurafsky and Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §3.7, link only.
