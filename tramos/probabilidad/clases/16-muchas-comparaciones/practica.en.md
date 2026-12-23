---
original: 66da633f60ad
---
# A thousand batches with nothing to find (155 min)

**Help allowed: no help to calculate and write the reports.** You can use a calculator. To handle the spreadsheet you can consult its help and, if you need it for reading, a dictionary or a translator. All the cases are **fictional**. You can take a break between parts. A good place to stop is after part 3, and another is after part 4.

**What you need:** paper, 6 identical slips of paper and, for part 4, a free spreadsheet program such as LibreOffice Calc. You don't need to have used one before. If you don't have slips or a computer, each part has an alternative.

## 1. The case and your prediction (10 min)

A bookshop wants to know whether a card with a recommendation makes people spend more time with a book. It tests 20 books. For each one it picks 6 people who don't take part in any other test and draws lots: 3 see the book with the card and 3 without it.

Before measuring it decided that it only cared whether the card made people stay **longer**. That's why it set a one-sided rule: it's a **finding** if the three people with the card are the three who stayed longest. Suppose the card **changes nothing** for any book.

Before drawing, note the following. Answer the first two from memory, without going back to the reading:

1. In a batch of 20 books, how many findings do you expect on average?
2. Out of every 100 batches, in how many do you think none appears?
3. What's the highest number of findings you'd find believable in a single batch?
4. In part 4 you'll run 1,000 batches. Between which two numbers do you think the count of batches with no finding will fall?

**To pick up later:** keep the four answers.

## 2. Two batches by hand (30 min)

Number the slips from 1 to 6. They're the six people for one book, in order from the one who stayed the shortest time, 1, to the one who stayed the longest, 6. Since the card changes nothing, that order was already there and the draw only decides who sees it.

1. Fold them, mix them and draw 3 without looking: they're the people with the card. Note the trio.
2. If 4, 5 and 6 came out, in any order, mark “finding”.
3. Put the three back, mix and go on to the next book, up to 20. That's one batch.
4. Do another batch of 20 and note the findings of each batch separately.
5. In the same batches, also count how many times trio 123 came up. You'll use it in part 3.

A batch with none is valid, and so is one with three. Don't repeat it because it looks odd to you.

**If you have no way to draw at random**, use these two batches. A program drew them and they're the first two that came up:

```
Batch 1
345 234 146 236 126 356 236 123 126 346
235 134 345 235 135 136 246 356 146 124

Batch 2
146 146 145 126 246 135 346 145 123 156
124 156 146 236 125 256 126 345 145 456
```

**To pick up later:** keep the trios and the two counts.

## 3. The exact calculation (20 min)

1. There are 20 possible trios, equally likely. Write the probability of a finding for one book and the probability of no finding.
2. Calculate how many findings are expected in 20 books.
3. Calculate the probability of **none**. You have to multiply 0.95 by itself 20 times. To avoid typing it 20 times: 0.95 × 0.95 gives the value for 2; that one times itself, the value for 4; go on the same way with 8 and 16. The value for 16 times the value for 4 is the value for 20. Use at least five decimal places.
4. Calculate the probability of **at least one**.
5. Calculate the probability of **exactly one**: 20 × 0.05 × (0.95 multiplied 19 times). The value for 19 is the value for 20 divided by 0.95. Why do you multiply by 20?
6. Repeat points 1 to 4 with another rule: it's also a finding if the three people with the card are the ones who stayed the *shortest* time. Add up the 456s and the 123s in each batch you did by hand and compare them with what you expect.
7. Write what each result assumes. Which one would still hold if the same 6 people, with a single draw, saw all 20 books?

**To pick up later:** keep the results for both rules.

## 4. A thousand batches in the spreadsheet (40 min)

Drawing a trio means choosing one of 20 equal cases. The spreadsheet picks a number from 1 to 20, and 1 stands for trio 456.

**Before you start.** A cell is named by its column and its row: A4 is column A, row 4. `A4:T4` is every cell from A4 to T4. A formula starts with `=`. Here the inputs of a function are separated with semicolons, as in spreadsheets set to use a decimal comma. If yours uses a decimal point and shows an error, try commas: `RANDBETWEEN(1,20)`. If it says it doesn't know the name of a function, use the English name.

Each row, from 4 to 1003, is going to be one batch. Each column, from A to T, is one book.

1. In A1 write `Trios that count` and in B1, `1`. In U3 write `Findings` and in W3, `Fixed`.
2. Write these two formulas:

| Cell | In Spanish | With the English names | What it does |
|---|---|---|---|
| A4 | `=SI(ALEATORIO.ENTRE(1;20)<=$B$1;1;0)` | `=IF(RANDBETWEEN(1;20)<=$B$1;1;0)` | Draws a whole number from 1 to 20 and gives 1 if it's a finding. The `$` signs make it keep looking at B1 when you copy it |
| U4 | `=SUMA(A4:T4)` | `=SUM(A4:T4)` | How many findings there were in the batch |

3. Copy A4. In the **Name Box**, to the left of the bar where formulas are written, type `A4:T1003` and press Enter: the whole block is selected. Paste. If the spreadsheet warns you that there are already data there, accept replacing them. If yours ends before row 1003, add rows at the end.
4. Copy U4, select `U4:U1003` in the same way and paste.

**Checks.** Do them before trusting the spreadsheet. With `20` in B1, all of column U has to give 20. With `0`, all of it has to give 0. **Put `1` back** before going on.

