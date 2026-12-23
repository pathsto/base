---
original: 914520916802
---
# What else could explain it? (165 min)

**Help allowed: no help to calculate, decide and write.** You can use a calculator. To handle the spreadsheet you can consult its help. All the cases are **fictional**, except the ones in the texts in part 2. You can take a break between parts. Good places: before part 1, after part 3 and after part 7.

**What you need:** paper, a die and, for part 4, a free spreadsheet program such as LibreOffice Calc. You don't need to have used one before. If you don't have a die or a computer, each part has an alternative.

## 1. Bicycle or motorcycle (30 min)

A courier company noted how many packages arrived on time. The warehouse decides how each package travels once it knows where it's going.

| | Bicycle | Motorcycle |
|---|---|---|
| Near | 720 out of 800 | 190 out of 200 |
| Far | 120 out of 200 | 560 out of 800 |

1. Before calculating, note which one you think wins in the total.
2. Calculate the four percentages in the table and the two totals.
3. What share of the packages in each column went far?
4. Compare with the same mix: imagine that each one carries 500 packages near and 500 far. Write what that calculation assumes.
5. Is it best to split by distance? Answer with two facts from the case: when the distance is known and what it influences.
6. Name something else that the table doesn't show and that could also explain the difference that remains.

**To pick up later:** keep the table with your percentages.

## 2. Two texts (20 min)

