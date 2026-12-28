---
original: a68419e959d4
---
# Twelve out of forty, and zero out of forty (145 min)

Without the optional readings, the practice adds up to 145 minutes. There are two short **optional** readings, at the end of parts 1 and 3, which add 10. You can do the rest of the class in full without them.

**Help allowed: no help to calculate, decide and write.** You can use a calculator and look things up in your spreadsheet's documentation. If you read a source in another language, a dictionary or a translator is fine. All the cases are **fictional**. You can take a break between parts. If you do it in two sessions, a good place to stop is the end of part 2.

**The case.** A bus line made thousands of trips last month. Someone drew 40 at random and looked at the records: **12 arrived late**, 30%. You want to say something about all the month's trips.

**What you need:** paper, scissors, a bag and a spreadsheet. We use LibreOffice Calc, which is free. If you can't use one, part 2 has a way out on paper.

## 1. Resamples by hand (25 min)

Go back to “What it assumes”, from the first reading, and note what the method assumes about the sample.

1. Number 40 slips of paper from 1 to 40, one per trip. Trips 1 to 12 are the ones that arrived late.
2. **Before drawing**, note between which numbers you think your counts will fall.
3. Draw a slip, note the number, **put it back** and mix. Do it 40 times. That's one resample. Count how many numbers go from 1 to 12.
4. Make another resample, so you have two. Complete four counts with the first two below. If you like, do all four yourself.
5. In one of your resamples, look for a repeated number and one that didn't come up. What would happen to the count if you didn't put the slips back?

Don't throw away a resample because it looks odd. If you can't draw, use these four, drawn by a program:

```
A: 21 10 26  4  5 35  7 24 38  4 33 14  3  6 28 27  5 16  6 36
   28  4 37  8 15 38  4 37 38 26  4 15  3 36  9 19 27 10 35  8
B: 37 20 36 12  7 38 37 13 24  7 36  5 37  4 40 14 32 35 28 21
   30 38 30 24 20 16 12 16  6 37 20 34 32 22 29 19 39  5  8 33
C: 27 11 22 10 32 27  3  5 36 37 21 22 23 39 32 38 30  5  6 18
   31  5  4 20 37 29 19 25 23  2 30 23 11 40  8 32  4 14 19  9
D: 16 26 26 32  6 11 29 26 36 18  9 28 36 18 27 23 25 15 10  6
   12 10 15 15  1 32 38 12 17 19  1 10 27 35 24 40 37 21  9 33
```

**To pick up later:** keep the four counts and your prediction.

### Optional: read Poldrack (5 min)

**This part is optional.** If you skip it, you don't see someone else explain what the method assumes. The first reading already says it: go to part 2.

