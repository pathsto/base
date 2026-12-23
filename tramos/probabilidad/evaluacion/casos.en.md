---
original: c8f2cf4dc121
---

# Cases to check yourself in Probability and statistics

Two cases, each with its variant. All of them are **fictional** and none comes from the classes. Each one brings together an alert, a random draw and a report that someone else wrote.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, with paper and an ordinary calculator. Write out the calculations and full sentences, and keep them.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Look only at the new data.** It's the first paragraph of “To compare”. Cover the rest. Write down whether it fits your prediction and where the difference comes from.
4. **Compare and tick.** Read the rest and tick the [checklist](lista.en.md) with your sentence or your calculation next to each box.
5. **Another day, the variant.** Without looking at your earlier answers, solve the variant of the same case (A2 or B2) and repeat steps 2 to 4. It measures the same things in a different situation: don't expect the same answer.

Allow about an hour and a quarter to answer and another half hour to compare and tick. You can take a break between the two. If you need to stop earlier, do it after question 2 or question 4, without looking at “To compare”. That is an estimate: we haven't measured it with students yet. If it takes you longer, finish anyway, because time isn't assessed.

**The alert rule.** In all four cases there is an alert if the score is **greater than or equal to the threshold**. The cost of an error is how much more it costs than getting it right. “The best choice” means the one that costs least among the options given.

**Rounding.** Round percentages to the nearest whole number, or to one decimal if you prefer, and only at the end. A one-point difference due to rounding doesn't count as an error. Building the table with another total (1,000 instead of 10,000, for example) is also valid: the percentages and which option costs least have to match.

**Your answer can be different from the one written here.** “To compare” shows one way. **Must be there** marks what has to appear, in other words or with another calculation.

If a criterion is left at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.en.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

---

## Case A · The farm eggs

A farm collects 10,000 eggs a day. A machine shines a light through them and gives each one a score from 0 to 10: the higher the score, the more it looks like a cracked egg. If the score reaches the threshold, the machine sets the egg aside and a person checks it by hand. Today the threshold is 5.

**The test.** To see how well it works, the farm gathered 200 cracked eggs and 200 sound ones, already checked, and ran them through the machine.

| Threshold | Set aside, out of the 200 cracked | Set aside, out of the 200 sound |
|---|---|---|
| 3 | 190 | 60 |
| 5 | 160 | 16 |
| 8 | 100 | 2 |

On an ordinary day, 5 out of every 100 eggs are cracked. Checking a sound egg by hand costs 1 peso. A cracked egg that isn't set aside costs 10.

**The boxes.** The farm promised the shops that at most 4 out of every 100 boxes arrive with a broken egg. From the thousands it delivered in May, it drew 150 at random and opened them on arrival. In 9 there was a broken egg: 6%. The 95% interval, resampling those 150, goes from 2.7% to 10%.

**The padded cardboard.** In March, the farm sent padded boxes to the shops that asked for them. Almost all of them were in the village, ten minutes away. The others got ordinary boxes, and almost all of them are in the city, three hours away by road. A broken egg turned up in 6 of the 300 padded boxes and in 35 of the 500 ordinary ones. The manager wrote this report:

> “In March, 2 out of every 100 padded boxes and 7 out of every 100 ordinary ones arrived with a broken egg. Among all the boxes that month, it was about 5 out of every 100. Padded cardboard prevents 5 breakages per 100 boxes. If we use it in all of them, 2 out of every 100 will arrive with a broken egg in the city too.”

1. **The alert table.** Build the table for an ordinary day with threshold 5. The person who runs the machine says: “It catches 80 out of every 100 cracked eggs. So, out of every 100 it sets aside, 80 are cracked.” Reply with a calculation and write down what it assumes.
2. **The threshold.** Which of the three is the best choice on an ordinary day? The manager proposes 3, because it cost least in the test. Show the costs, reply to the manager and say which figure would have to change, and in which direction, for you to choose another.
3. **The interval.** Write down what is known about the May boxes. A shop says: “6% arrived in bad shape, so the 4% promise is false.” Is the shop right? Can you claim, with that same confidence, that it was no more than 12 out of every 100?
4. **The report.** Copy one conclusion the data support and one they don't, each with the figure that shows it. Rewrite the second in a form you could sign, and say what would have to be done to find out whether it's true.
5. **Predict a change.** The farm fixes the trays and now 1 out of every 100 eggs is cracked. The machine and threshold 5 are the same. **Before calculating**, write what will happen to the share of eggs set aside that really are cracked: which way it moves, roughly how much and why. Then do the calculation. “To compare” has what was counted one day.

