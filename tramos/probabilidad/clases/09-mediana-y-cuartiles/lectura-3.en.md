---
original: 79ac8d8b48fa
---
# What the sheet counts and what it skips (8 min)

A spreadsheet is a grid that does calculations. In the practice you'll build one from scratch. First it's worth knowing how to write in it and where it can go wrong without telling you.

## How things are named and calculated

- Columns have letters and rows have numbers. Each box is a **cell**: B3 is column B, row 3.
- `A2:A6` is a **range**: all the cells from A2 to A6.
- A **formula** starts with `=`. If you type `=B3-B2` in a cell, the result of the subtraction appears there.
- A **function** is a calculation with a name. `=AVERAGE(A2:A6)` calculates the mean of that range.

If you change a data point, the formulas that use it are recalculated on their own. That's why the sheet is useful for trying things out: “what happens if this value is different?”.

The name of each function depends on the language of the program. In English it's `AVERAGE` and in Spanish, `PROMEDIO`. The practice has a table with both.

## Empty isn't zero

**Fictional** case. A market stall writes down how many umbrellas it sold each day. There's nothing written for Wednesday:

| | A |
|---|---|
| 1 | umbrellas |
| 2 | 12 |
| 3 | 8 |
| 4 | |
| 5 | 10 |
| 6 | 10 |

`=AVERAGE(A2:A6)` gives **10**: it adds up 40 and divides by **4**, because it skips the empty cell. If you type a **0** in A4, it gives **8**: it adds up 40 and divides by **5**.

The sheet doesn't know which one is right. The person who wrote it down does:

- The stall opened and didn't sell any. That's a data point: put **0**.
- It sold some, but the paper was lost. We don't know how many: leave it **empty**. A 0 would invent a day without sales.

Leaving it empty has a price too. The 10 is the mean of the four days written down. If the missing one was different from the others, for example a stormy day, the mean of all five may have been different.

## Text that looks like a number

If you type `8 umbrellas` instead of `8`, the cell becomes text. `AVERAGE` and `MEDIAN` skip it just like an empty one, and no error appears. The unit goes in the column title, not in each cell.

To notice it, always use a **control**: count how many numbers went in. `=COUNT(A2:A6)`, in Spanish `CONTAR`, gives 4 with the empty cell and 5 with the zero. If you entered five data points and it says 4, one didn't go in.

## To decide

**Fictional** case. A counter records on its own how many people enter a library each day. On Thursday its battery ran out and it saved a 0. The library opened as usual. What do you leave in that cell before calculating the mean per day, and what would you add next to the result? Think about it and move on to the check.

## To take away

- Draw the data before summarizing them. Two very different sets can have the same mean and the same median.
- A single huge value can move the mean a lot. The median moves, at most, one place in the ordered list.
- To estimate a total, use the mean times the number of cases. To promise a time, count how many cases meet it.
- Next to each summary, write how many data points went in and, if there are quartiles, with which rule. An empty cell doesn't go into the average and a zero does.

> **Source:** that these functions ignore the text and empty cells in a range is in the LibreOffice help: [AVERAGE and MEDIAN](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060184.html) and [COUNT](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060181.html), Mozilla Public License 2.0. The cases are our own.
