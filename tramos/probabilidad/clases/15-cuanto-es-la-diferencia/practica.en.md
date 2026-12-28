---
original: a5d44766a71b
---
# From a thousand differences to a decision (89 min)

Without the optional parts, the practice adds up to 89 minutes, in parts 1, 2, 3, 6 and 7. Parts 4 and 5 and a section at the end of part 3 are **optional** and add 71. You can do the rest of the class in full without them.

**Help allowed: no help to calculate, decide and write.** You can use a calculator and look things up in your spreadsheet's documentation. If you read a source in another language, a dictionary or a translator is fine. All the cases are **fictional**. You can take a break between parts. If you do it in two sessions, a good place to stop is the end of part 3.

**What you need:** paper and two bags. The spreadsheet is used only in the optional section in part 3 and in part 4, which also has a way out on paper.

## 1. Before the data (14 min)

An alarm company looks after thousands of homes. Many false alarms come from people who don't know how to turn it off in time. It has two ways of teaching it: the usual explanation and a new, longer one. It wants to draw lots to decide which one each home gets and count in how many there was **any** false alarm during the first month.

- The new explanation costs 1,500 pesos more per home.
- Each home with false alarms costs the company 10,000 pesos that month.

**Don't look at part 2 yet.**

1. How many homes with false alarms does it have to avoid, out of every 100, to pay for the new one? Write the calculation: that's the difference that matters.
2. Note a reason that isn't money and that could raise or lower that number.
3. Write what you'd do if the interval fell entirely below that number and what you'd do if the number were inside it.

**To pick up later:** keep the number, its criterion and the two decisions.

## 2. Two bags (25 min)

The company tossed a coin for each of 45 homes. 25 came out for the usual explanation and 20 for the new one:

| | With any false alarm | Total |
|---|---|---|
| Usual explanation | 16 | 25 |
| New explanation | 6 | 20 |

1. Calculate the difference in points, **usual minus new**. A positive number favors the new one. Why doesn't it work to subtract 16 − 6?
2. **Before drawing slips**, note between which differences you think the 95% interval will fall.
3. Number slips of paper from 1 to 25 for the first bag. Numbers 1 to 16 are homes with a false alarm. For the second, from 1 to 20; the homes with a false alarm are 1 to 6.
4. Draw one from the first bag, note the number, **put it back** and mix. Do it 25 times and count how many go from 1 to 16. Then do it 20 times with the second and count how many go from 1 to 6.
5. Turn both counts into percentages and subtract. That's **one** resampled difference. Complete three with the first two below.

Don't redo a resample because it looks odd to you. If you have no way to draw at random, use these three, drawn by a program:

```
A usual:    5  2 10 22  2 25 15 22  6  1  8 15 21 17  8 22  6  7  1 21  7 18  5 25 22
A new:      1  3 16 15 15 10 20  5  2 16 16 20  3 20  4 14  6 16  5 13

B usual:   13  9  2 16 15  8  9 13 14 13 23  4  1 18 23 22 25 23 18  4 25 23 14  2 22
B new:     19 11 11  1  4 20  1 19 20 19 11 16 10  8 19  6 19 20  7 13

C usual:   18  3 13 15 17  2  5 11 25 17 18  9 11 21 21  4  7  1  9 20 23 12 13 14 22
C new:     16  3  1  7  1 18  8 14 17 10  4 12  1  3  2 10 11 20 15 17
```

**To pick up later:** keep the three differences and your prediction.

## 3. A thousand differences (20 min)

A program made 1,000 differences like yours and sorted them. Remove the lowest 25 and the highest 25: what is left goes from one end of the 95% interval to the other.

| Difference in points | 2 or less | 3 | 4 | 5 to 60 | 61 | 62 or more |
|---|---|---|---|---|---|---|
| Resamples | 20 | 4 | 3 | 946 | 6 | 21 |

With your interval, answer for the company:

1. Does it contain 0? Does it contain the difference you set in part 1?
2. What do you recommend? Say how much it could lose if you're wrong.
3. Someone proposes this notice: “The new explanation avoids 34 homes with false alarms out of every 100”. Correct it.

**To pick up later:** keep the interval and the three answers.

### Optional: build the spreadsheet (25 min)

**This part is optional.** If you skip it, you don't draw a thousand differences of your own. The table above gives the same interval: go to part 6, or to part 4 if you want to do it.