### To compare (A)

**The new data.** One day, after the fix, the machine set aside 851 of the 10,000 eggs. Of those, 77 were cracked: 9%. Does it fit your prediction and your calculation? Write it down and explain the difference. **Stop here** before reading on.

- **The alert table.** Out of 10,000 eggs, 500 are cracked and 9,500 are sound. In the test, threshold 5 set aside 160 of 200 cracked eggs (80%) and 16 of 200 sound ones (8%).

  | | Cracked | Sound | Total |
  |---|---|---|---|
  | **Set aside** | 400 | 760 | 1,160 |
  | **Not set aside** | 100 | 8,740 | 8,840 |
  | **Total** | 500 | 9,500 | 10,000 |

  - Of the 1,160 set aside, 400 are cracked: **34%**. The 80% is counted among the cracked eggs, 400 out of 500.
  - It assumes that the 5 out of every 100 holds for that day and that the machine is right and wrong as often as in the test. Either one is enough.
  - **Must be there:** the four cells, 400 divided by 1,160 and one assumption.
  - **For outstanding:** of the 8,840 it doesn't set aside, 100 are cracked: 1.1%. That answers another question: how far to trust an egg that got through.
- **The threshold.** The best choice is **5**. In the test half of the eggs were cracked; on an ordinary day, 5 out of every 100. The errors have to be carried over to that day.

  | Threshold | Sound eggs set aside | Cracked eggs not set aside | Cost |
  |---|---|---|---|
  | 3 | 2,850 | 25 | 2,850 + 250 = **3,100** |
  | 5 | 760 | 100 | 760 + 1,000 = **1,760** |
  | 8 | 95 | 250 | 95 + 2,500 = **2,595** |

  - The manager's calculation is right: in the test, 3 costs 60 + 100 = 160 and 5 costs 16 + 400 = 416. But on the farm there are many more sound eggs to set aside by mistake.
  - I would switch to 3 if a cracked egg not set aside cost more than about 28 pesos, and to 8 if it cost less than about 4.40. You can also say that if cracks are much more common, it pays to lower the threshold, and if they are much rarer, to raise it.
  - **Must be there:** the two errors of each threshold on an ordinary day, the three costs and one change with its direction.
  - **For outstanding:** not using the machine costs 500 × 10 = 5,000, and checking everything by hand, 9,500 × 1 = 9,500. Threshold 5 costs less than either.
- **The interval.** With 95% confidence, between 2.7% and 10% of **all** the May boxes arrived with a broken egg.
  - The shop isn't right: the 6% is about those 150 boxes. 4 is inside the interval, so these data don't show that the promise was broken, nor that it was kept. To find out, more boxes have to be drawn.
  - You can claim that it was no more than 12 out of every 100: the whole interval is below that.
  - **Must be there:** that it's about all the boxes that month, where 4 falls and where 12 falls.
  - **For outstanding:** the interval is about May. It says nothing about another month, with another route or hotter weather.
- **The report.**
  - **Supported:** the 2 and the 7 out of every 100, because 6 out of 300 and 35 out of 500 are what was counted; and the 5 out of every 100 overall, because 41 out of 800 is 5.1%.
  - **Not supported:** “padded cardboard prevents 5 breakages” and “2 out of every 100 in the city too”. The padded boxes went to those who asked for them, almost always ten minutes away. The ordinary ones traveled for three hours. The trip explains the difference just as well as the cardboard. The last claim also takes a number that came from the village and applies it to the city.
  - **A form you could sign:** “In March, the padded boxes arrived with a broken egg less often than the ordinary ones, and almost all of them made a shorter trip. We don't know how much of that is due to the cardboard.”
  - **To find out:** choose at random which boxes are padded among those going to the city, and count the ones with a broken egg in each group.
  - **Must be there:** that the groups were already different before the cardboard, with the fact about the trip or about who asked for them.
  - **For outstanding:** I would accept that the cardboard works if, with the city boxes assigned at random, the interval for the difference left 0 out in favor of the padded ones.