1. Open [“Simpson's paradox”](https://en.wikipedia.org/wiki/Simpson%27s_paradox) on Wikipedia and look for “Kidney stone treatment”. Divide the six pairs of numbers yourself and check the percentages.
2. Open [chapter 19 of Introduction to Data Science](https://rafalab.dfci.harvard.edu/dsbook/association-is-not-causation.html), by Irizarry. Read §19.3 up to where the formulas begin and the beginning of §19.4, up to where it introduces its first example.

Answer: in the tutoring example, which is the cause and which is the effect? What does Z have to do to be a confounder? In the courier case, what would X, Y and Z be?

If a page doesn't open, use the table in the first reading and move on to part 3.

## 3. Eighteen elevators and a die (35 min)

An office building has 18 elevators. The calls to the repair service each month come from **adding two dice**. No elevator is worse than another.

1. Number them from 1 to 18. Roll the die twice for each one and note the sum: that's month 1.
2. Mark the **6 with the most calls** and the **6 with the fewest**. If there's a tie at the edge, draw lots to decide which one goes in.
3. Among the 6 with the most calls, draw 3 at random. You put a sign on those: “Press the button only once”. The other 3 are left without a sign.
4. Before going on, note what average you expect in month 2 for the 6 with the most calls and for the 6 with the fewest.
5. Roll again for all 18: that's month 2. The die doesn't read signs.
6. Complete:

| Group | Month 1 average | Month 2 average |
|---|---|---|
| The 6 with the most calls | | |
| … of those, the 3 with a sign | | |
| … of those, the 3 without a sign | | |
| The 6 with the fewest calls | | |
| All 18 | | |

7. Write the sentence that would be published by someone who only looks at the 3 with a sign. Then, which row of the table casts doubt on it.

Any batch is valid, including one where the worst don't improve. Don't repeat it.

**If you don't have a die**, number six slips of paper from 1 to 6, draw one, put it back and repeat. **If you can't draw at random**, use this batch. A program drew it and it's the first one that came out:

```
Elevator   1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18
Month 1    8  6  3  6  6  3  9  8  5  8  7  3  7  6  7  8  4  9
Month 2    7  7  8 10  4  7  4  4  4 10  6  6  5 10  6 11  6  6
```

The 6 with the most calls are 1, 7, 8, 10, 16 and 18. The 6 with the fewest are 3, 6, 9, 12, 17 and, by a draw among those tied at 6, number 4. The other draw gave a sign to 8, 10 and 18.

**To pick up later:** keep the completed table.

## 4. Two hundred elevators in the spreadsheet (35 min)

Now there are two buildings with 200 elevators each. In the **even** one, the calls are two new dice each month. In the **uneven** one, each elevator has one die that stays fixed, because some really are worse, and another rolled again each month.

**Before you start.** A cell is named by its column and its row: B6 is column B, row 6. `B6:B205` is every cell from B6 to B205. A formula starts with `=`. Here the inputs of a function are separated with semicolons, as in spreadsheets set to use a decimal comma. If yours uses a decimal point and shows an error, try commas: `RANDBETWEEN(1,6)`.

1. In row 5 write the headings: `Fixed` in A5, `Uneven 1` in B5, `Uneven 2` in C5, `Even 1` in D5 and `Even 2` in E5.
2. Write these formulas in row 6:

| Cell | In Spanish | With the English names | What it does |
|---|---|---|---|
| A6 | `=ALEATORIO.ENTRE(1;6)` | `=RANDBETWEEN(1;6)` | The die that stays fixed |
| B6 and C6 | `=$A6+ALEATORIO.ENTRE(1;6)` | `=$A6+RANDBETWEEN(1;6)` | The fixed one plus a new one |
| D6 and E6 | `=ALEATORIO.ENTRE(1;6)+ALEATORIO.ENTRE(1;6)` | `=RANDBETWEEN(1;6)+RANDBETWEEN(1;6)` | Two new dice |

The `$` sign makes B6 and C6 always look at column A.

Check row 6 before copying it. A6 has to be a whole number from 1 to 6; B6 and C6, between 1 and 6 more than A6; D6 and E6, between 2 and 12. If something doesn't add up, fix it now.

3. Select `A6:E6` and copy. In the **Name Box**, to the left of the bar where formulas are written, type `A6:E205` and press Enter. Paste. If the spreadsheet warns you that there's already data there, accept replacing it.
4. At the top, write the calculations for the elevators that had **10 calls or more** in month 1:

| Cell | In Spanish | With the English names | What it does |
|---|---|---|---|
| B1 | `=CONTAR.SI(B6:B205;">=10")` | `=COUNTIF(B6:B205;">=10")` | How many there are |
| B2 | `=PROMEDIO.SI(B6:B205;">=10";B6:B205)` | `=AVERAGEIF(B6:B205;">=10";B6:B205)` | Their month 1 average |
| B3 | `=PROMEDIO.SI(B6:B205;">=10";C6:C205)` | `=AVERAGEIF(B6:B205;">=10";C6:C205)` | The average of **those same ones** in month 2 |

In D1, D2 and D3 put the same for the even building: change B to D and C to E.

5. Before looking at B3 and D3, note in which of the two buildings you expect them to go down more.
6. Press F9 five times and note B3 and D3 each time. If F9 does nothing, type anything in an empty cell.

**Check.** B1 and D1 are usually between 23 and 44. If they come out as 0 or 1, the formulas weren't pasted into all 200 rows: repeat step 3. B2 and D2 have to be between 10 and 12, because they only count elevators with 10, 11 or 12.

**Fix them in place.** The numbers change every time you touch the spreadsheet. Select `A6:E205`, copy and, without moving the selection, go to **Edit ▸ Paste Special ▸ Paste Special**. Unmark “Paste All” and “Formulas”, leave “Numbers” marked and accept. In other spreadsheets it's usually called “paste values only”.

**If something fails.** If it says it doesn't know the name of a function, use the English name. If it still doesn't work after 15 minutes, go on with the batch below.

**If you can't use a spreadsheet**, work with these six batches, drawn by a program:

| Batch | Uneven: B1, B2 and B3 | Even: D1, D2 and D3 |
|---|---|---|
| 1 | 28 · 10.79 · 8.75 | 33 · 10.48 · 6.82 |
| 2 | 34 · 10.50 · 8.88 | 31 · 10.48 · 7.23 |
| 3 | 34 · 10.94 · 9.18 | 37 · 10.78 · 7.76 |
| 4 | 31 · 11.13 · 8.84 | 34 · 10.71 · 7.24 |
| 5 | 35 · 10.74 · 8.14 | 34 · 10.53 · 6.44 |
| 6 | 35 · 10.71 · 9.09 | 29 · 10.59 · 7.03 |

Answer: in which one do they go down more, and why? If a real building behaves like the uneven one, is it any use knowing which were the worst in month 1?

**To pick up later:** keep the six numbers in B1 to B3 and D1 to D3, your five F9 pairs and your answers. If you used the program's batches, keep the first one as the six numbers and the other five as the pairs.

## 5. Three headlines (30 min)

**Headline A. “Calling to complain delays the parcel”.** A mail service promises to deliver in 5 days. Out of 300 parcels, the 60 with a phone complaint took 9 days on average; the other 240, 4 days. Of the 60 complaints, 54 were made after the fifth day.

**Headline B. “The new sign made the routes punctual”.** In March, the share of buses on each route that left on time was measured. The 12 least punctual routes, out of 60, got an illuminated sign at the terminal.

| | March | April |
|---|---|---|
| The 12 least punctual in March, with a sign | 61% | 72% |
| The 12 most punctual in March, without a sign | 94% | 85% |
| All 60 | 78% | 78% |

**Headline C. “Open a café and more books get borrowed”.** Twenty libraries were compared. The buildings haven't changed size in recent years and all the cafés opened after that. The table shows loans per month, on average, and how many libraries there are of each type.

| | With a café | Without a café |
|---|---|---|
| Large | 900 (8 libraries) | 910 (2 libraries) |
| Small | 310 (2 libraries) | 300 (8 libraries) |
| All | 782 | 422 |

For each headline, write:

1. The explanation **best supported by these data** and which number supports it.
2. Another explanation that is still standing.
3. Which data or which random draw would help tell them apart. If it's a draw, say among whom.
4. The corrected headline, in one sentence that the data support.

## 6. Shipping the jars (10 min)

A jam factory drew lots to split 2,000 one-jar shipments between two boxes and noted how many jars arrived broken.

| | Box 1 | Box 2 |
|---|---|---|
| Box dented on arrival | 140 broken out of 200 | 360 broken out of 600 |
| Box intact on arrival | 40 broken out of 800 | 10 broken out of 400 |

Which box do you recommend? Show the calculations you used and explain why those and not others.

## 7. Comparing (5 min)

On the site, paste your tables from parts 1, 3 and 4 and what you wrote in parts 5 and 6. Mark which one you're least sure about. Then open the solution and compare.

> **Source:** the Wikipedia text is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and Irizarry's under CC BY-NC-SA 4.0; both are linked without copying. LibreOffice's help covers [`RANDBETWEEN`, F9 and paste special](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), [`COUNTIF`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060181.html) and [`AVERAGEIF`](https://help.libreoffice.org/latest/en-US/text/scalc/01/func_averageif.html). The cases, the data and the batches are our own.