We use LibreOffice Calc, which is free. Cells are named with the column letter and the row number: B1 is in column B, row 1. Every formula starts with `=`. We write the formulas with commas between the arguments and a decimal point. Depending on your settings, you may need semicolons between the arguments and a decimal comma: `0,025`.

| Cell | What to type |
|---|---|
| A1 and B1 | `alarms, usual` and `16` |
| A2 and B2 | `homes, usual` and `25` |
| A3 and B3 | `alarms, new` and `6` |
| A4 and B4 | `homes, new` and `20` |
| D5 | `=IF(RANDBETWEEN(1,$B$2)<=$B$1,1,0)` |
| AC5 | `=IF(RANDBETWEEN(1,$B$4)<=$B$3,1,0)` |
| A5 | `=100*SUM(D5:AB5)/$B$2-100*SUM(AC5:AV5)/$B$4` |

D5 draws a slip from the first bag and writes 1 if that home had a false alarm. AC5 does the same with the second. A5 turns both counts into percentages and subtracts them. The `$` signs make each formula keep looking at the same cells when you copy it.

1. Copy D5. In the **Name Box**, to the left of the formula bar, type `D5:AB1004`, press Enter and paste. If it warns you that there's already data there, accept: it's the cell you copied. That's 25 columns, one per home in the first bag.
2. Copy AC5 and paste it into `AC5:AV1004`. That's 20 columns, the ones for the second.
3. Copy A5 and paste it into `A5:A1004`. Column A has the 1,000 differences.
4. **Fix them.** Random numbers are drawn again every time the sheet recalculates. Copy `A5:A1004`, go to B5 and choose Edit ▸ Paste Special ▸ Paste Special. Leave “Numbers” checked and uncheck “Paste all” and “Formulas”. Now B doesn't change. It's normal for A to keep changing and no longer match B.
5. Type the three calculations:

| Cell | What to type |
|---|---|
| D1 | `=PERCENTILE(B5:B1004,0.025)` |
| D2 | `=PERCENTILE(B5:B1004,0.975)` |
| D3 | `=AVERAGE(B5:B1004)` |

6. D3 is a control: it has to be close to 34, between 32 and 36. If it's close to 0 or to −34, check which columns A5 adds up and in which order it subtracts.
7. D1 and D2 are the ends of the interval. Round them to the nearest point.

**If something fails.** If the sheet doesn't recognize a function, your program may use names in another language: look for the function in its help. If it marks an error in the formula, change the separators. In Excel the names are the same, and to fix the numbers you use Paste Special ▸ Values. If it hasn't worked after 25 minutes, leave it: you already have the interval from the table.

**To pick up later:** keep the spreadsheet and its interval. Compare it with the one from the table: it may differ by a few points.

## 4. Optional: two averages (31 min)

**This part is optional.** If you skip it, you don't see the same method with averages instead of percentages. The decision is made the same way, and you'll practice it in part 6: go to that part.

**Before you see the data.** You're going to compare two routes for a courier service, the usual one and a new one. Write how many minutes saved per delivery would make you change routes and why. There's no correct number.

The courier service drew lots to split 30 deliveries between the two routes. It measured the minutes until delivery:

```
usual:   22 23 24 25 26 27 28 29 30 32 33 35 37 38 41     average 30
new:     25 25 26 26 27 28 28 29 29 29 30 31 32 34 36     average 29
```

1. Go back to the minutes you just wrote. If you'd change them now, note the new number separately and say that you chose it after seeing the data.
2. Open a new sheet. Type `usual` in A1 and `new` in B1. Put the 15 usual times in A2 to A16 and the 15 new ones in B2 to B16.
3. Type these formulas:

| Cell | What to type |
|---|---|
| D2 | `=SMALL($A$2:$A$16,RANDBETWEEN(1,15))` |
| S2 | `=SMALL($B$2:$B$16,RANDBETWEEN(1,15))` |
| C2 | `=AVERAGE(D2:R2)-AVERAGE(S2:AG2)` |

D2 picks a position at random, from 1 to 15, and brings the time in that position from smallest to largest: it's drawing a slip and putting it back. Here each slip has a number instead of a mark. In the usual list, if 3 comes up, it brings 24. In the new one, positions 8, 9 and 10 bring 29: they're three different slips with the same number.

4. Paste D2 into `D2:R1001`, S2 into `S2:AG1001` and C2 into `C2:C1001`.
5. Fix column C: copy `C2:C1001` and do the paste special of numbers right there.
6. In A19 put `=PERCENTILE(C2:C1001,0.025)`; in A20, `=PERCENTILE(C2:C1001,0.975)`; in A21, `=AVERAGE(C2:C1001)`, which has to be close to 1.
7. Write the interval with one decimal. What does a negative number say? Where do 0 and the minutes you wrote fall? What do you do?