- **Predict a change.** It drops a lot: there are five times fewer cracked eggs to find and almost the same number of sound ones to set aside by mistake. Out of 10,000, 100 are cracked. The machine sets aside 80 of those 100 and 792 of the 9,900 sound ones. Of 872 set aside, 80 are truly cracked: **9%**.
  - The data fit: 872 set aside were expected and there were 851; 80 cracked were expected and there were 77. Differences like these are common from one day to the next.
  - **Must be there:** that it drops, a size (from a third to about a tenth; “to less than half” also works) and the reason, written before the calculation.
  - **For outstanding:** the 80% it catches and the 8% it sets aside by mistake stay put, if the eggs are like those in the test. Or: a single day doesn't show that every day will be like that.
  - If you want to go on: with 1 out of every 100, the costs become 3,020, 992 and 599. Now 8 is the best choice.

---

## Case A2 · Variant (another day): the vineyard frosts

At a vineyard, every afternoon a program gives the coming night a score from 0 to 10: the higher the score, the more it looks like a night with frost. If the score reaches the threshold, someone stays and lights the heaters. Today the threshold is 6.

**The record.** For several springs the program ran without anyone acting on it, so what happened each night is known. There are 400 nights, and there was frost on 10 out of every 100.

| Threshold | Nights with an alert | Frosts with no alert |
|---|---|---|
| 3 | 182 | 2 |
| 6 | 66 | 10 |
| 8 | 27 | 22 |

Lighting the heaters on a night without frost costs 100 pesos. A frost with no alert costs 2,000 more than one with the heaters lit.

**The fabric.** The vineyard wants to know whether covering the rows with a fabric helps. Before testing, it wrote down that it would buy the fabric if it saved at least 8 out of every 100 rows. It assigned 240 rows at random: 120 with fabric and 120 without. After a frost, 18 with fabric and 42 without were damaged. The 95% interval for the difference goes from 9 to 31 points.

**The neighbor.** A neighbor's vineyard is on a hillside and uses another program. The neighbor's record has 200 nights: there was frost on 6, and the program gave no alert on 2 of those 6. The vineyard's co-owner wrote this report:

> “On the neighbor's hillside there was frost less often than here. Their program missed 2 frosts and ours, with threshold 6, missed 10. So theirs is better at catching frosts and we should switch. In our test with the fabric, the difference between the two groups can be attributed to the fabric.”

1. **The alert table.** Build the table for the 400 nights with threshold 6. The person who looks after the rows says: “About one out of every two alerts is true. It's like tossing a coin: the program adds nothing.” Reply with a calculation and write down what using it next spring assumes.
2. **The threshold.** Which of the three is the best choice? The co-owner says: “With 3, almost 8 out of every 10 alerts are false. Let's not even look at it.” Show the costs, reply and say which figure would have to change, and in which direction, for you to choose another.
3. **The interval.** Write down what is known about the fabric. The accountant says: “It was a single random draw and another could come out differently. We can't decide with this.” Is the accountant right? Can you be sure that it saves 20 out of every 100?
4. **The report.** Copy one conclusion the data support and one they don't, each with the figure that shows it. Rewrite the second in a form you could sign, and say what would have to be done to find out whether it's true.
5. **Predict a change.** The vineyard repeats the fabric trial with four times as many rows: 480 with fabric and 480 without, in a similar frost. **Before calculating**, write what will happen to the width of the interval and to its center: what moves, roughly how much and why. Then write between which values you expect the new interval to be. “To compare” has the one that came out.

### To compare (A2)

