---
original: 805cb2e840c2
---
# What each nudge did

Fictional cases. The outputs come from running the programs with Python 3.14.3. With 3.11.11 and 3.12.8 the same came out. The calculations by hand use the table with three decimals, and a difference of 1 in the last one is fine.

## 1. Five moves by hand

The row is `{"cold": 5, "hot": 1}`. The counted proportion is 5 out of 6: 0.833.

p goes up: there are five “cold” cases and only one “hot”.

| Move | p | Lower down | Where it is | Higher up | Decision |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.50 | 0.45 gives 1.104 | 1.000 | 0.55 gives 0.910 | go to 0.55 |
| 2 | 0.55 | 0.50, already measured | 0.910 | 0.60 gives 0.835 | go to 0.60 |
| 3 | 0.60 | 0.55, already measured | 0.835 | 0.65 gives 0.770 | go to 0.65 |
| 4 | 0.65 | 0.60, already measured | 0.770 | 0.70 gives 0.719 | go to 0.70 |
| 5 | 0.70 | 0.65, already measured | 0.719 | 0.75 gives 0.679 | go to 0.75 |

For example, at 0.55: (5 × 0.862 + 1 × 1.152) ÷ 6 = 5.462 ÷ 6 = 0.910. At 0.60, the sum is 5.007 and divided by 6 it gives 0.8345: writing 0.834 is fine too.

**The surprise went down** 0.090 in the first move and 0.040 in the fifth. Each move improves less than the one before: p is getting close to the bottom of the valley.

**It did not stop.** 0.80 is still to be measured: (5 × 0.322 + 2.322) ÷ 6 = 0.655. It is less than 0.679, so there is a sixth move.

**The distance** to the proportion is 0.833 − 0.75 = 0.083.

It does not show: that in another text “cold” follows “feels” five out of every six times. These are six cases.

## 2. From paper to the program

The blanks, in order: `-math.log2(p)`, `1 - p`, `neighbor > 0 and neighbor < 1` and `False`. In the third one, `0 < neighbor and neighbor < 1` is fine too.

`round(surprise(0.5), 3)`, `round(surprise(0.25), 3)` and `round(surprise(0.85), 3)` give `1.0`, `2.0` and `0.234`, like the table.

With step 0.05 from 0.50 this comes out:

```text
1 0.55 0.911
2 0.6 0.834
3 0.65 0.77
4 0.7 0.718
5 0.75 0.679
6 0.8 0.655
7 0.85 0.652
[0.85, 7]
```

By hand it gave 0.910, 0.835 and 0.719, and the program shows 0.911, 0.834 and 0.718. This is not a mistake: the table was already rounded and the program only rounds at the end. Python writes `0.77` because it does not show the last zero.

**Why it stops at 0.85.** The neighbors give 0.655 at 0.80 and 0.680 at 0.90, and both are more than 0.652. The proportion, 0.833, is not among the numbers that are tried: going 0.05 at a time you pass from 0.80 to 0.85. It ended up 0.017 away.

If you predicted 0.80, your reasoning was sensible: 0.655 and 0.652 are very close, and one more had to be measured.

**From 0.95** it gives `[0.85, 2]`. A program that only tries upwards stays at 0.95, and from 0.50 you would not notice.

## 3. Four different steps

| Step | Stops at | Moves | Distance to 0.833 |
| --- | --- | --- | --- |
| 0.4 | 0.6 | 1 | 0.233 |
| 0.3 | 0.8 | 2 | 0.033 |
| 0.05 | 0.85 | 13 | 0.017 |
| 0.01 | 0.83 | 63 | 0.003 |

**With 0.4,** p goes from 0.2 to 0.6. From there, the neighbor above is 1 and it is not tried. The one below is 0.2, where it came from, and it gives more. It stops.

**The 0.3 row** stops closer than the 0.4 one, with two moves. It passed through 0.5 and landed on 0.8, which is close to the proportion. A sentence to sign: “A large step **may** stop far away. Whether it lands close depends on where it starts and on the proportion, which is not known before counting”. What is known in all four rows is that the distance is no more than one step.

