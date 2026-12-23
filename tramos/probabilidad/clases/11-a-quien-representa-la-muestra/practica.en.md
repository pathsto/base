---
original: d92797a91c3f
---
# Three surveys and a draw (120 min)

**Help allowed: no help to analyze and decide.** You can use an ordinary calculator. All the cases are **fictional**. You can stop after any part and carry on another day.

**What you need:** paper, a calculator and 40 identical slips of paper. In part 3 there's another option, with a spreadsheet, and two draws already made in case you can't use either.

## 1. The first to arrive (15 min)

Read only the “Summary” of [Illustrative Mathematics lesson 14, grade 7, unit 8](https://im.kendallhunt.com/MS/students/2/8/14/index.html). It comes after the activities, before the glossary. It compares two ways of choosing 5 students from a class of 25: pulling 5 names out of a bag or taking the first 5 who walk through the door. If the page doesn't open, that's enough to go on.

1. Who will hardly ever be chosen if you take the first 5?
2. Write a question where that would shift the result, and which way.
3. Write another where you wouldn't expect it to.
4. Does pulling 5 names out of the bag guarantee that the 5 are like the class?

**To pick up later:** keep your two questions.

## 2. Three surveys (35 min)

**The club.** It has 600 members and wants to know what share are happy with the opening hours. It leaves a sheet on the counter Monday to Friday, from 9 to 12. 90 members fill it in and 72 say they're happy.

**The app.** An app sells van rides. It wants to know in what share of the rides booked there was a problem. When the ride ends, a question appears that can be closed without answering. Out of 40,000 rides booked there are 3,000 answers, and 1,200 report a problem. If the ride is canceled, the question doesn't appear.

**The neighborhood.** It has 2,400 homes. The aim is to know in what share there's someone who goes to work by bus. 300 homes are drawn at random from the complete list and the doorbell is rung only once, on a Tuesday between 10 and 12 in the morning. In 120 someone opens the door, and in 30 they say yes.

For each one, write a card with:

1. Who or what it wants to talk about and what percentage it gave.
2. Who couldn't answer, or didn't.
3. Which way that pushes the result, with your reason and the best reason you can find for the other side. If these data aren't enough to tell, write why.
4. One change in the way of asking that would help.

If you can't find a reason, write who is missing and go on to the next card. Come back to that one before opening the solution.

Then answer: if the club leaves the sheet in the same place at the same hours until it has 250 answers, what gets fixed and what doesn't?

**To pick up later:** keep the three cards.

## 3. The first 10 and a draw of 10 (40 min)

A course has 40 people enrolled. Enrollment was in person, in the neighborhood, and the list is in the order they arrived. The **B** marks those who go to the course by bus.

| 1 to 10 | 11 to 20 | 21 to 30 | 31 to 40 |
|---|---|---|---|
| 1 Abril | 11 Karina **B** | 21 Ulises | 31 Emilio **B** |
| 2 Bruno | 12 Lautaro **B** | 22 Vera | 32 Flora |
| 3 Camila | 13 Mirta **B** | 23 Walter | 33 Gastón **B** |
| 4 Darío **B** | 14 Nahuel **B** | 24 Ximena | 34 Helena **B** |
| 5 Elsa | 15 Olga | 25 Yamila **B** | 35 Ignacio **B** |
| 6 Fabián | 16 Pablo **B** | 26 Zoe **B** | 36 Josefina **B** |
| 7 Gladys | 17 Quimey | 27 Andrés **B** | 37 Leandro **B** |
| 8 Hugo | 18 Rosa | 28 Blanca **B** | 38 Marta |
| 9 Irene **B** | 19 Simón **B** | 29 Ciro | 39 Nicolás **B** |
| 10 Julián | 20 Teresa **B** | 30 Delia | 40 Ofelia |

1. Count how many of the 40 go by bus and how many of the first 10. Turn both counts into “out of every 100”.
2. Think of a reason why the first 10 might be different from the rest.
3. **Before drawing**, note how many Bs you expect in 10 names drawn at random and which number would make you think the draw was done badly.
4. Draw 10. Choose one of these ways:
   - **With slips of paper.** Number them from 1 to 40, fold them all the same way, mix them and pull out 10 **without putting any back**.
   - **With the spreadsheet.** Follow the steps below.
   - **With the draws already made.** A program drew twice and these are the first two that came up: `36 33 5 40 7 37 8 11 18 17` and `2 22 3 20 33 38 5 32 35 21`.
5. Write down the numbers and count the Bs. Then put the 10 slips back, mix and make a second draw.
6. Compare the two draws with each other, with the first 10 and with the 40.
7. Imagine a draw gives you 2 people who go by bus, the same as the first 10. Are the two methods now equally good? Would you draw again?

Don't repeat a draw because the result looks odd to you. Both count, whatever comes up. Check how you did it: that the slips were mixed and that there are 10 different numbers. Only if you find a mistake there, fix it and draw again.

### With the spreadsheet (optional)

The steps are for LibreOffice Calc, which is free.

1. Type 1 in cell A1 and 2 in A2. Select both and drag the small square at the corner down to A40. You should have the numbers from 1 to 40.
2. In B1 type `=RAND()`. If your functions are in Spanish, it's `=ALEATORIO()`. It gives a random number between 0 and 1. Copy B1 down to B40. Nothing goes between the parentheses, so here it doesn't matter whether your settings separate with a comma or a semicolon. Decimals show with a point or a comma depending on those settings.
3. Those numbers change on their own every time the sheet recalculates. To fix them, select B1:B40, copy and, without moving the selection, open **Edit ▸ Paste Special ▸ Paste Special**. Leave only **Numbers** checked and accept. Click on B1: it should show a number and not the formula.
4. Select A1:B40, open **Data ▸ Sort** and choose column B, ascending. The first row holds data, not headings. Then check two things. The order of column A should have changed: if it stayed the same, only column B was sorted. And B1 should hold the smallest number in column B: if it doesn't, the first row was taken as a heading. In either case, undo and sort again with both columns selected and the headings option off.
5. The first 10 numbers in column A are your draw. Copy them onto paper. For the second one, repeat steps 2 to 4.

In Excel and Google Sheets the idea is the same: the function is also `RAND` in English, and when pasting you choose to paste values only. If something doesn't work, switch to the slips of paper or the draws already made.

**To pick up later:** keep the numbers from both draws and your counts.

## 4. A new case (20 min)

A health center has 15,000 people registered. It wants to know what share had trouble getting an appointment, to decide whether to open a phone line. Today appointments can only be booked on the website. It has two surveys:

- **A.** A form that appears when an appointment is confirmed on the website. Each person can answer it once. There are 3,000 answers and 240 say they had trouble.
- **B.** 200 people were drawn at random from the register and called once, in the afternoon. 110 picked up and 44 said they had trouble.

The director proposes: “Let's add the two together. That's 284 out of 3,110, about 9%. We don't need the line.”

There's money for just one more thing. Write what you'd answer the director, which one you rely on more, what still isn't known and what you'd spend that money on.

**To pick up later:** keep your answer to the director.

## 5. Compare (10 min)

On the site, paste the three cards, the two draws with their counts and your answer to the director. Before opening the solution, mark which of the three directions you're least sure of and why. Then compare.

> **Source:** the comparison between pulling names out of a bag and taking the first who walk in is from [Illustrative Mathematics lesson 14](https://im.kendallhunt.com/MS/students/2/8/14/index.html), grade 7, unit 8, by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and our own questions. The spreadsheet steps follow LibreOffice help on [RAND](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060106.html), [Paste Special](https://help.libreoffice.org/latest/en-US/text/shared/01/02070000.html) and [Sort](https://help.libreoffice.org/latest/en-US/text/scalc/01/12030000.html), by The Document Foundation, [MPL 2.0](https://www.mozilla.org/MPL/2.0/), told in our own words. The surveys, the list and their numbers are our own.