**The new data.** In the second trial, 77 of the 480 rows with fabric (16%) and 165 of the 480 without it (34%) were damaged. The 95% interval for the difference goes from 13 to 24 points. Does it fit your prediction? Write it down and explain the difference. **Stop here** before reading on.

- **The alert table.** There was frost on 40 nights out of 400. 10 frosts got no alert, so 30 did. There were 66 alerts: the other 36 are false.

  | | Frost | No frost | Total |
  |---|---|---|---|
  | **Alert** | 30 | 36 | 66 |
  | **No alert** | 10 | 324 | 334 |
  | **Total** | 40 | 360 | 400 |

  - 30 out of 66 alerts are true: **45%**. The “one out of every two” is fine. “Adds nothing” isn't: before the alert, there is frost on 10 out of every 100 nights; with an alert, on 45, and with no alert, on 3 (10 out of 334). A coin would give 10 out of every 100 in both cases.
  - It assumes that next spring there will be frost as often as in the record, or that the program will be right and wrong as often. One is enough.
  - **Must be there:** the four cells, 30 divided by 66, the comparison with the 10 out of every 100 (or with the nights with no alert) and one assumption.
  - **For outstanding:** of the 360 nights without frost, 36 had an alert: 10%. That answers another question: how often someone stays when there is no need.
- **The threshold.** The best choice is **3**. The false alerts come from subtracting the frosts with an alert: with 3, 182 − 38 = 144.

  | Threshold | False alerts | Frosts with no alert | Cost over the 400 nights |
  |---|---|---|---|
  | 3 | 144 | 2 | 14,400 + 4,000 = **18,400** |
  | 6 | 36 | 10 | 3,600 + 20,000 = **23,600** |
  | 8 | 9 | 22 | 900 + 44,000 = **44,900** |

  - It's true that 144 out of 182 alerts are false: 79%. But each one costs 100 pesos and each frost with no alert, 2,000. Threshold 3 gives 108 more false alerts than 6, which is 10,800 pesos, and avoids 8 frosts with no alert, which is 16,000.
  - I would switch to 6 if a frost with no alert cost less than 1,350 pesos, or if lighting the heaters cost more than about 148. You can also say that if there were frost much less often, it would pay to raise the threshold.
  - **Must be there:** the two errors of each threshold, with the false alerts separated from the total alerts, the three costs and one change with its direction.
  - **For outstanding:** not using the program and never lighting the heaters costs 40 × 2,000 = 80,000, and lighting them every night, 360 × 100 = 36,000. Threshold 3 costs less than either.
- **The interval.** With 95% confidence, the fabric prevents damage to between 9 and 31 out of every 100 rows, in rows like those and with a frost like that one.
  - The accountant is right that another draw would give another number. The interval already takes that variation into account, and all of it is above 8, the number written down beforehand. By that criterion, it's enough to buy the fabric.
  - 0 is outside too, below the interval: the data point to the fabric doing something.
  - You can't be sure of 20: that's what this trial gave, and it could be 10 or 30.
  - **Must be there:** between which values it lies, that 0 and 8 are both below the whole interval and that 20 isn't certain.
  - Someone who prefers to test it in another frost before spending can also defend that, if they say that the interval is already above 8 points and which doubt remains, such as a harder frost.
  - **For outstanding:** the 95% describes the method: if the draw were repeated many times, about 95 out of every 100 intervals would contain the real improvement. For this one alone, there is no knowing whether it is one of those.
- **The report.**
  - **Supported:** that there was frost less often on the hillside, because 6 out of 200 nights is 3% and 40 out of 400, 10%; the 2 and the 10 frosts with no alert, which are what was counted; and that the difference can be attributed to the fabric, because a random draw decided which rows had it and 0 is outside the interval.
  - **Not supported:** “theirs is better at catching frosts” and “we should switch”. It compares 2 with 10 without looking at how many frosts each one had. The neighbor's program missed 2 out of 6, a third, and the vineyard's, 10 out of 40, a quarter. With 6 frosts you can't say that theirs is worse either.
  - **A form you could sign:** “The neighbor's program missed 2 out of 6 frosts and ours, 10 out of 40. With so few frosts on the hillside we don't know which one is better at catching them.”
  - **To find out:** run both programs in the same vineyard and on the same nights, and count how many frosts each one catches and how many false alerts it gives.
  - **Must be there:** that you have to divide by the frosts in each place.
  - **For outstanding:** I would accept that the neighbor's is better at catching them if, on the same nights and with many more frosts, it missed a smaller share and the interval for the difference left 0 out.
