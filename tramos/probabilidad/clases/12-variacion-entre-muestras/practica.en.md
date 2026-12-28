---
original: 594bf5958964
---
# Ten samples by hand and a thousand in a table (85 min)

Without the optional parts, the practice adds up to 85 minutes. Part 1 and a section at the end of part 3 are **optional** and add 35. You can do the rest of the class in full without them.

**Help allowed: no help to predict, calculate and decide.** You can use an ordinary calculator with a square root key and your spreadsheet's help pages. All the cases are **fictional**. You can take a break between parts.

**What you need:** paper, a bag or a cup and a calculator. You need a spreadsheet only for the optional section in part 3.

## 1. Optional: the cookies (15 min)

**This part is optional.** If you skip it, you don't see the effect in an example that's already drawn. In part 2 you'll see it with your own samples: go to that part.

In [lesson 17](https://im.kendallhunt.com/MS/students/2/8/17/index.html) of Illustrative Mathematics, scroll down to the **Summary**. There are three dot plots: the weight of 18 cookies, the means of 20 samples of 5 and the means of 20 samples of 10. The triangle marks the mean of the 18: 11.6 grams.

1. In the two plots of means, write down the smallest mean and the largest.
2. Count how many of the 20 means are between 11.1 and 12.1 grams, that is, half a gram or less from 11.6. Judging by eye is enough.
3. From 5 to 10 cookies there's twice as much data. Did the distance between the smallest mean and the largest drop to half?

If the page doesn't open, use these values. Means of 5: 10; 10.3 (three times); 10.9; 11 (three); 11.2; 11.4 (two); 11.6 (three); 11.8; 12 (two); 12.2 (two); 12.8. Means of 10: 10.9; 11; 11.1; 11.2; 11.3 (two); 11.4 (two); 11.5; 11.6 (three); 11.7 (two); 11.8; 11.9; 12.1; 12.3 (two); 12.5.

**To pick up again:** keep the four values and the two counts.

## 2. Ten samples of five slips (30 min)

A bakery wrote down how many minutes 10 customers waited. Write each number on a slip the same as the others and fold them:

```
5   8   9   10   11   12   13   14   16   22
```

The mean of the bag is 12 and its standard deviation, √20 ≈ 4.47.

1. **Before drawing**, write down between which values you think your ten means will land.
2. Draw a slip, write it down, **put it back and mix**. Repeat until you have 5 numbers: that's one sample. The same number can come up more than once.
3. Calculate its mean. Do the same until you have 10 samples.
4. On a line from 5 to 22, draw one dot for each slip in the bag. Below, on another line just like it, one dot for each of your means.
5. Write down the smallest mean, the largest and how many of the 10 were 2 minutes or less from 12 (from 10 to 14).

Don't draw again because the result looks strange: your batch counts as it came out. If a mean is less than 5 or more than 22, then there is a calculation mistake.

If you can't draw, use this batch. A program drew it and it's the first one that came out:

```
14 11 16 12  9      8 16 12 13  8
13  5 12 14 11      5  5 16 10  8
14 22 10 16  5     13 14  8 13  9
22  9 14 12  9     16 12 22 16  9
12 10  5 22 10      5 16  9 16  8
```

Each group of five numbers in a row is one sample: there are two per line.

**To pick up again:** keep the 10 means and the drawing.

## 3. A thousand samples (15 min)

**Before looking at the results**, complete the second column with the rule from the reading. It's your prediction:

| Samples of… | Standard deviation of the means: prediction | Result |
|---|---|---|
| 5 | | |
| 10 | | |
| 20 | | |

Also write down how many out of 1,000 means of 5 you think will be between 10 and 14, and how many out of 1,000 means of 20.

A program drew 1,000 samples of each size from the same bag, and this is the first batch that came out. Each column shares out 1,000 means:

| The mean landed in… | Samples of 5 | Samples of 10 | Samples of 20 |
|---|---|---|---|
| less than 8 | 9 | 0 | 0 |
| 8 to less than 10 | 146 | 74 | 19 |
| 10 to less than 12 | 365 | 433 | 496 |
| 12 to less than 14 | 327 | 405 | 458 |
| 14 to less than 16 | 121 | 83 | 27 |
| 16 or more | 32 | 5 | 0 |

Add up the two middle rows in each column and compare with what you wrote down. Means of exactly 14 are in the next row, so the sum is slightly below the number that go from 10 to 14. Then draw the columns for 5 and 20, with one small square for every 50 means.

The standard deviations of those means were 2.02 with the samples of 5; 1.43 with those of 10, and 1.00 with those of 20. Put them in the last column of your table and compare them with your prediction. Between which two rows did it drop to half?

**To pick up again:** keep the table of predictions and results.

### Optional: build the spreadsheet (20 min)

**This part is optional.** If you skip it, you don't draw a thousand samples of your own. The program's batch shows the same thing: go to part 4.

To avoid filling one table per size, we draw 20 slips per row. The first 5 make up the sample of 5; the first 10, the sample of 10; all 20, the sample of 20. That's 1,000 rows and 20,000 draws. The three samples in a row share slips, but that's no problem: we compare columns, and within each column the 1,000 samples are independent.

The formulas are written for LibreOffice Calc in English, with a semicolon between the arguments. If your spreadsheet rejects them, try a comma: it depends on the settings. In another spreadsheet the menu for pasting values changes and, sometimes, the separator.

1. In cells A2 to A11 type the 10 numbers in the bag.
2. In D2 type `=INDEX($A$2:$A$11;RANDBETWEEN(1;10))`. The inner part draws a number from 1 to 10 and the outer part brings the slip in that position.
3. Copy D2. In the **Name Box**, to the left of the formula bar, type `D2:W1001` and press Enter: the whole block gets selected. Paste. If the sheet ends at row 1000, add a row first.
4. **Freeze the draw.** Random numbers are drawn again every time the spreadsheet recalculates. With the block still selected, copy it and go to Edit ▸ Paste Special ▸ Paste Special. Leave only “Numbers” ticked, without “Paste all” or “Formulas”, and accept. Then click on D2: it has to show a number, not a formula.
5. In X2, Y2 and Z2 type the row's three means: `=AVERAGE(D2:H2)`, `=AVERAGE(D2:M2)` and `=AVERAGE(D2:W2)`. Copy the three cells, select `X2:Z1001` with the Name Box and paste.
6. In a free area of columns A and B, below the bag, calculate the three standard deviations: `=STDEV.P(X2:X1001)`, and the same with Y and with Z.
7. Count the means between 10 and 14: `=COUNTIFS(X2:X1001;">=10";X2:X1001;"<=14")`, and the same with Z.

| In Spanish | In English |
|---|---|
| `ÍNDICE` | `INDEX` |
| `ALEATORIO.ENTRE` | `RANDBETWEEN` |
| `PROMEDIO` | `AVERAGE` |
| `DESVEST.P` | `STDEV.P` |
| `CONTAR.SI.CONJUNTO` | `COUNTIFS` |

If you use the program in Spanish and a name error appears with `ÍNDICE`, type it without the accent. If it happens with `STDEV.P` in an old spreadsheet, try `STDEVP` (`DESVESTP` in Spanish).

**How long it takes.** Allow about 20 minutes to build it. How long the computer takes depends on the machine. Freezing the draw before calculating the means keeps the 20,000 numbers from being drawn again with every cell you type. If the spreadsheet gets stuck, use 200 rows: down to 201 instead of 1001. The standard deviations will come out similar, with a bit more variation.

**Check the spreadsheet before believing it.** `=STDEV.P(A2:A11)` has to give 4.47, and `=STDEV.P(D2:W1001)`, a number close to it. The drawn data are as spread out as the bag even though there are 20,000 of them. If the bag's isn't 4.47, check the 10 numbers. If the block's is close to 0, check the `$` signs in step 2.

At the end, compare the three results with your prediction. Between which two rows did it drop to half?

**To pick up again:** keep the three results from your spreadsheet.

## 4. A new case (30 min)

A cooperative made 20,000 deliveries in the year and wants to estimate the mean delay. It has already drawn 100 at random from the log, which has all of them recorded. The standard deviation of those delays was 15 minutes.

It wants an estimate with half the standard error of the current one, and has 3,500 pesos to spend. It's offered four things:

| | What is done | How many records there are in the end | How much it costs |
|---|---|---|---|
| **A** | An open form on the web, for anyone who wants to report their delay | 2,000 | 200 |
| **B** | Three other people read the same 100 deliveries again | 400 | 600 |
| **C** | Draw 100 more deliveries at random from the log | 200 | 1,000 |
| **D** | Draw 300 more deliveries at random from the log | 400 | 3,000 |

Write what you recommend and with which number. For each option you rule out, say what it's missing. Then answer: what changes if there are only 1,200 pesos?

## 5. Compare (10 min)

On the site, paste your 10 means, the table from part 3 and your recommendation from part 4. Before opening the solution, mark the answer you're least sure of and write why. Then compare.

> **Source:** the cookie plots are from [lesson 17](https://im.kendallhunt.com/MS/students/2/8/17/index.html) of Illustrative Mathematics, grade 7, unit 8, by Open Up Resources and Illustrative Mathematics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: the values of the means were copied from the description of the plots in that same English edition, and the questions are our own. The functions were looked up in the LibreOffice help: [random numbers](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), [standard deviation](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060185.html) and [counting with conditions](https://help.libreoffice.org/latest/en-US/text/scalc/01/func_countifs.html). The bakery, the cooperative and their numbers are our own.
