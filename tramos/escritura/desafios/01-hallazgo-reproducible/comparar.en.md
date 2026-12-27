---
original: 1fa06bcd74c0
---

Part 1 has the other copy of the log. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

## 1. Play Bettina

Take a break, a day if you can. Then keep in view only your steps and the table you are working with, and follow them to the letter: first with `firings.csv` and then with this other copy, made on Sunday, November 29, 2026 at 20:00. If a check names a number of rows, here there are 13.

| Row | Firing | Day | Start | Program | Status |
|---|---|---|---|---|---|
| 1 | 313 | Monday 23 | 08:40 | P1 | STOP |
| 2 | 313 | Monday 23 | 09:20 | P1 | END |
| 3 | 314 | Monday 23 | 19:00 | P3 | END |
| 4 | 315 | Tuesday 24 | 10:00 | T0 | END |
| 5 | 316 | Tuesday 24 | 18:10 | P2 | STOP |
| 6 | 317 | Thursday 26 | 09:00 | P1 | STOP |
| 7 | 317 | Thursday 26 | 09:25 | P1 | STOP |
| 8 | 317 | Thursday 26 | 10:05 | P1 | END |
| 9 | 318 | Friday 27 | 20:30 | P3 | STOP |
| 10 | 318 | Friday 27 | 21:10 | P3 | STOP |
| 11 | 319 | Saturday 28 | 12:00 | P2 | END |
| 12 | 320 | Sunday 29 | 18:50 | P1 | STOP |
| 13 | 320 | Sunday 29 | 19:20 | P1 | |

Copy this table and fill it in. The second column takes **words from your report**, not what you meant to say. If a cell stays empty, that is where Bettina gets stuck.

| What happened to the firing | Which words of mine decide | What I do with it |
|---|---|---|
| It was interrupted and later reached the end: 302, 306, 313 and 317 | | |
| It was interrupted and did not continue: 304, 310 and 316 | | |
| It was interrupted, continued and was interrupted again: 308 and 318 | | |
| It is a test: 305 and 315 | | |
| It was still running: 312 | | |
| It was interrupted, continued and was still running: 320 | | |

A word such as “finished” or “test” counts only if your report says what it looks like in the table. Write down your two results with their firing numbers, and only then go on.

## 2. What you should get

| Copy | Unfinished | Had already closed | Separately |
|---|---|---|---|
| `firings.csv` | 3: 304, 308 and 310 | 10 | 312 still running; 305 is a test |
| The other one | 2: 316 and 318 | 6 | 320 still running; 315 is a test |

You can also include the one that was still running in the total, if the report says so: 3 of 11 and 2 of 7. Counting it as unfinished is not valid: nobody knows yet how it will end.

If you got something else, look for your number:

| What you did | In the first | In the other | What to read again |
|---|---|---|---|
| You counted rows with `STOP` | 8 of 16 | 7 of 13 | *Power cuts* |
| You counted firings with any `STOP`, without the ones still running | 5 of 10 | 4 of 6 | *Power cuts* |
| You kept the test | 4 of 11 | 2 of 7 | *Programs* |
| You counted everything without an `END` as unfinished | 4 of 11 | 3 of 7 | *Status*, the last sentence |
| You deleted the empty row and not the whole firing | 3 of 10 | 3 of 7 | *Status* and *Power cuts*, together |

The last one is the hardest to see: with your copy it is right. In the other one, 320 loses its last row, is left with only the `STOP` and looks unfinished.

Nidia's half comes from counting rows. You also get half if you count the firings that were interrupted at some point. Both times, firings that later reached the end are included.

- **Objective 1 is “achieved”** if the firings match in both copies and each rule has its sentence from the manual.
- **Objective 2 is “achieved”** if you filled in the second column with words from your report, if none of them allows two results, and if you named the material with its date and included at least one check.

## 3. A possible report

> **For whom.** For someone who uses spreadsheets and does not know this log.
>
> **What is being checked.** How many firings of pieces were left unfinished, out of the ones that had already closed when the copy was made?
>
> **Material.** `firings.csv`, a copy of the kiln log from Sunday, November 22, 2026 at 20:00, saved with this report.
>
> **Steps.** If at any step you do not see what it says, stop. Write down the step number and what you see.
> 1. Open `firings.csv`. You should see 16 rows and six columns, from Row to Status. If you use another copy, change that 16 to its number of rows.
> 2. Leave out the rows that say `T0` under Program. They are kiln tests with no pieces.
> 3. Group the rows that have the same number under Firing. Each number is a single firing, even if it takes up several rows: it was interrupted and then continued.
> 4. For each firing, look at the Status of its last row. If it is empty, it was still running: do not count it. If it says `END`, it finished. If it says `STOP`, it was left unfinished.
> 5. Count the ones left unfinished, and the total of those that finished or were left unfinished. Write down the numbers of the unfinished ones.
>
> **Result** (on another sheet)**.** 3 of 10: 304, 308 and 310. 312 was still running.
>
> **What it does not show.** Why those three were interrupted. Nor how the pieces turned out.

**Where each rule comes from**

- `T0`: “`T0` is a service test, run with no pieces inside”.
- One firing in several rows: “When it continues, the log adds a new row with the same firing number”.
- `END` and `STOP`: “the firing reached the end of its program” and “the firing was interrupted before that”.
- Empty: “While a firing is running, the status is empty”.

Yours can have another order and other words. For example, it can set aside the firings that have any empty cell and count the ones that have no `END` at all.

**Objective 3 is “achieved”** if all of this is true:

- You gave the quantity, the total and the firing numbers, separate from the steps, and they match part 2.
- No check says how many were left unfinished. “You should see 16 rows” does not give it away.
- You wrote something the log really does not show. “There may be mistakes” says nothing about this case.
- You did not give a cause. The manual says “for any reason”. You can say that there were power cuts in 302, 306 and 308: they continued, and the manual says that happens when the power comes back. That does not show why 308 did not finish.

## 4. A possible note for Oscar

> Oscar, I need you to decide by Tuesday 24 at 12:00 whether we request a visit from a technician. In the week of the 16th to the 22nd, 3 of the 10 firings that had already closed were left unfinished. We do not know why: the log does not tell whether someone stopped the kiln, the power went out or it failed. I recommend asking the people who did those three today before requesting it.

**Objective 4 is “achieved”** if the note says what he decides and by when, the same numbers as your report and that nobody knows why, in up to four sentences that can be understood without knowing the log. A recommendation is optional, and it can be a different one: requesting the visit can be defended too. It does not need to mention `STOP`, rows or the manual. If it says “half” or “it is broken”, it contradicts the report.

## 5. What to do next

- **All four objectives “achieved”:** the challenge is complete. Keep your text.
- **Any of them “not yet”:** fix it and follow your steps again with both copies. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** take the firing it named and decide it with the manual. If you agree with the table in part 2, the assistant was wrong.
- **Checking on your own has a limit:** you already know what you meant to say. The table in part 1 helps you find gaps and may miss some.

> **Source:** the case, the logs and the texts are our own.