- **Predict a change.** The width drops to about half, because with four times as many rows the variation is divided by the square root of 4, which is 2. The center may move a little either way, and there's no telling which. The interval was 22 points wide and would now be about 11: if the difference were 20 again, it would go from 14 or 15 to 25 or 26.
  - The data fit: it goes from 13 to 24, it's 11 wide, and the center moved from 20 to 18.
  - **Must be there:** that it narrows to about half, with the reason, written before seeing the data. An expected interval with another center is valid if it's about 11 points wide.
  - **For outstanding:** more rows don't change which vineyard or which kind of frost the data are about. Or: there was no guarantee that the new one would fall entirely inside the earlier one.

---

## Case B · The loaned pianos

A foundation loaned 1,000 pianos to families' homes. Once a month, each family plays a few keys and an app gives the piano a score from 0 to 10: the higher the score, the more it sounds like a piano that is out of tune. If the score reaches the threshold, the app gives an alert and the tuner visits. Today the threshold is 6.

**The check.** In April the tuner checked all 1,000 pianos, whether or not the app gave an alert. Out of every 100, 30 were out of tune.

| Threshold | Alerts, out of every 100 out of tune | Alerts, out of every 100 in tune |
|---|---|---|
| 4 | 90 | 40 |
| 6 | 80 | 10 |
| 9 | 50 | 2 |

Sending the tuner to a home where the piano is in tune costs 40 pesos. A piano that is out of tune and gets no alert stays that way until the following month, and that costs 10.

**The humidifier.** It's a device that keeps the humidity inside the piano steady. The foundation wrote down that it would buy one for every piano if it made a piano stay in tune, on average, at least 14 days longer. It assigned 64 pianos at random: 32 with a humidifier and 32 without. They stayed in tune 97 days on average with the device and 88 without it. The 95% interval for the difference goes from −4 to 22 days.

**The strings.** During the year a string broke in 50 of the 1,000 pianos, and in none of them more than one. There is a stove in 600 homes; in the other 400, there isn't. Of the 50 pianos with a broken string, 30 are in homes with a stove. The treasurer wrote this report:

> “During the year a string broke in 5 out of every 100 pianos. Of the pianos with a broken string, 6 out of every 10 are in homes with a stove. The heat from the stove breaks the strings. If next year we only lend to homes without a stove, a string will break in fewer than 5 out of every 100.”

1. **The alert table.** Build the table for the 1,000 pianos with threshold 6. The director says: “Most of the pianos are in tune, so most of the alerts must be false.” Reply with a calculation and write down what using it next month assumes.
2. **The threshold.** Which of the three is the best choice? The director says: “Threshold 9 misses half of the pianos that are out of tune. It's the worst one.” Show the costs, reply and say which figure would have to change, and in which direction, for you to choose another.
3. **The interval.** Write down what is known about the humidifier. Someone says: “0 is inside. That proves it doesn't work.” Are they right? Can you claim that it falls short of one more month, 30 days?
4. **The report.** Copy one conclusion the data support and one they don't, each with the figure that shows it. Rewrite the second in a form you could sign, and say what would have to be done to find out whether it's true.
5. **Predict a change.** After a very humid summer, 60 out of every 100 pianos are out of tune. The app and threshold 6 are the same. **Before calculating**, write what will happen to the share of alerts that are true: which way it moves, roughly how much and why. Then do the calculation. “To compare” has what the tuner found.

### To compare (B)

**The new data.** That month the app gave an alert for 512 of the 1,000 pianos. The tuner found 470 of them out of tune: 92%. Does it fit your prediction and your calculation? Write it down and explain the difference. **Stop here** before reading on.

