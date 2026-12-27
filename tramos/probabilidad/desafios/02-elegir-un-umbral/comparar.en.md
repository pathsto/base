---
original: e2bb818ceb28
---

Part 1 has results. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

## 1. The table

| Threshold | False positives, out of 60 | False negatives, out of 20 | Cost in the hills | Cost on the plain | Both fields |
|---|---|---|---|---|---|
| 1 | 60 | 0 | 1800 | 1920 | 3720 |
| 2 | 38 | 1 | 1240 | 1256 | 2496 |
| 3 | 23 | 2 | 890 | 816 | 1706 |
| 4 | 12 | 4 | 760 | 544 | 1304 |
| 5 | 5 | 8 | 950 | 480 | 1430 |
| 6 | 1 | 13 | 1330 | 552 | 1882 |
| 7 | 0 | 20 | 2000 | 800 | 2800 |

The costs are hours per week. **If your errors do not match,** check the score equal to the threshold first: it gives an alert. **If the errors match and the costs do not,** check how many hives each one in the trial stands for:

| | Each calm hive stands for | Each hive about to swarm stands for |
|---|---|---|
| Hills | 900 ÷ 60 = 15 | 100 ÷ 20 = 5 |
| Plain | 960 ÷ 60 = 16 | 40 ÷ 20 = 2 |

One whole row, threshold 4 in the hills: 12 × 15 = 180 needless visits and 4 × 5 = 20 hives without an alert. 180 × 2 + 20 × 20 = 360 + 400 = 760.

## 2. The decision

- **Hills: threshold 4**, with 760 hours. **Plain: threshold 5**, with 480.
- **One or two?** Two thresholds take 760 + 480 = 1240 hours, plus 30 to keep them: 1270. With a single one, the best is 4, with 1304. **Two are better**, by 34 hours a week. If the difference seems small to you for the work involved, you can also recommend 4 in both fields, as long as you say it costs 34 more hours.

**To Nadia.** “It is true: with 6, 35 of 50 alerts are true, 7 out of 10. With 4, 80 of 260 are, about 3 out of 10. But with 6, 65 of the 100 hives swarm without an alert and with 4, 20 do. Those 45 cost 900 hours. Threshold 6 saves 165 needless visits, which are 330. It comes out more expensive: 1330 hours against 760.”

The percentage of true alerts only looks at the hives that got an alert. It does not count the ones that left in silence.

## 3. What would change the choice

There are many right answers. These are the edges, rounded. Only one thing changes at a time:

| Field | A lower one becomes best if… | A higher one becomes best if… |
|---|---|---|
| Hills (4) | a hive without an alert costs more than 33 hours, or more than 15 or 16 of every 100 are about to swarm | a hive without an alert costs less than 10.5 hours, or fewer than 5 or 6 of every 100 are about to swarm |
| Plain (5) | a hive without an alert costs more than 28 hours, or more than 5 or 6 of every 100 are about to swarm | a hive without an alert costs less than 12.8 hours, or fewer than 2 or 3 of every 100 are about to swarm |

If you chose the cost of the visit, the direction is reversed: a more expensive visit pushes the threshold up. To check your change, redo the calculation for your threshold and for its neighbor with the new value. You can also change what it costs to keep two thresholds: if it takes more than 1304 − 1240 = 64 hours a week, a single one is better, threshold 4.

**What it assumes.** That the microphone recognizes hives and makes mistakes in each field in the same proportion as in the trial. If there is more wind in the hills, more calm hives may get high scores. It also assumes that the rates of 10 and 4 hold for that week. And the trial had only 20 hives about to swarm: with another 20, neighboring thresholds could swap places.

## 4. How to decide

- **Objective 1, achieved:** the seven pairs of errors and the costs of both fields match, and the calculation of one row is written out.
- **Objective 2, achieved:** you say 4 and 5, you compare 1270 with 1304 (if you recommend something else, you say how many more hours it costs) and you answer Nadia with a number for cost or for hives without an alert. Your answer also says that the 7 out of 10 is true.
- **Objective 3, achieved:** your change says which one, in which direction and with what value, and your choice changes when you redo the calculation. The assumption names something about the hives, the fields or the week.

**If any is “not yet”,** fix that part. If you needed to copy, close the solution and redo it another day, without looking.

**If you use an assistant and it tells you something else,** ask it for the calculation of that threshold and compare it step by step with the whole row in part 1.

> **Source:** the case and the numbers are our own.
