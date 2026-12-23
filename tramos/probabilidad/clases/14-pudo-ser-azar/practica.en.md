---
original: 284adb408e77
---
# Two posters, twenty-four cards (145 min)

**Help allowed: no help to calculate and write the conclusions.** You can use a calculator. To handle the spreadsheet you can consult its help and, if you need it for reading, a dictionary or a translator. All the cases are **fictional**. You can take a break between parts.

**What you need:** paper, 24 identical slips of paper and, for part 3, a free spreadsheet program such as LibreOffice Calc. You don't need to have used one before. If you don't have slips or a computer, each part has an alternative.

## 1. The case and your prediction (10 min)

A neighborhood library wants more people to sign up for a reading workshop. It has two posters. It prepares a bag with 12 slips that say A and 12 that say B. Each of 24 people who come in is shown the poster on the slip that comes out, and the slip isn't put back.

| | Signed up | Didn't sign up | Total |
|---|---|---|---|
| Poster A | 9 | 3 | 12 |
| Poster B | 4 | 8 | 12 |

1. Calculate the difference: how many signed up with A minus how many with B. Write it in percentages too.
2. Suppose the poster changes nothing. If you repeat the draw 20 times, in how many do you expect a difference at least that large, in favor of either? Note a number.
3. Can a difference of 0 come up? Answer without shuffling.

**To pick up later:** keep the three answers.

## 2. Twenty shuffles by hand (35 min)

Write “yes” on 13 slips and “no” on 11. They're the answers there were.

1. Fold them, put them in a bag and mix well. Draw 12 without looking: they're group A. The ones left are B.
2. Count the “yes” slips in A. The ones in B are 13 minus that number.
3. Write down the difference, A minus B, with its sign.
4. Put all the slips back, mix and repeat until you have 20.

| Shuffle | “Yes” in A | “Yes” in B | Difference |
|---|---|---|---|
| 1 | | | |
| … | | | |

5. Count how many gave 5 or more, or −5 or less. Write that number “out of 20” and as a percentage.
6. Compare it with your prediction.

A batch with none is valid, and so is one with five or six. Don't repeat it because it looks odd to you. If a difference came out even, count again: the “yes” slips don't add up to 13.

**If you have no way to draw at random**, use this batch. A program drew it and it's the first one that came up. These are the “yes” slips in group A in each shuffle; you calculate the differences:

```
6  7  6  6  7  6  8  8  6  8
8  7  6  6  9  9  5  9  7  8
```

**To pick up later:** keep the table and the count.

## 3. A thousand shuffles in the spreadsheet (45 min)

The spreadsheet does the same as the bag. It gives each card a random number, and the 12 that get the smallest numbers go to group A.

**Before you start.** A cell is named by its column and its row: C6 is column C, row 6. `C6:O6` is every cell from C6 to O6. A formula starts with `=`. In the English formulas, the inputs of a function are separated with commas. If your spreadsheet uses a decimal comma and shows an error, try semicolons: `SMALL(C6:Z6;12)`.

Each row, from 6 to 1005, is going to be one shuffle. Columns C to O are the 13 “yes” cards, and P to Z, the 11 “no” cards.

1. In row 5 write the headings: `Yes in A` in A5, `Difference` in B5, `yes` in C5 and `no` in P5.
2. Write these three formulas:

| Cell | In Spanish | With the English names | What it does |
|---|---|---|---|
| C6 | `=ALEATORIO()` | `=RAND()` | A random number between 0 and 1 |
| A6 | `=SUMA.PRODUCTO((C6:O6<=K.ESIMO.MENOR(C6:Z6;12))*1)` | `=SUMPRODUCT((C6:O6<=SMALL(C6:Z6,12))*1)` | Finds the number in 12th place, from smallest to largest, and counts how many “yes” cards don't go over it |
| B6 | `=A6-(13-A6)` | same | “Yes” in A minus “yes” in B |

It's normal for A6 and B6 to show an error until the next step: 23 cards still have to be drawn.

3. Fill in row 6. Copy C6. In the **Name Box**, to the left of the bar where formulas are written, type `C6:Z6` and press Enter: the 24 cards are selected. Paste. If the spreadsheet warns that there are already data there, agree to replace them.
4. Check that row before copying it a thousand times. Write this formula in B3:

| Cell | In Spanish | With the English names | What it does |
|---|---|---|---|
| B3 | `=SUMA.PRODUCTO((C6:Z6<=K.ESIMO.MENOR(C6:Z6;12))*1)` | `=SUMPRODUCT((C6:Z6<=SMALL(C6:Z6,12))*1)` | Check: how many cards went to A in the first shuffle |

B3 has to give 12. Also check that A6 gives a whole number between 1 and 12 and that B6 is odd. Then press F9 several times. Each time, the cards are drawn again: A6 has to keep changing and B3 has to stay at 12. If F9 does nothing, type anything in an empty cell. If something is off, fix it now.