- **The alert table.** Out of 1,000 pianos, 300 are out of tune and 700 are in tune.

  | | Out of tune | In tune | Total |
  |---|---|---|---|
  | **Alert** | 240 | 70 | 310 |
  | **No alert** | 60 | 630 | 690 |
  | **Total** | 300 | 700 | 1,000 |

  - 240 out of 310 alerts are true: **77%**. It's true that most of the pianos are in tune, 700 out of 1,000. But the app gives a wrong alert for few of them, 70, and finds 240 of the others. Whether most of the alerts are false depends on two things: how many cases there are and how often it's wrong.
  - It assumes that next month 30 out of every 100 will be out of tune, or that the app is right and wrong as often as in April. One is enough.
  - **Must be there:** the four cells, 240 divided by 310 and one assumption.
  - **For outstanding:** of the 690 pianos with no alert, 60 are out of tune: 8.7%. That answers another question: how far to trust the app's silence.
- **The threshold.** The best choice is **9**.

  | Threshold | Unneeded visits | Out of tune with no alert | Cost |
  |---|---|---|---|
  | 4 | 280 | 30 | 11,200 + 300 = **11,500** |
  | 6 | 70 | 60 | 2,800 + 600 = **3,400** |
  | 9 | 14 | 150 | 560 + 1,500 = **2,060** |

  - The director is right that 9 misses half: 150 out of 300. But each one costs 10 pesos and each unneeded visit, 40. Going from 6 to 9 leaves 90 more with no alert, which is 900 pesos, and avoids 56 visits, which is 2,240.
  - I would switch to 6 if a piano that is out of tune with no alert cost more than about 25 pesos, or if an unneeded visit cost less than about 16. You can also say that if many more pianos went out of tune, it would pay to lower the threshold.
  - **Must be there:** the two errors of each threshold, the three costs and one change with its direction.
  - **For outstanding:** not using the app, and sending nobody, costs 300 × 10 = 3,000. With today's threshold, 6, the app costs more than not using it. Sending the tuner to every home costs 700 × 40 = 28,000.
- **The interval.** With 95% confidence, the effect of the humidifier goes from staying in tune 4 days less to staying in tune 22 days more, on average.
  - They aren't right. 0 is inside, and so is 14, the number written down beforehand. It may do nothing or it may do enough: these data aren't enough to know. More pianos have to be drawn before buying one for every piano or ruling it out.
  - You can claim that it falls short of 30 more days: the interval ends at 22.
  - **Must be there:** that it's about a difference between averages, that 0 and 14 are inside, and that 30 is outside.
  - **For outstanding:** the interval is about the months of the trial. At another time of year, with different humidity, the device could help more or less.
- **The report.**
  - **Supported:** the 5 out of every 100, because 50 out of 1,000 is 5%; and the 6 out of every 10, because it's 30 out of 50.
  - **Not supported:** “the heat from the stove breaks the strings” and “a string will break in fewer than 5 out of every 100”. There is a stove in 600 of the 1,000 homes, also 6 out of every 10. With a stove, a string broke in 30 out of 600 pianos and without one, in 20 out of 400: 5% in both groups.
  - **A form you could sign:** “A string broke in 5% of the pianos, with a stove and without one. These data don't point to the stove.”
  - **To find out:** compare homes that are alike in everything else, with a stove and without one. Better still, choose at random, among the homes with a stove, which ones move the piano away from it, and count the broken strings in each group.
  - **Must be there:** the 30 out of 600 against the 20 out of 400, or that homes with a stove are 6 out of every 10 overall.
  - **For outstanding:** I would accept that the stove breaks strings if, in that draw, fewer broke in the homes that moved the piano away and the interval for the difference left 0 out.
- **Predict a change.** It goes up, and it can't go up much, because it was already at 77 and the ceiling is 100. There are twice as many pianos out of tune to find and fewer in tune to get wrong. Out of 1,000, 600 are out of tune. The app gives an alert for 480 of those 600 and for 40 of the 400 in tune. Of 520 alerts, 480 are true: **92%**.
  - The data fit: 520 alerts were expected and there were 512; 480 true ones were expected and there were 470.
  - **Must be there:** that it goes up, a size (something between 80 and 100) and the reason, written before the calculation.
  - **For outstanding:** the 80 and the 10 out of every 100 stay put, if the humid summer doesn't change how the app listens. Or: a single month doesn't show that every summer will be like that.
  - If you want to go on: with 60 out of every 100, the costs become 7,000, 2,800 and 3,320. Now 6 is the best choice.