**None gives the exact proportion** because 5 out of 6 is 0.8333… and it never finishes being written. With these steps, numbers of up to two decimals are tried.

It does not show: that 0.01 is always the right step. It took 50 more moves than 0.05 to get just over 0.01 closer.

## 4. Start with long steps and finish with short ones

What you touch is what happens when `best == p`. Before, it always stopped. Now it stops only if the step is already small.

```python
import math

def surprise(p):
    return -math.log2(p)

def average(p, cold, hot):
    total = cold * surprise(p) + hot * surprise(1 - p)
    return total / (cold + hot)

def adjust_by_halves(p, step, cold, hot):
    moves = 0
    rounds = 0
    going = True
    while going:
        rounds = rounds + 1
        best = p
        for neighbor in [round(p + step, 4), round(p - step, 4)]:
            if neighbor > 0 and neighbor < 1:
                if average(neighbor, cold, hot) < average(best, cold, hot):
                    best = neighbor
        if best == p:
            if step > 0.01:
                step = step / 2
            else:
                going = False
        else:
            p = best
            moves = moves + 1
        print(rounds, p, step)
    return [p, moves, rounds]

counts = {"feels": {"cold": 5, "hot": 1}}
row = counts["feels"]
print(adjust_by_halves(0.2, 0.4, row["cold"], row["hot"]))
```

```text
1 0.6 0.4
2 0.6 0.2
3 0.8 0.2
4 0.8 0.1
5 0.8 0.05
6 0.85 0.05
7 0.85 0.025
8 0.825 0.025
9 0.825 0.0125
10 0.8375 0.0125
11 0.8375 0.00625
12 0.8313 0.00625
13 0.8313 0.00625
[0.8313, 6, 13]
```

The first two places it moves to are 0.6 and 0.8. The `print` at the end of each round is optional and shows the route.

**The comparison.** The original with step 0.01 makes 63 moves and 64 rounds, because the last one checks that it has to stop. The new one takes 13 rounds. It ended up at 0.8313, 0.002 away from the proportion, and the original at 0.83, 0.003 away. Here it wins on both counts.

If your program stops as soon as the step drops to 0.01 or less, without measuring the neighbors with that last step, it gives `[0.8375, 5, 11]`: fewer rounds and slightly further away than the original. It is not the rule in the instructions, but it is fine if you said which one you used and compared it that way.

**Why it ends.** With each step, the moves run out, as in the original. And the step is halved only a few times: from 0.4 it gets below 0.01 in six halvings.

It does not show: that halving the step always wins. With a row of 1 and 1, from 0.5 and with the same starting step of 0.4, it loses: it takes 7 rounds and the original with step 0.01 takes just one. It was already at the bottom.

## 5. The report on the two steps

I would not sign the conclusion. It compares two steps **on two different rows**. The final average surprise depends mostly on the counts of each row. In “very” almost always the same thing came next. In “too”, the cases are more spread out and no number goes much below 0.918.

The missing test is running both steps on the same row, from the same place:

| Row | Step | Stops at | Moves | Average surprise |
| --- | --- | --- | --- | --- |
| “very”, 9 and 1 | 0.05 | 0.90 | 8 | 0.469 |
| “very”, 9 and 1 | 0.01 | 0.90 | 40 | 0.469 |
| “too”, 2 and 1 | 0.05 | 0.65 | 3 | 0.919 |
| “too”, 2 and 1 | 0.01 | 0.67 | 17 | 0.918 |

The small step did not adjust worse in either. In “very” it gave the same and in “too”, a bit better. What is true is that it made more moves.

You can sign any of these, or another one that says the same:

- “Rejected. The difference in surprise comes from the rows, not from the step”.
- “The step of 0.05 is authorized because it costs fewer moves and in these two rows it loses at most 0.001 of surprise. Not because it adjusts better”.
- “Pending until both steps are tried on the same rows”.

If you approved 0.05 looking only at the table in the report, the decision may turn out well, but the reason the report gives does not support it.

It is also true that two rows are few to decide on “the whole table”. It is a valid objection. On its own, it does not find the fault in the comparison.

It does not show: which step is right for the rows that were not tried.

The cases, the data and the programs are our own.
