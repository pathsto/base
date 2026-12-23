---
original: 69ecb615123f
---
# Fifteen waits, by hand and in the sheet (144 min)

**Help allowed: documentation.** In part 1 you read a chapter, and in part 4 you can look things up in the spreadsheet's help. Parts 2, 3 and 5 are done **without help**, with paper and an ordinary calculator. All the cases are **fictional**, except the book's example in part 1. You can take a break between parts.

**What you need:** paper, a pencil, a calculator and, for part 4, a computer with LibreOffice Calc. It's free and doesn't ask for an account. Install it beforehand from [libreoffice.org](https://www.libreoffice.org/download/download-libreoffice/): that time isn't counted. If you can't use a computer, part 4 has a way to do it on paper.

## 1. A value that can't be right (12 min)

Read §§12.1 to 12.4 of [Introduction to Data Science](https://rafalab.dfci.harvard.edu/dsbook/robust-summaries.html), by Irizarry. In the code, look only at the numbers that come out below `mean` and `median`: they're the average and the median. Skip the rest of the code and anything about “standard deviation”, which we haven't seen. In §12.4, where it says the data are “normally distributed”, read “have a certain shape”: that's enough for question 3. The heights are in **feet**: 6 feet is about 183 cm. The end of §12.4 says “180 inches”, but the value is 180 feet.

1. Write down the average and the median of the 500 heights. Which of the two better describes a male in the group, and which data point sets them apart?
2. Suppose that height was 6 feet and was entered wrongly. When it's corrected, how much does the average drop? It's a calculation with all 500 data points.
3. §12.4 gives a rule for marking values far from the rest. According to that same text, is every value marked by the rule an error?

If the page doesn't open, use these data: average 6.1, median 5.74 and one value of 180. Answer 1 and 2 and carry on.

**To pick up later:** keep your answers.

## 2. Draw and summarize by hand (30 min)

At an office, 15 people waited these minutes to complete a procedure, in the order they arrived:

11, 6, 19, 8, 27, 13, 4, 16, 9, 21, 12, 7, 25, 14, 18

1. Draw a line from 0 to 30 and put one mark per person. Write two things you see, without calculating anything.
2. Put the data in order from smallest to largest. Control: there still have to be 15.
3. Calculate the mean, the median, Q1, Q3 and the interquartile range. Use the class rule: the median goes in both halves.
4. Now change a single data point. The person who waited 27 minutes actually waited **177**, because the system went down. **Before calculating**, write what you think happens to each of the five numbers: it goes up, goes down or stays the same.
5. Calculate them again and compare with what you wrote. Where would the mark for 177 go in your drawing?

**To pick up later:** keep the ordered list and a table with the five numbers, before and after the change.

## 3. Choose the summary (15 min)

Use the data with 177. There are two decisions:

- **The sign.** The office wants to write at the entrance: “Most people wait ___ minutes or less”.
- **The parking.** The office pays for parking for the people who wait: 2 pesos per minute. It wants to calculate how much money to set aside for the next 300 people.

1. For the sign, try three numbers: the median, a value close to Q3 and the mean. Count how many of the 15 people waited that long or less. Choose one and say why.
2. For the parking, choose a summary and calculate the total. Calculate it with the other summary too and write what would be left uncovered.
3. Write what you're assuming about the next 300 people. What would you find out before setting the money aside?

**To pick up later:** keep the two choices with their numbers.

## 4. Your first spreadsheet (55 min)

Before opening the program, put your results from part 2 beside you **with 27**, not with 177. They're what the sheet has to give back.

### Open and enter the data (15 min)

1. Open LibreOffice and choose **Calc Spreadsheet**. An empty grid appears.
2. Click cell A1, type `minutes` and press Enter. The cursor moves down to A2.
3. Type the 15 data points **in order**, one per cell, pressing Enter after each one. They go from A2 to A16. Only the number, without “min”.
4. Save with **File ▸ Save**. Call it `waits` and leave the format it suggests.

### Write the calculations (20 min)

Column C holds the name of each calculation and column D, the formula. If your program is in Spanish, use the last column.

| Cell | In C type | In D type | With the program in Spanish |
|---|---|---|---|
| Row 2 | how many | `=COUNT(A2:A16)` | `=CONTAR(A2:A16)` |
| Row 3 | total | `=SUM(A2:A16)` | `=SUMA(A2:A16)` |
| Row 4 | mean | `=AVERAGE(A2:A16)` | `=PROMEDIO(A2:A16)` |
| Row 5 | median | `=MEDIAN(A2:A16)` | `=MEDIANA(A2:A16)` |
| Row 6 | Q1 | `=QUARTILE.INC(A2:A16;1)` | `=CUARTIL.INC(A2:A16;1)` |
| Row 7 | Q3 | `=QUARTILE.INC(A2:A16;3)` | `=CUARTIL.INC(A2:A16;3)` |
| Row 8 | interquartile range | `=D7-D6` | `=D7-D6` |

- **Semicolon or comma.** Only Q1 and Q3 have a separator between the range and the number. Depending on the settings, it can be `;` or `,`. You can see it and change it in **Tools ▸ Options ▸ LibreOffice Calc ▸ Formula**, under “Separators”. On a Mac, those options are in **LibreOffice ▸ Preferences**.
- **Decimals.** Also depending on the settings, you'll see 8.5 or 8,5. It's the same number.

Compare with the paper. If something doesn't match:

| What you see | What to check |
|---|---|
| `#NAME?` or `#¿NOMBRE?` | The name of the function: try the one in the other language and check that no letter is missing |
| `Err:` and a number | The brackets, the colon in the range and the separator |
| The formula as you typed it, with no result | That it starts with `=` |
| “How many” isn't 15 | An empty cell, a number typed with text or a wrongly typed range |
| “How many” is 15 and the total is wrong | A wrongly copied data point: compare them one by one |
| Everything matches except Q1 or Q3 | In the sheet, that Q1 has a 1 and Q3, a 3. On paper, that the median is in both halves |

**You can stop here.** Save the file. When you come back, the mean should still be 14.

### Make a chart (8 min)

1. Select from A1 to A16: click A1 and drag to A16.
2. Choose **Insert ▸ Chart**. In the wizard, choose **Line**, then **Points only**, and **Finish**.
3. Each point is a person, in the order of your list, and the height is the minutes. It's another way of seeing what you drew: the number line is now standing up.

### Three tests (12 min)

**Before each test**, write what you expect for “how many”, the mean and the median. After each one, go back to the original data point and check that the mean is the same as at the start.

| Test | What to do |
|---|---|
| A | In A16, change 27 to 177. Look at the chart too |
| B | In A14, which holds 21, delete the contents with the Delete key. If a box opens asking what to delete, accept |
| C | In A14, type 0 |

Write down the three results and explain in one sentence why B and C don't give the same. In B, the sheet's quartiles may not match the paper rule, because 14 data points are left: it isn't an error.

When you finish, leave the 15 original data points and save.

**If you don't use a computer:** do tests B and C with the calculator. In B, cross out the 21 and work with 14 data points. In C, change the 21 to 0 and put the 15 in order again. You can compare with the table in the solution, which has what each cell must give.

**If you use another spreadsheet:** in Excel the functions have the same names as in these two columns, and the separator also depends on the settings. The chart menus are different. In other programs, look for those names in their help.

**To pick up later:** keep the file and the results of the three tests.

## 5. A new case (22 min)

A club wrote down how many pesos it spent on travel for each match of the season. One of the 12 receipts was lost and that cell was left empty:

50, 0, 70, 40, 430, 60, (empty), 40, 0, 80, 50, 60

- The two 0s are home matches, with no travel.
- The 430 one was in a distant city. There's one every season.
- Next season also has 12 matches.

The person who keeps the accounts writes: “The 430 is an odd value and ruins the average. Let's use the median, which is 50: with 600 pesos we cover the 12 matches.”

Reply in 120 words at most. Say how much you recommend setting aside, with the calculation, what you did with the empty cell and with the zeros, and what these data don't show. You can do it by hand or in your sheet.

## 6. Compare (10 min)

On the site, paste your table from part 2, the two choices from part 3, the results of the three tests and the reply to the club. Before opening the solution, write down which number you trust least. Then compare.

> **Source:** part 1 uses [Introduction to Data Science, §§12.1 to 12.4](https://rafalab.dfci.harvard.edu/dsbook/robust-summaries.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0. Link only, with our own questions. The names of the functions, the menus and the errors are taken from the LibreOffice help, Mozilla Public License 2.0: [statistical functions](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060184.html), [COUNT](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060181.html), [formula options](https://help.libreoffice.org/latest/en-US/text/shared/optionen/01060900.html), [charts](https://help.libreoffice.org/latest/en-US/text/schart/01/type_line.html) and [error codes](https://help.libreoffice.org/latest/en-US/text/scalc/05/02140000.html). The office and club data are our own.