**If something fails.** If it warns you when pasting that there's already data there, accept. A21 has to be between 0.8 and 1.2. If it's close to −1, you subtracted the other way round; if it's close to 0, D2 and S2 look at the same list. If it hasn't worked after 15 minutes, go on with the lists below.

**Without a spreadsheet.** From another 1,000 differences, these are the 30 lowest and the 30 highest, sorted from each end:

```
lowest:    -4.73 -4.13 -4.07 -3.87 -3.87 -3.33 -3.27 -3.20 -3.20 -3.13
           -3.13 -3.13 -3.00 -3.00 -2.87 -2.87 -2.80 -2.73 -2.67 -2.67
           -2.60 -2.60 -2.60 -2.53 -2.53 -2.47 -2.47 -2.47 -2.40 -2.33
highest:    6.73  6.20  6.07  6.07  6.00  5.93  5.87  5.73  5.53  5.33
            5.27  5.13  4.87  4.87  4.80  4.80  4.80  4.67  4.67  4.60
            4.53  4.53  4.53  4.47  4.47  4.40  4.33  4.33  4.27  4.27
```

**To pick up later:** keep your number, the interval and the decision.

## 5. Optional: what it takes to find a difference (15 min)

**This part is optional.** If you skip it, you don't read about statistical power in another source. The third reading already gives the idea: go to part 6.

Choose **one** of these texts. The code and the formulas can be skipped.

- [Chapter 10 of Poldrack's book](https://statsthinking21.github.io/statsthinking21-core-site/ci-effect-size-power.html): the start of §10.2, before §10.2.1, and §10.3 up to the list of three factors.
- [“Statistical power” from Statistics Done Wrong](https://www.statisticsdonewrong.com/power.html), up to just before “The wrong turn on red”. It says that with 10 tosses there would be a 20% chance of discovering the rigged coin. That number is close to what you get by calling it rigged with 8 heads or more, or with 2 or fewer, which a fair coin does in 11 out of every 100 batches. With the 5% limit the text announces, it takes 9 or 10 heads, or 0 or 1, and the chance drops to about 5%. The idea doesn't change.

Answer: what makes it easier to find a difference? An interval goes from −2.5 to 4.4 minutes, like the one in part 4. What would you say to someone who reads it and concludes “both routes take the same time”? If the page doesn't open, use the third reading.

**To pick up later:** keep both answers.

## 6. Three reports (25 min)

In all three, lots were drawn and the difference that matters was written down beforehand. The intervals are 95% intervals, and the calculations are done correctly. For each one, write whether you accept the conclusion, what can be claimed and what you'd do.

- **A. A laundry.** It tested a new message with 80 customers, 40 and 40. 18 came back with the new one and 12 with the old one: 15 points. The interval goes from −7.5 to 35. 10 points mattered to it. The report says: “The interval contains 0: both messages do the same. We consider the matter closed”.
- **B. A transport card.** It tested a new screen with 8,000 people, 4,000 and 4,000. 2,760 finished topping up with the new one and 2,640 with the old one: 3 points. The interval goes from 1 to 5. 6 points mattered to it, because changing all the machines is expensive. The report says: “The interval leaves 0 outside, so the improvement is real. We're changing them all”.
- **C. An athletics club.** It tested a new plan with 200 people, 100 and 100. 66 finished it with the new one and 50 with the old one: 16 points. The interval goes from 3 to 30. 10 points mattered to it. The report says: “The improvement was 16 points and we asked for 10. It's proven to be worth it”.

**To pick up later:** keep what you decided for each report and why.

## 7. Compare (5 min)

On the site, paste the three differences by hand, the interval and your decision from part 3 and what you wrote about the three reports. If you did part 4, add that interval and that decision. Mark the report you're least sure about and write why. Then open the solution and compare.

> **Source:** the method of resampling each group is adapted from [Introduction to Modern Statistics, §§17.2 and 20.2](https://openintro-ims.netlify.app/inference-two-props), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: our own cases and our own spreadsheet. The LibreOffice help covers [`RANDBETWEEN`, `SUM` and paste special](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), [`IF`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060105.html), [`SMALL`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060183.html) and [`PERCENTILE` and `AVERAGE`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060184.html). The cases and their numbers are our own.
