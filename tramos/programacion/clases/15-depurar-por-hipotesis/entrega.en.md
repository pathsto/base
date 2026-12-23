---
original: 22d880f8e42a
---
# Your debugging report

## Back to the line of eight people (7 min)

Copy your first answer before touching it. Write which slip you would ask for now, what number you expect and what each answer rules out. Then compare with the end of this page.

- At first I asked for the slip of… Now I would ask for…
- If it matched, I thought that… Now I would say that…
- About adding 160 at the end, I thought… The calculation that decides it is…
- The test that changed my decision was… If I kept my answer, this part of my justification changed…

## Present a case (10 min)

Use your log of the maze, from part 4, or the one of the match, from part 3.

- Write in one sentence where the failure showed and in another where it started.
- Show a hypothesis that ended up ruled out. What value ruled it out? What would you have seen if it were true?
- Why did you look first where you looked?
- Tell what you changed and why that reason holds for any input of the request.
- Paste the tests repeated after correcting. Mark which ones failed before and which did not.

Mark each claim as **ruled out by a value**, **checked in these cases** or **untested**. Close with what you cannot claim.

## Verification report (8 min)

- I did on my own… I consulted…
- I ran it on… with Python version… If I did not run it, I compared with…
- I expected to see… I saw… So I ruled out… I corrected… This is still not proved…
- I took out the `print` lines I had added and ran it again. What came out was…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after writing yours

With 100 going in:

| Person | Calculation | Has to hand over | Handed over |
| --- | --- | --- | --- |
| 1 | adds 20 | 120 | 120 |
| 2 | subtracts 40 | 80 | 80 |
| 3 | multiplies by 3 | 240 | 160 |
| 4 | adds 50 | 290 | 210 |
| 5 | multiplies by 2 | 580 | 420 |
| 6 | subtracts 100 | 480 | 320 |
| 7 | adds 70 | 550 | 390 |
| 8 | subtracts 50 | 500 | 340 |

A possible search: the slip of person 4 (290 is expected, it says 210), that of 2 (80 and 80) and that of 3 (240 and 160). Three slips. Person 3 multiplied by 2. Starting with the slip of 3 or that of 5 also splits the problem well.

The 340 shows on the slip of person 8, who did their calculation properly.

Adding 160 at the end fixes only that order. With 200 going in, 1100 is right. With the same mistake, the line hands over 740, and 740 + 160 = 900.

Our own template, case and criteria.
