---
original: 7657e0a5aeaf
---
# Four calls, two hundred times (145 min)

**Help allowed: no help to calculate and decide.** For the spreadsheet you can consult its documentation, and for the wording of part 1, a dictionary. The cases are **fictional**. You can take a break between parts.

**What you need:** paper, a calculator with a square root and a spreadsheet. The practice uses [LibreOffice Calc](https://www.libreoffice.org/), which is free and doesn't ask for an account. You don't need to have used it before. If you can't use any, part 3 has a route on paper.

## 1. What shape it has (15 min)

In Grinstead and Snell's [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), look for figure 3.5, on page 100 of the book (108 of the PDF). There are two graphs, one with p = 0.5 and one with p = 0.3. Each has three shapes, one for each number of attempts, n. The hits are along the bottom; the height is the probability.

1. Before looking, note where you think the highest point is with 40 attempts and p = 0.5.
2. In the graph for p = 0.5, compare n = 40, 80 and 160. What happens to the height? And to the width?
3. With 160 attempts, the most likely result has about 0.06. Does that mean the calculation works worse with more attempts?

If the PDF doesn't open, use this: with p = 0.5, the highest point is at 20, 40 and 80 hits, and its height is about 0.125, 0.089 and 0.063.

**To pick up later:** keep your three answers.

## 2. From 0 to 4, by hand (35 min)

A survey is done by phone. According to last week's record, 6 out of every 10 calls are answered. Each interviewer makes sets of four calls to different numbers.

1. **Before calculating**, note how many out of every 100 sets you think end with 0, 1, 2, 3 and 4 answered calls.
2. Write the two assumptions in the words of this case.
3. Draw the tree or write the 16 paths. Count how many lead to each result.
4. Calculate how much **one** path of each kind is worth and complete the table. Don't round: with four decimals the calculations are exact.

| Answered | Paths | One path | Probability | Sets out of 10,000 |
|---|---|---|---|---|
| 0 | | | | |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

5. Check that the last column adds up to 10,000.
6. Calculate the average number of answered calls per set.
7. Calculate the standard deviation with the four steps and write a sentence explaining it to whoever organizes the survey. Check it with the shortcut: √(4 × 0.6 × 0.4).
8. Describe a situation in this case where an assumption fails.

**To pick up later:** keep the table. You need it in part 3.

## 3. Two hundred sets (60 min)

Before drawing, multiply each probability by 200 and note how many sets you expect in each row. Also note how far off you think the “2 answered” row can be without there being a mistake.

Choose a route: A uses the spreadsheet and B, paper. Both end at “Compare”.

### Route A: spreadsheet

The formulas use the function names in English, with a **decimal point** and a **semicolon** between the values of a function. If your program uses a decimal comma, write `0,6`. If it doesn't accept the semicolon, try a comma. In LibreOffice this is chosen in the Calc options, under Formula, Separators. If your program is in another language and reports a name error, look up the function's name in that language. If the error is with `STDEV.P`, try `STDEVP`. The first time with a spreadsheet, this route can take a little over an hour. It's fine to stop before “Compare” and go on another day.

If you already built the spreadsheet from class 9, open a new tab in that file. If not, start with an empty file: the steps are the same.

**Building one set.**

1. In `A1` write `Probability` and in `B1`, `0.6`.
2. In row 3, from `A3` to `E3`, write the headings: `Call 1`, `Call 2`, `Call 3`, `Call 4` and `Answered`.
3. In `A4` write this formula and press Enter:

   `=IF(RAND()<$B$1;1;0)`

   `RAND()` gives a random number between 0 and 1. It falls below 0.6 in 6 out of every 10 cases: there the formula puts 1, which is “answered”. Otherwise it puts 0. The `$` signs make it keep looking at `B1` when you copy it.

**Copying it 200 times.**

4. Copy `A4` (Ctrl + C; on a Mac, ⌘ + C). In the Name Box, which is at the top left and shows the current cell, write `A4:D203` and press Enter. That selects 200 rows by 4 columns. Paste (Ctrl + V).
5. In `E4` add up the set: `=SUM(A4:D4)`. Copy it, select `E4:E203` the same way and paste.

**Testing that it's right.** Do this before trusting the sheet.

6. Put `1` in `B1`: the whole of column E has to give 4. Put `0`: all of it has to give 0. Put `0.6` back: different numbers between 0 and 4 have to appear. If only 0 and 4 appear, the four columns are using the same random number: check that the formula from step 3 is in all four.

**Fixing one batch.** The numbers change every time you type something. To compare them you have to keep them still.

7. In `G3` write `Fixed`. Copy `E4:E203`, go to `G4` and choose Edit ▸ Paste Special ▸ Paste Special. Clear “Paste All” and “Formulas”, leave “Numbers” marked and accept. In another spreadsheet, look for the option to paste only the values.
8. Go to `G4`: the bar at the top has to show a number, not a formula. Column E has already changed, and that's normal. G keeps the batch you copied, and that's the one that counts.

**Counting.**

9. In `I4` to `I8` write 0, 1, 2, 3 and 4. In `J4` write `=COUNTIF($G$4:$G$203;I4)`. Copy it into `J5` to `J8`.
10. In `J9` write `=SUM(J4:J8)`. It has to give 200.
11. In `J10`, the average: `=AVERAGE(G4:G203)`. In `J11`, the standard deviation: `=STDEV.P(G4:G203)`.

**Seeing how much it changes.**

12. In `L4` write `=COUNTIF($E$4:$E$203;2)`. It counts the sets with 2 answered in the column that is still live. Press F9 ten times and note the ten numbers. If F9 does nothing, type anything in an empty cell.

### Route B: paper

1. Cut 10 identical slips of paper and mark 6. Fold them and mix them. For each call draw one, note whether it was marked, **put it back and mix**. Do 10 sets of four and note how many marks each one had.
2. Ten sets are few for a comparison. Also use these 200, which a program drew and are the first that came out. Each digit is one set and says how many calls were answered. Count, one line at a time, how many times each digit appears. The total has to be 200.

   ```
   22232 32312 31234 34232
   22231 23232 22334 33122
   33233 41313 24331 23443
   21223 21341 42212 30442
   13121 34221 23423 12314
   23332 12314 31212 13222
   13312 31322 21222 33322
   33334 34102 33142 23212
   22232 21323 12312 31323
   21323 43221 34223 12344
   ```

3. Calculate the average of the 200 with your counts.
4. The same program drew ten more sheets of 200. The sets with 2 answered were 63, 66, 76, 79, 68, 74, 70, 67, 82 and 70.

### Compare

1. Complete it with what came out in `J4` to `J8` or in your count of the 200:

| Answered | Expected | Came out | Difference | Standard deviation of the count | Difference ÷ standard deviation |
|---|---|---|---|---|---|
| 0 | | | | 2.2 | |
| 1 | | | | 5.1 | |
| 2 | | | | | |
| 3 | | | | 6.7 | |
| 4 | | | | 4.7 | |

2. Calculate the missing standard deviation yourself: √(200 × probability × (1 − probability)).
3. Which row was furthest off, measured in standard deviations? Is it common, or does it call for a review?
4. Look at the ten counts of sets with 2 answered. Between which values did they move? Compare with what you noted before drawing.
5. Write what your sheet shows and **what it doesn't show** about the real calls.

Don't change a set because it looks odd. If a row goes past three standard deviations, repeat the test in step 6 of route A or count again. If everything is right, leave it: it can happen.

**To pick up later:** keep the table, the ten counts and your answers.

## 4. A new case (25 min)

A restaurant takes bookings for tables of four. It noted how many people turned up at each of the last 100 booked tables:

| Turned up | Tables |
|---|---|
| 0 | 16 |
| 1 | 2 |
| 2 | 3 |
| 3 | 4 |
| 4 | 75 |

Of the 400 people booked, 320 came: 8 out of every 10. The manager builds a table like the one in part 2 with 0.8. It gives an average of 3.2 people per table, the same as the record. “So the table works. It tells me an empty table is extremely rare, so there's no need for a waiting list.”

Is the manager right? Write your recommendation for Saturday, with the calculations that support it and with what these data don't let you know.

## 5. Contrast (10 min)

On the site, paste the table from part 2 with the average and the standard deviation, the comparison from part 3 with what it shows and what it doesn't, and your recommendation for the restaurant. Before opening the solution, mark the calculation you're least sure about and write why. Then compare.

> **Sources:** figure 3.5 is from [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), by Charles M. Grinstead and J. Laurie Snell, version of July 4, 2006, GFDL, link only. The names of the functions and the way to fix the random numbers were checked in [LibreOffice 26.8 Help](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), Mozilla Public License 2.0. The cases and the batches are our own.