---

## Case B2 · Variant (another day): the old newspapers

An archive is turning pages of old newspapers into text. A program reads each page and gives it a doubt score from 0 to 10: the higher the score, the more it looks like a misread page. If the score reaches the threshold, it gives an alert and a person rereads the whole page. Today the threshold is 7.

**The check.** The archive has 10,000 pages a month. In a complete check, the program had misread 20 out of every 100.

| Threshold | Alerts, out of every 100 misread | Alerts, out of every 100 read correctly |
|---|---|---|
| 4 | 90 | 25 |
| 7 | 60 | 5 |
| 9 | 30 | 1 |

Rereading a page that was fine takes 5 minutes. A misread page with no alert ends in a complaint. Nobody has measured how long that takes: depending on whom you ask, **between 5 and 10 minutes** on average.

**The lamp.** The archive wants to know whether a new lamp improves the reading. It's expensive, and the archive wrote down that it would buy one for every desk if it prevented at least 10 misread pages out of every 100. It assigned 4,000 pages at random: 2,000 with the new lamp and 2,000 with the usual one. The program misread 340 with the new one (17%) and 400 with the usual one (20%). The 95% interval for the difference goes from 0.7 to 5.4 points.

**The people who reread.** There are 16 of them. One week, each one reread 50 pages assigned at random, and someone else counted how many still had an error. On average it was 5 pages out of the 50. Sol had 1, the lowest number of all. The coordinator wrote this report:

> “That week, each person left an error in 1 out of every 10 pages, on average. Sol left the fewest pages with errors. Sol makes five times fewer mistakes than the average. If we give Sol 500 pages next month, about 10 will be left with errors.”

1. **The alert table.** Build the table for one month with threshold 7. An archivist says: “The program misses 40 out of every 100 misread pages. In other words, out of every 100 pages with no alert, 40 are wrong.” Reply with a calculation and write down what using it next month assumes.
2. **The threshold.** Which of the three is the best choice? The archivist says: “Nobody has measured how long a complaint takes, but we can choose anyway.” Is the archivist right? Show the costs and say which figure would have to change, and in which direction, for you to choose another.
3. **The interval.** Write down what is known about the lamp. Someone says: “0 is outside, so the lamp works. Let's buy it for every desk.” Which part is right and which isn't?
4. **The report.** Copy one conclusion the data support and one they don't, each with the figure that shows it. Rewrite the second in a form you could sign, and say what would have to be done to find out whether it's true.
5. **Predict a change.** Another archive, with similar newspapers, tests the same lamp with four times fewer pages: 500 with the new one and 500 with the usual one. **Before calculating**, write what will happen to the width of the interval: which way it moves, roughly how much and why. Then write between which values you expect it to be if the difference is about 3 points again, and which of the two things you knew about the lamp would be lost. “To compare” has the one that came out.

### To compare (B2)

**The new data.** At the other archive, the program misread 86 of the 500 pages with the new lamp (17.2%) and 101 of the 500 with the usual one (20.2%). The 95% interval for the difference goes from −1.8 to 7.8 points. Does it fit your prediction? Write it down and explain the difference. **Stop here** before reading on.

- **The alert table.** Out of 10,000 pages, 2,000 are misread and 8,000 are read correctly.

  | | Misread | Read correctly | Total |
  |---|---|---|---|
  | **Alert** | 1,200 | 400 | 1,600 |
  | **No alert** | 800 | 7,600 | 8,400 |
  | **Total** | 2,000 | 8,000 | 10,000 |

  - Of the 8,400 pages with no alert, 800 are wrong: **9.5%**, about 10 out of every 100. The 40 out of every 100 is counted among the misread pages, 800 out of 2,000.
  - It assumes that next month 20 out of every 100 will be misread, or that the program's doubts work as they did in the check. One is enough.
  - **Must be there:** the four cells, 800 divided by 8,400 and one assumption.
  - **For outstanding:** of the 1,600 alerts, 1,200 are true: 75%. That answers another question: how many of the pages that get reread were wrong.