Read the second paragraph of §8.5.1 of [Statistical Thinking for the 21st Century](https://statsthinking21.github.io/statsthinking21-core-site/resampling-and-simulation.html), by Poldrack. Compare what the method assumes about the sample with what you noted at the start of this part.

## 2. A thousand resamples in the spreadsheet (45 min)

Cells are named with the column letter and the row number: B1 is in column B, row 1. Every formula starts with `=`.

We write the formulas with commas between the arguments and a decimal point. Depending on your settings, you may need semicolons between the arguments and a decimal comma: `0,025`.

| Cell | What to type |
|---|---|
| A1 and B1 | `late` and `12` |
| A2 and B2 | `trips` and `40` |
| D5 | `=IF(RANDBETWEEN(1,$B$2)<=$B$1,1,0)` |
| A5 | `=SUM(D5:AQ5)` |

The formula in D5 draws a slip from your own sample, the bag from part 1: it picks a whole number from 1 to 40, which are your 40 trips, and writes 1 if it's 12 or less, that is, if that trip arrived late. Otherwise it writes 0. Each cell picks again from all 40, and that's the same as putting the slip back each time. The `$` signs make it always look at B1 and B2 when you copy it.

1. Copy D5. In the **Name Box**, to the left of the formula bar, type `D5:AQ1004`, press Enter and paste. You get 40 columns by 1,000 rows: each row is a resample.
2. Copy A5 and paste it into `A5:A1004`. Column A has the 1,000 counts.
3. **Fix them.** Random numbers are drawn again every time the sheet recalculates. Copy `A5:A1004`, go to B5 and choose Edit ▸ Paste Special ▸ Paste Special. Leave “Numbers” checked and uncheck “Paste all” and “Formulas”. Now B doesn't change. It's normal for A to keep changing and no longer match B.
4. **Before calculating the percentiles**, note between which percentages you think the interval will fall.
5. Type the three calculations:

| Cell | What to type |
|---|---|
| D1 | `=PERCENTILE(B5:B1004,0.025)` |
| D2 | `=PERCENTILE(B5:B1004,0.975)` |
| D3 | `=AVERAGE(B5:B1004)` |

6. D3 is a control: it has to be close to 12. If it isn't, check B1, B2 and that the sums reach AQ.
7. If D1 or D2 give a number with decimals, round it to the nearest whole number. Divide both by 40: that's your 95% interval.

This sheet works for samples of 40. With another size, besides B2, change how many columns it adds up and copies: there has to be one per data point.

**If something fails.** If the sheet doesn't recognize a function, your program may use names in another language: look for the function in its help. If it marks an error in the formula, change the separators. If it warns you when pasting that there's already data there, accept: nothing you need is lost in this part. In Excel the names are the same, and to fix the counts you use Paste Special ▸ Values.

**Without a spreadsheet.** Use these 1,000 counts, made by a program. Remove the lowest 25 and the highest 25, as in the first reading:

| Late trips | 4 | 5 | 6 | 7 | 8 | 9 to 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Resamples | 1 | 5 | 19 | 37 | 50 | 822 | 35 | 16 | 9 | 6 |

**To pick up later:** keep the sheet, the two percentiles and the interval.

## 3. What it claims and what it doesn't (20 min)

1. Write in two sentences, for whoever runs the line, what is known about the percentage of trips that arrived late in the month. One has to say what the 95% means.
2. The company published that 25% of that month's trips arrived late. Does your sample contradict it?
3. A passenger says more than half arrived late. What do you answer?
4. You find out that the 40 trips were drawn only from the morning ones. What changes in your first answer? Would 10,000 resamples fix it?
5. Compare your two sentences with “How to say it”, from the second reading. Does either say something that's wrong according to it? Correct it and keep both versions.

**To pick up later:** keep the two sentences and your answers.

### Optional: read Irizarry (5 min)

**This part is optional.** If you skip it, you don't see the same correction in another book. The second reading already explains it: go to part 4.

Read the paragraph in §15.6.2 of [Introduction to Data Science](https://rafalab.dfci.harvard.edu/dsbook/inference.html), by Irizarry. There, *p* is the real value. Did either of your two sentences, before you corrected it, say what the author calls incorrect?

## 4. Zero out of forty (20 min)

The same city has thousands of card readers. Someone drew 40 at random and tested each one once. **None failed.**

1. **Before touching the sheet**, note which interval the bootstrap will give.
2. Change B1 to 0 and look at column A, which recalculates. Don't look at B, which is fixed. Without a sheet, imagine the bag of slips. If any count isn't 0, check that the formula in D5 says `$B$1` and copy it again over the whole range.
3. Explain why that happens, looking at the formula or the bag.
4. Someone writes: “The interval goes from 0% to 0%, so no reader in the city fails”. Suppose 2% fail. In how many out of every 100 samples of 40 would you see no failures? On the calculator, multiply 0.98 by itself 40 times.
5. Apply the rule of three. Then check it: if exactly that percentage failed, in how many out of every 100 samples would you see no failures?
6. Write what can be claimed about the readers and what the calculation assumes.

**To pick up later:** keep the conclusion from point 6 and put 12 back in B1.

## 5. Three new reports (25 min)

Each report wants to talk about everything it names. For each one, write which interval you'd give, or why you wouldn't give one, and which data you'd ask for.

- **A. A bike-sharing app.** It sent a survey to everyone who uses it and 2,000 people answered. Of those, 1,300 are satisfied. The bootstrap gives 63% to 67%. The report says: “Between 63% and 67% of the people who use the app are satisfied”.
- **B. A heater factory.** It made 500 and took one. It switched it on 90 times in one afternoon and it always started. The report says: “At most 3.3% of the heaters fail”.
- **C. A warehouse of jars.** It drew 50 boxes at random out of thousands, and one had a broken jar. The bootstrap gives 0% to 6%. The report says: “With 95% confidence, between 0% and 6% of the boxes have something broken”.

**To pick up later:** keep what you decided on each report and why.

## 6. Compare (10 min)

On the site, paste the four counts from part 1, your interval, the two corrected sentences, the conclusion about the readers and what you decided on the three reports. Before opening the solution, mark the report you're least sure about and write why. Then compare.

> **Source:** the random draw, the sum and pasting fixed numbers were checked in the LibreOffice help, under [mathematical functions](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), and PERCENTILE under [statistical functions](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060184.html). The buses, the readers, the three reports and their numbers are our own.
