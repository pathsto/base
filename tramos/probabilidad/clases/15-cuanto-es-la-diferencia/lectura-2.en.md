---
original: bd2e78cbc11b
---
# Which difference would matter to you (10 min)

The **fictional** shop knows that the notice achieves between 2 and 27 more deliveries out of every 100. Is it worth sending every time? The interval alone doesn't answer that. What's missing is **from what size on it's worth it**.

## Putting a number on it, with its criterion

Sending the notice costs 30 pesos per order. Each second visit costs 600. For 100 orders, the notices cost 3,000 pesos, the same as 5 visits. So the notice pays for itself only if it avoids **5 or more** second visits out of every 100. That's the difference that matters.

Here the criterion was money. In other cases it may be time, the effort the change takes or someone's safety. What's needed is a number and a reason that someone else can question.

**It's written down before looking at the data.** If you choose it afterwards, it's easy to adjust it: “2 points are enough for me” or “I actually needed 30”. The result would always say what you wanted.

## Where the interval falls

With 0 and 5 marked, an interval can end up in several places:

```
       0    5
A      |    |  ├───────────┤
B      | ├──┼─────────────────────┤
C      |├──┤|
D ├────┼────┼──────────────┤
E   ├──┼──┤ |
```

| | With 95% confidence… | What to do |
|---|---|---|
| A: 8 to 20 | there's a difference and it reaches what matters | Change |
| B: 2 to 27 | there's a difference; we don't know whether it reaches it | It depends on what a mistake would cost |
| C: 1 to 4 | there's a difference and **it's too small** | Don't change because of this |
| D: −5 to 20 | there may be no difference or there may be an important one: **more data are needed** | Collect more, or decide knowing that you don't know |
| E: −3 to 3 | we don't know whether there is one, but if there is, it's smaller than 5 | Don't change because of this |

Look at C and D. In both, someone can say “it's not worth changing”, for opposite reasons. In C we know quite a lot: the improvement doesn't pay for the notice. In D we know little, and giving up the search can cost an improvement of 20 points.

C is surprising because 0 was left outside. A difference **existing** and a difference **mattering** are two separate things. With a huge amount of data, the interval gets so narrow that even a difference of half a point can leave 0 outside.

## The cases in between

The shop is in B. If the real difference were 2 points, it would lose 18 pesos per order: it saves 12 and spends 30. If it were 14, it would gain 54. There are two reasonable ways out:

- Send the notice and keep measuring. It's cheap and can be stopped at any time.
- Draw lots with more orders before deciding, if sending it meant buying an expensive system.

Both can be defended if they say what's at risk. What doesn't hold up is “it's proven to be worth it” or “the notice doesn't work”.

There's no need to treat the edges like a wall either. An interval that ends at 4.9 and another that ends at 5.1 say almost the same thing.

## Your turn to complete

**Fictional** case. A bus line drew lots to show two posters to 1,800 passengers so that more people would board at the back. Before starting, it wrote that it would change them all if the new one achieved at least 8 more people out of every 100. The interval went from −3 to 6 points. Complete: “There's no need to collect more data to leave the posters as they are, because ______. What we still don't know is ______”. Write it down before the check.

> **Source:** that a difference can be noticeable without having practical importance is told in our own words based on [Statistical Thinking for the 21st Century, §10.2](https://statsthinking21.github.io/statsthinking21-core-site/ci-effect-size-power.html), by Russell A. Poldrack, CC BY-NC 4.0, link only. The calculation, the drawing and the cases are our own.
