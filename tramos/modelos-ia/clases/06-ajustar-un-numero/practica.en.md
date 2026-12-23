---
original: 64523471a368
---
# Five moves by hand and many with a program

**Allowed help: documentation.** The three readings and the Python page on [`math.log2`](https://docs.python.org/3.14/library/math.html#math.log2). You can use a calculator to add and divide. Predictions are done without help. All cases are fictional.

**Rounding.** Work with three decimals. A difference of 1 in the last decimal is fine: it depends on when you rounded. If a neighbor ties with the place where you are, do not move.

**Where to run it.** With Python 3 installed, save the program as `adjust.py`, open a terminal in that folder and run `python3 adjust.py` (on Windows, `py adjust.py`). If you do not have it, use the console at [python.org/shell](https://www.python.org/shell/), free and with no account. Type the program there, do not paste it: the console shifts the lines by itself and the backspace key goes back four spaces. After each function, press *Enter* on an empty line. **If you cannot use either of them**, make the predictions on paper and compare with the solution, which has the outputs. Write down that you did not run it.

**If something fails:**

- `ValueError`: `math.log2` received a 0 or a negative number. Check the condition that keeps it inside.
- `IndentationError` or `SyntaxError`: count the spaces and look for the colon in the line it marks and in the one above.
- It does not end: stop it with Ctrl+C and see whether `going` ever becomes `False`.

**You can do it in two sessions.** Stop when you finish part 2.

## 1. Five moves by hand (35 min)

After “feels” came, in this order: cold, cold, hot, cold, cold, cold. p is the probability of “cold”.

| Probability | 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 | 0.50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Surprise | 3.322 | 2.737 | 2.322 | 2.000 | 1.737 | 1.515 | 1.322 | 1.152 | 1.000 |

| Probability | 0.55 | 0.60 | 0.65 | 0.70 | 0.75 | 0.80 | 0.85 | 0.90 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Surprise | 0.862 | 0.737 | 0.621 | 0.515 | 0.415 | 0.322 | 0.234 | 0.152 |

- Write the row of `counts["feels"]` and keep the counted proportion on a folded piece of paper. Do not use it until the last question.
- Predict which way p will go from 0.50 and why.
- Make five moves from 0.50 with step 0.05. Copy the table and complete it. In the first move, measure both neighbors.

| Move | p | Lower down | Where it is | Higher up | Decision |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.50 | ____ | ____ | ____ | ____ |

- How much did the average surprise go down in the first move? And in the fifth? What does that tell you?
- After five moves, did it stop? Write which calculation is missing to find out.
- Open the paper. How far is p from the counted proportion?

**To pick up later:** keep the table. It is the reference for your program.

## 2. From paper to the program (40 min)

Complete the four blanks without going back to the reading. Then compare.

```python
import math

def surprise(p):
    return ____

def average(p, cold, hot):
    total = cold * surprise(p) + hot * surprise(____)
    return total / (cold + hot)

def adjust(p, step, cold, hot):
    moves = 0
    going = True
    while going:
        best = p
        for neighbor in [round(p + step, 4), round(p - step, 4)]:
            if ____:
                if average(neighbor, cold, hot) < average(best, cold, hot):
                    best = neighbor
        if best == p:
            going = ____
        else:
            p = best
            moves = moves + 1
            print(moves, p, round(average(p, cold, hot), 3))
    return [p, moves]

counts = {"feels": {"cold": 5, "hot": 1}}
row = counts["feels"]
```

- Before adjusting anything, show `surprise` of 0.5, 0.25 and 0.85, rounded to three decimals. What do you expect? Compare with the table.
- Predict at which number it will stop from 0.50 with step 0.05 and in how many moves. Use your table.
- Add at the end `print(adjust(0.5, 0.05, row["cold"], row["hot"]))` and run it. Compare the first five lines with your table. Stop at the first difference and look for the cause.
- Why does it stop there and not at the counted proportion? Use the average surprise of the two neighbors.
- Predict and run it from 0.95 too, with the same step. Which fault does this start find that the one from 0.50 does not?

**To pick up later:** keep the program and its output. If you stop here, go on another day with part 3.

## 3. Four different steps (25 min)

The same row, now from 0.20. Put a `#` in front of the `print` that is inside `adjust`: Python skips whatever comes after a `#`.

| Step | Prediction | Stops at | Moves | Distance to the proportion |
| --- | --- | --- | --- | --- |
| 0.4 | | | | |
| 0.3 | | | | |
| 0.05 | | | | |
| 0.01 | | | | |

- Predict the 0.4 row by hand. What happens with the neighbor above after the first move?
- Run all four and complete the table.
- Someone looks at the 0.4 and 0.3 rows and says: “Large steps stop far away”. What does the 0.3 row show? Write a sentence about large steps that you would sign.
- Why does no row give the exact proportion?

**To pick up later:** keep the table.

## 4. Start with long steps and finish with short ones (30 min)

Change the program: when no neighbor improves, instead of stopping, make it **halve the step** and go on. It only stops if the step was already 0.01 or less.

- First write the change in words. Which part of `adjust` do you touch?
- Add a counter of **rounds** of the `while`, and make the function return that number too. A round that does not move p also costs: the neighbors have to be measured.
- Predict the first two places p moves to, starting from 0.20 with step 0.4. Run it and compare.
- Measure the rounds of the original program with step 0.01, from 0.20. Which of the two took fewer rounds? Which one ended up closer?
- Explain why your version also ends.

**To pick up later:** keep both versions. Use a clean sheet for the last part.

## 5. The report on the two steps (20 min)

A team adjusted two rows of the same table. This is the report:

| Row | Counts | From | Step | Stopped at | Moves | Average surprise |
| --- | --- | --- | --- | --- | --- | --- |
| “very” | “good” 9, “bad” 1 | 0.5 | 0.05 | 0.90 | 8 | 0.469 |
| “too” | “late” 2, “far” 1 | 0.5 | 0.01 | 0.67 | 17 | 0.918 |

“The step of 0.01 made more than twice as many moves and ended with almost twice the surprise. This proves that the small step adjusts worse. Let’s use 0.05 in the whole table”.

Authorize it, reject it or set a condition. Hand in what you would sign, with the test that supports it and what that test does not show.

**To pick up later:** keep your ruling before opening the solution.

The cases, the data and the programs are our own.