5. Copy C6, select `C6:Z1005` in the same way and paste.
6. Copy A6 and B6 together, select `A6:B1005` and paste.
7. Before counting, note two predictions. How many of the 1,000 shuffles do you expect to give 5 or more, or −5 or less? If you repeat the 1,000, will the percentage change more or change less than when you repeat batches of 20?
8. Write the counts at the top:

| Cell | In Spanish | With the English names | What it does |
|---|---|---|---|
| B1 | `=CONTAR.SI(B6:B1005;">=5")+CONTAR.SI(B6:B1005;"<=-5")` | `=COUNTIF(B6:B1005,">=5")+COUNTIF(B6:B1005,"<=-5")` | How many shuffles count, on both sides |
| B2 | `=B1/1000` | same | The approximate p-value |
| B4 | `=PROMEDIO(B6:B1005)` | `=AVERAGE(B6:B1005)` | Check: the average of the differences |

**Another check.** B4 has to be close to 0. If it's more than 0.3 away in either direction, check the columns in the row 6 formulas, fix them and repeat steps 5 and 6.

**The numbers change on their own.** The spreadsheet draws again every time you change something. Make use of it: press F9 five times and note each time what B1 gives. Compare the five with your predictions.

**Fix them in place.** Select `C6:Z1005`, copy and, without moving the selection, go to **Edit ▸ Paste Special ▸ Paste Special**. Unmark “Paste All” and “Formulas”, leave “Numbers” marked and accept. In other spreadsheets it's usually called “paste values only”. Now B1 no longer changes: that's the result you're going to report, whatever it is.

**If something fails.** If it says it doesn't know the name of a function, use the English name; in Excel in Spanish, `SUMA.PRODUCTO` is written `SUMAPRODUCTO`. If your sheet ends before row 1005, add rows at the bottom. If it still doesn't work after 20 minutes, go on with the batch below.

**If you can't use a spreadsheet**, note the predictions from step 7 and count with this batch of 1,000 shuffles, drawn by a program:

| Difference | −7 | −5 | −3 | −1 | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Shuffles | 8 | 34 | 157 | 296 | 291 | 167 | 41 | 5 | 1 |

Instead of the five repetitions with F9, use five other batches from the same program: 102, 102, 95, 95 and 96.

**To pick up later:** keep your predictions, B1, B2 and the five counts.

## 4. The same method in a book (15 min)

Choose **one** of these texts. The code and the formulas can be skipped, except one: in Poldrack, look at the sign in `p(t > 8.01…)` to see which sides it counts. Both books use *null hypothesis* for what we call “the poster changes nothing”. Poldrack's *t* is another way of measuring the difference.

- [§9.3.5.4 of Poldrack's book](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html), up to just before §9.3.5.4.1.
- [§§11.2.2 and 11.2.3 of Introduction to Modern Statistics](https://openintro-ims.netlify.app/foundations-randomization).

Answer: what is shuffled? How many times? Does it count the differences in one direction or in both? How is it like what you did and how is it different?

If the page doesn't open, move on to part 5: you don't need it to continue.

## 5. Writing what it means (15 min)

For the library, write:

1. One sentence with the difference, your p-value from 1,000 shuffles and how many people there were.
2. One sentence that says **what** that p-value **means**. The condition, “if the poster changes nothing”, has to appear.
3. Two sentences that someone might draw from that number and that **don't** follow.
4. What you'd do with the posters. Say what being wrong would cost.

## 6. Two new reports (20 min)

In both, a program counted all the deals, in favor of either poster.

- **The ice cream shop.** It used one poster on Saturday and another on Monday. It noted the first 30 people of each day. On Saturday, 21 ordered the new flavor; on Monday, 12. P-value: 4 out of every 100. Its report says: “Saturday's poster sells more. We're having 50 printed”.
- **The chess club.** It drew lots to split 28 people between two invitations, 14 and 14. With the first, 9 came; with the second, 6. P-value: 45 out of every 100. Its report says: “The two invitations work equally well. There's no need to test any more”.

For each report, write what can be claimed, what can't, and what you'd do now.

## 7. Compare (5 min)

On the site, paste your two counts, the five repetitions, what you wrote in part 5 and your answers from part 6. Mark the one you're least sure of. Then open the solution and compare.

> **Source:** the method of shuffling cards into two stacks is adapted from [Introduction to Modern Statistics, §11.2](https://openintro-ims.netlify.app/foundations-randomization), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: another case, 24 cards, counting in both directions and our own spreadsheet. Poldrack's book (CC BY-NC 2.0) is only linked. The LibreOffice help covers [`RAND`, F9 and paste special](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), [`SUMPRODUCT`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060107.html), [`COUNTIF`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060181.html), [`SMALL`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060183.html) and [`AVERAGE`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060184.html). The cases are our own.