**Fix them in place.** The numbers are drawn again every time you change something. Copy `U4:U1003`, go to W4 and choose **Edit ▸ Paste Special ▸ Paste Special**. Unmark “Paste All” and “Formulas”, leave “Numbers” marked and accept. In other spreadsheets it's usually called “paste values only”. Column W no longer changes: those are your 1,000 batches.

5. In Y4 to Y7 write 0, 1, 2 and 3, and in Y8, `4 or more`. Then the counts:

| Cell | In Spanish | With the English names | What it does |
|---|---|---|---|
| Z4 | `=CONTAR.SI($W$4:$W$1003;Y4)` | `=COUNTIF($W$4:$W$1003;Y4)` | Batches with no finding. Copy it to Z5, Z6 and Z7 |
| Z8 | `=CONTAR.SI($W$4:$W$1003;">=4")` | `=COUNTIF($W$4:$W$1003;">=4")` | Batches with 4 or more |
| Z9 | `=SUMA(Z4:Z8)` | `=SUM(Z4:Z8)` | Check: it has to be 1000 |
| Z10 | `=PROMEDIO(W4:W1003)` | `=AVERAGE(W4:W1003)` | Findings per batch, on average. If it's 20 or 0, you fixed the column without putting 1 back in B1: put 1 and copy to W4 again |
| Z12 | `=CONTAR.SI($U$4:$U$1003;0)` | `=COUNTIF($U$4:$U$1003;0)` | Batches at zero in the column that's still live |

6. Press F9 five times and note Z12 each time. If F9 does nothing, type anything in an empty cell.
7. **Before touching anything**, note what you expect Z12 to be with the second rule. Then put `2` in B1 and compare.
8. Compare Z4 to Z10 with your exact calculation, with your two batches by hand and with what you predicted in part 1.

**If you can't use a spreadsheet**, or if it still doesn't work after 20 minutes, use these 1,000 batches for each rule. A program drew them and they're the first ones that came up:

| Findings in the batch | 0 | 1 | 2 | 3 | 4 or more | Average |
|---|---|---|---|---|---|---|
| One trio counts | 359 | 361 | 193 | 60 | 27 | 1.043 |
| Two trios count | 116 | 247 | 311 | 189 | 137 | 2.051 |

Instead of the five repetitions, use five others from the same program with the first rule: 344, 378, 352, 386 and 344 batches at zero.

**To pick up later:** keep Z4 to Z10, the five repetitions and what the second rule gave.

## 5. The same calculation in a book (15 min)

Choose **one** of these texts. The code and the formulas can be skipped.

- [§9.4 of Poldrack's book](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html). Look at Figure 9.8: under each graph it says how many tests there were in each batch, and the one on the left shows how many looked like a finding. Then read the two paragraphs that follow, which give a number of false findings and a corrected cutoff. **The figure and those two numbers don't come from the same number of tests.** How many does each come from? Show it with calculations. In the book, commas separate thousands and the point marks decimals.
- The part “If at first you don't succeed, try, try again” of [Statistics Done Wrong](https://www.statisticsdonewrong.com/p-value.html). It gives the percentage for finding something false with 20 and with 45 comparisons. Redo both calculations and say what it assumes that the text doesn't state.

If the page doesn't open, move on to part 6: you don't need it to continue.

## 6. Rewriting a report (25 min)

A public bike service tested an arrow projected onto the ground so that people return the bike in the right place. At each of 16 stations it drew lots, person by person, to decide who was shown it: 100 saw it and 100 didn't. The rule was set beforehand: a p-value of 5 out of every 100 or less. Take 5 out of every 100 as the chance of a false finding at each station; with these groups the real figure is slightly lower.

The report says:

> **The arrow works at Puerto station.** With the arrow, 61 out of 100 people returned the bike correctly and without it, 45. If the arrow changed nothing, a difference like this would come up in 3 out of every 100 draws. We propose installing it at all 16 stations.

The test notebook has the 16 p-values, out of every 100. Puerto is the sixth:

```
44  71   9  83  26   3  58  12
95  37  66  19  50  78  31  62
```

1. Calculate how many false findings are expected and in how many batches out of every 100 at least one appears, if the arrow changes nothing.
2. Apply the Bonferroni correction. Does Puerto pass?
3. Rewrite the report in 120 words or fewer. It has to say how many comparisons there were, the rule and when it was set, what the others gave, what chance would give and what you propose.
4. Note what might be lost if the service uses the correction and rules out the arrow.

**To pick up later:** keep the report and both calculations.

## 7. Two new cases (10 min)

- **The supermarket.** “We tested 25 changes on the shelves, each one with a separate draw. One gave a p-value of 0.1 out of every 100 and the other 24, between 6 and 97. With so many tests, that one has to be chance: we're ruling it out”.
- **The radio show.** “We drew lots to split 200 listeners between two theme tunes and noted 15 things about each one: whether they called, whether they stayed to the end and others. The table showed a large difference in the evening messages. We did a single calculation, it gave 4 out of every 100 and, since it was only one comparison, there's nothing to correct”.

For each one, write whether the conclusion holds up, with which number, and what you'd do now.

**To pick up later:** keep both answers.

## 8. Compare (5 min)

On the site, paste your counts, your calculations from part 3, the rewritten report and your answers from part 7. Mark the one you're least sure of. Then open the solution and compare.

> **Source:** the idea of repeating many tests with no effect and counting the findings is in [Statistical Thinking for the 21st Century, §9.4](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html), by Russell A. Poldrack, CC BY-NC 4.0, link only. The LibreOffice help covers [`RANDBETWEEN`, F9, paste special and `SUM`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), [`IF`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060105.html), [`COUNTIF`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060181.html) and [`AVERAGE`](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060184.html). The cases, the trios and the batches are our own.