- **The threshold.** The best choice is **7**, with any value between 5 and 10 minutes.

  | Threshold | Unneeded rereads | Misread with no alert | At 5 minutes | At 10 minutes |
  |---|---|---|---|---|
  | 4 | 2,000 | 200 | 10,000 + 1,000 = **11,000** | 10,000 + 2,000 = **12,000** |
  | 7 | 400 | 800 | 2,000 + 4,000 = **6,000** | 2,000 + 8,000 = **10,000** |
  | 9 | 80 | 1,400 | 400 + 7,000 = **7,400** | 400 + 14,000 = **14,400** |

  - The archivist is right: the exact number isn't needed. 7 costs less at both ends, and in between too, because each cost rises steadily with the minutes.
  - I would switch to 4 if a complaint took more than about 13 minutes, and to 9 if it took less than about 3. You can also say that if there were many more misread pages, it would pay to lower the threshold.
  - **Must be there:** the two errors of each threshold, the costs at 5 and at 10, and one change with its direction.
  - **For outstanding:** not using the program and rereading nothing costs 2,000 complaints: 10,000 minutes if they take 5 and 20,000 if they take 10. Rereading everything costs 8,000 × 5 = 40,000. At both ends, 7 costs less.
- **The interval.** With 95% confidence, the new lamp prevents between 0.7 and 5.4 misread pages out of every 100.
  - It's right that the lamp improves the reading: 0 is outside, and since there was a random draw it can be attributed to the lamp. It isn't right about buying it: the interval ends at 5.4 and the number written down was 10. The improvement is too small for what it costs.
  - **Must be there:** between which values it lies, that 0 is outside and that 10 is too, above it.
  - **For outstanding:** the interval is about this archive's pages. With more worn newspapers or another typeface, the lamp may do better or worse.
- **The report.**
  - **Supported:** the 1 out of every 10, because 5 out of 50 is 10%; and that Sol left the fewest, because that's what was counted.
  - **Not supported:** “makes five times fewer mistakes” and “about 10 will be left with errors”. Sol was picked for being the best of 16 in a single week. Even if all 16 people were equally likely to make mistakes, in 1 out of every 10 pages, someone would have 1 or fewer in about 42 out of every 100 weeks. The usual thing is for the following week to be closer to the average.
  - **A form you could sign:** “Sol had the best week in the group. With 50 pages we don't know whether Sol makes fewer mistakes than the rest, or how many fewer.”
  - **To find out:** give Sol new pages, chosen at random, and count Sol's errors along with those of other people in the same weeks.
  - **Must be there:** that it's a single week, or few pages, and that Sol was picked for coming first out of 16. One of the two reasons, explained, is enough.
  - Sol may really be better. The data don't rule it out: what they don't support is the size.
  - **For outstanding:** I would accept the “five times fewer” if, over many new pages, Sol left errors in about 2 out of every 100 and the rest, in about 10.
- **Predict a change.** The width goes up to about double, because with four times fewer pages the variation is multiplied by the square root of 4, which is 2. It was 4.7 points wide and would now be about 9 or 10: with a difference of 3, it would go from about −2 to about 8. With 0 inside, you can no longer say that it improves the reading. You could still say that it falls short of 10.
  - The data fit: it goes from −1.8 to 7.8 and is 9.6 wide. The difference came out almost the same, 3 points. It could have been quite different.
  - **Must be there:** that it widens to about double, with the reason, and that 0 ends up inside, written before seeing the data.
  - **For outstanding:** this result doesn't contradict the first one or show that the lamp fails at the other archive. Or: the width changed, and the 10 points that mattered stay put, because they don't depend on the sample.

---

> Fictional cases written for Paths To, under the same license as the rest of the material (CC BY-SA 4.0). A program of our own calculated the intervals, with 10,000 resamples of each group.
