---
original: 7ec35169ed9e
---

You get a log, a piece of a manual and a sentence nobody has checked. You write a report that another person can follow without asking you anything, and a short note for the person who decides.

<!-- con-niveles
**The essential classes are enough.** It can be solved with what you have seen up to class 3; class 4 helps, but it is to go deeper.
-->

- **Allowed help: documentation.** The class readings and a dictionary for single words are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. No account and nothing to install. If you want an assistant to review it, you will have to type up your work.
- **At your own pace.** You can stop whenever you like and there is no limit on attempts.

## The case

Fictional case. A pottery workshop has a kiln that several people share. Nidia, who goes on Tuesdays, wrote in the group chat: “Half of the firings get cut off”. A *firing* is each time the kiln is run to bake pieces.

The kiln keeps a log. This is the copy `firings.csv`, made on Sunday, November 22, 2026 at 20:00:

| Row | Firing | Day | Start | Program | Status |
|---|---|---|---|---|---|
| 1 | 301 | Monday 16 | 09:10 | P2 | END |
| 2 | 302 | Monday 16 | 18:30 | P1 | STOP |
| 3 | 302 | Monday 16 | 19:05 | P1 | END |
| 4 | 303 | Tuesday 17 | 08:20 | P2 | END |
| 5 | 304 | Tuesday 17 | 20:15 | P3 | STOP |
| 6 | 305 | Wednesday 18 | 10:00 | T0 | STOP |
| 7 | 306 | Wednesday 18 | 19:40 | P1 | STOP |
| 8 | 306 | Wednesday 18 | 20:10 | P1 | STOP |
| 9 | 306 | Wednesday 18 | 20:50 | P1 | END |
| 10 | 307 | Thursday 19 | 09:30 | P2 | END |
| 11 | 308 | Friday 20 | 18:00 | P3 | STOP |
| 12 | 308 | Friday 20 | 18:45 | P3 | STOP |
| 13 | 309 | Saturday 21 | 11:00 | P1 | END |
| 14 | 310 | Saturday 21 | 17:20 | P2 | STOP |
| 15 | 311 | Sunday 22 | 10:15 | P1 | END |
| 16 | 312 | Sunday 22 | 19:30 | P2 | |

The manual says:

> **Status.** `END`: the firing reached the end of its program. `STOP`: the firing was interrupted before that, for any reason. While a firing is running, the status is empty.
>
> **Power cuts.** When the power comes back, the kiln continues the firing, unless the door was opened. When it continues, the log adds a new row with the same firing number.
>
> **Programs.** `P1`, `P2` and `P3` fire pieces. `T0` is a service test, run with no pieces inside.
>
> **Start.** Start times are rounded to the nearest five minutes.

**The question:** how many firings of pieces were left unfinished, and out of how many?

**Who will repeat the count.** Bettina, who coordinates another workshop. She uses spreadsheets every week. She has never seen this log, she will not have the manual and she cannot ask you.

**Who decides.** Oscar, who manages the workshop. He has until Tuesday 24 at 12:00 to request a visit from a technician. He will not read the report.

**There is another copy.** The following week, Bettina will follow the same steps with another copy of the log. It has other rows and may bring combinations that do not appear in this one. The manual is the same. Write steps that work for both. If a check names a number of rows, that number changes for the other copy, and nothing else does.

## What you hand in

A single text with three parts:

- **The report for Bettina:** what is being checked, material, steps, result and what it does not show. The result goes separately, so that she can count without seeing it.
- **Where each rule comes from:** the sentence from the manual, copied, and what you decided with it. Bettina does not get this part.
- **The note for Oscar,** of up to four sentences.

## Check your work

When you finish, open “Compare your solution”, further down this page. It has the other copy of the log, the number each common mistake leads to and a possible report. You do not need an assistant. If you want one to review your work, do that before you open it: see the end of this section.

1. **Start with part 1.** You play Bettina: you follow your steps with both copies and write down what you reached before you see the solution.
2. **Compare one part at a time.** It tells you when each objective is “achieved”.
3. **Look in your work for the sentence or the firing that shows it** and check it against the table and the manual.
4. **Fix whatever is missing** and follow your steps with both copies again.

**It is complete when all four objectives are “achieved” and, for each one, you have checked the sentence or the firing that shows it.** You decide. There is no averaging: if one is “not yet”, fix that part. Style and length do not count, except for the limit of four sentences in the note.

### If you want help from an assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the other copy of the log, and before you open the solution. A free one will do.

- **When it asks for your work,** paste the three parts in a single message.
- **It plays Bettina:** it follows your steps with both copies and tells you where it got stuck and what it reached.
- **For each objective it answers** “achieved” or “not yet”. If something is missing, it gives you a hint and not the solution. Fix it and paste your work again.

**It can be wrong**, even when it sounds sure: it can miscount, fill in something your steps do not say, or accept something that is not right. Do not believe it without looking:

- For the firing it is talking about, ask **which words of yours it followed**. Look for them in your text. If they are not there, the assistant added them.
- Work out that firing yourself with the table and the sentence from the manual.
- If it says a step can be read in two ways, ask what number each reading gives. If both give the same firings in both copies, there is no need to fix it.
- Do this when it says “achieved” too.
- If it does not match what you checked, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know what to count.** Look for two rows with the same firing number and read *Power cuts*. Are they two firings or one? Go back to [reading 2 of class 1](../../clases/01-leer-documentacion/lectura-2.en.md).
- **Your result is half, as Nidia says.** Look at whether you counted rows or firings, and what you did with the ones that continued after the interruption.
- **You cannot imagine what the other copy may bring.** Take two sentences from the manual and put them together: can what one says and what the other says both happen in the same firing?
- **A step seems clear to you and, when it is followed, you or your assistant get stuck.** Ask yourself what each word you used looks like in the table. Go back to [reading 2 of class 2](../../clases/02-reproducir-hallazgo/lectura-2.en.md).
- **The note for Oscar looks like a shorter report.** First write down what he has to do after reading. Go back to [reading 1 of class 3](../../clases/03-dos-publicos/lectura-1.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the first part.

> **Source:** the case, the log, the manual and the questions are our own.
