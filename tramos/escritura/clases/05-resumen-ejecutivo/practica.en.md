---
original: 030977e7d292
---
# From your report to a decision

**Help allowed: none** for choosing the facts and writing. **Documentation** for unfamiliar terms: you can use a dictionary. Don’t use page translators or assistants. Paper or a text file is enough. You don’t need to create accounts or install anything.

Keep the first version of everything. If you correct something, write next to it what made you change it.

If you’re going to do it in two sessions, stop after “Write the executive summary.”

## Two books, two ways of naming them (25 min)

You’re going to read two short texts:

- [§10.3, “Abstract and executive summary,”](https://openoregon.pressbooks.pub/technicalwriting/chapter/10-3-abstract-and-executive-summary/) from *Technical Writing*, by Open Oregon.
- [“Executive Summaries and Abstracts,”](https://mcmassociates.io/textbook/english/abstrax_english.html) by David McMurrey. Read the beginning, “Descriptive Abstracts,” the first paragraph of “Informative Abstracts” and the first one of “Executive Summary.”

An *abstract* is a summary. *Key facts* are the main facts, *recommendations* are what the author suggests doing, and *background* is the context.

Before you open them, write down what you expect them to say about the steps: do they go in an executive summary or not?

1. In §10.3, copy the sentence that defines the *descriptive abstract* and the one that defines the *executive summary*. Write the difference in your own words.
2. McMurrey names three types. Which one is most like what §10.3 calls an *executive summary*?
3. Find in McMurrey who the *executive summary* is written for, what it focuses on and what it leaves out.
4. Of the five parts in this class, name one that doesn’t appear in either of the two definitions of *executive summary*.

If one page doesn’t open, work with the other and write down which point is still pending. If neither opens, use the table in the first reading and do only point 4.

**To pick this up later**, save the sentences you copied. When you come back, say from memory what each kind of summary does.

## Write the executive summary (60 min)

**If in class 4 you wrote the report for a finding from your dossier**, use it, as long as someone has to decide something based on it. Write down who that is, which options they’re choosing between and by when. If nobody has to decide anything, or if you used the Mozilla advisory, work with the case below.

Fictional case. A cultural center keeps the details of 86 enrolled people in a shared folder on the internet: name, phone number and address. You wrote this report:

> **Who it’s for.** Someone who uses spreadsheets and doesn’t know this folder.
>
> **What is being verified.** How many accounts with access to the folder aren’t on the current team list?
>
> **Material.** `accesos.csv`, the list of the folder’s accounts, and `equipo.csv`, the team list. Both were copied on Tuesday, September 1, 2026.
>
> **Steps.** If in any step you don’t see what it says, don’t go on. Write down the step number and what you see.
> 1. Open `accesos.csv`. You should see 10 accounts, from A1 to A10.
> 2. Open `equipo.csv` next to it. Look for each account from the first list in the second one and write Yes or No.
> 3. Count the ones marked No and write down their codes.
>
> **Result** (on another sheet)**.** 4 of 10: A4, A5, A6 and A9.
>
> **What it doesn’t show.** Who uses those accounts or what they did with the data. Nor that the team list is up to date.

This is the table with the two files already compared:

| Account | Can | Last login | On the team? |
|---|---|---|---|
| A1 | Edit | Aug 31, 2026 | Yes |
| A2 | Edit | Aug 28, 2026 | Yes |
| A3 | View | Aug 30, 2026 | Yes |
| A4 | Edit | Mar 12, 2026 | No |
| A5 | View | Feb 2, 2026 | No |
| A6 | Edit | Aug 27, 2026 | No |
| A7 | View | Aug 31, 2026 | Yes |
| A8 | Edit | Aug 19, 2026 | Yes |
| A9 | View | Jul 15, 2026 | No |
| A10 | Edit | Aug 31, 2026 | Yes |

You found out these facts about the place:

- On Monday, September 7, a new enrollment period opens and more data will be added to the folder.
- Bruno administers it. Removing someone’s access takes a few minutes, and Bruno can give it back the same day.
- Bruno thinks A6 belongs to whoever enters the workshop schedules, but hasn’t checked.
- The folder was created in 2023 and is named `inscripciones`.

Amelia coordinates the center and decides whose access is removed. Friday, September 4 is Amelia’s last day in the office before enrollment.

1. Check the result against the table. Write down who decides, at least two options and by when.
2. Write the impact in one sentence. Then write two others: one that only repeats the finding and another that says more than the facts show.
3. Write down how many facts you think will go in the summary. Then make a table with eight facts, from the report and from the place. For each one, answer: “If it were different, could it change what’s best to decide?” Write down which other value you tried and mark whether it goes in.
4. Write the executive summary, of up to eight sentences, with the five parts. If you recommend something, make it clear that it’s your recommendation.
5. Also write the descriptive summary of the same report, in one or two sentences. Underline what Amelia knows with the executive one and not with this one.

With a finding of your own, do the same five points. In the table for point 3, use the facts you have, even if there are fewer than eight. If it involves real people’s data, don’t copy it into your submission: use codes.

**To pick this up later**, save both summaries and the table.

## Test it with someone who hasn’t read the report (35 min)

First, go through your executive summary. Next to each sentence, write where it comes from: report, fact about the place or recommendation. Anything from the table counts as report. If one doesn’t come from anywhere, correct it.

Then write down what you expect the reader to answer. Choose a path.

**With someone else.** Give them only the summary and ask, without explaining anything:

1. What has to be decided, and by when?
2. What happens if nothing is done?
3. Which fact does it rest on?
4. What isn’t known yet?

**Without anyone else.** Take a break, which doesn’t count in these minutes. Close everything else and answer the four questions using only what the text says. Write down each time you had to remember something that wasn’t written.

With either one:

- If an answer isn’t there, find which part is missing and add it.
- If the answer is a different one, find the sentence that caused it and correct it.
- If they ask something the report answers, put that fact to the test before you add it.
- If they ask something you don’t know and that could change the decision, it goes in what’s still unknown.
- If the person would decide something other than what you recommend, that isn’t a failure: check whether they understood the same facts.
- If nothing turns up to correct, write that down. Don’t make up a correction.

**To pick this up later**, save the answers and both versions, if anything changed.

## The night of the fair (45 min)

This part has no guiding questions. Fictional case. A book cooperative will have a stall at a fair on Saturday, November 14, 2026, from 5 to 10 p.m. Renata decides whether the stall takes only cards or cash as well, and has to say so by Wednesday the 11th at the latest. Fabio wrote this report on the card reader:

> **What is being verified.** How many card payments were declined at the shop in the week of November 2 to 8, 2026?
>
> **Material.** `cobros.csv`, the reader’s log, copied on Monday, November 9.
>
> **Steps.** If in any step you don’t see what it says, don’t go on. Write down the step number and what you see.
> 1. Open `cobros.csv`. You should see 120 rows. Each one is a person’s only attempt.
> 2. In the Status column, mark the ones that say “Declined.”
> 3. Count the marked ones and write down their day and time.
>
> **Result** (on another sheet)**.** 6 of 120, or 5%.
>
> **What it doesn’t show.** Why they were declined. Nor what happens in another place or after 6 p.m., because the shop closes then.

Fabio added this breakdown:

| Time | Attempts | Declined |
|---|---|---|
| Monday to Friday, 9 a.m. to 6 p.m. | 71 | 0 |
| Saturday the 7th, 9 a.m. to 5 p.m. | 34 | 0 |
| Saturday the 7th, 5 to 6 p.m. | 15 | 6 |
| Sunday the 8th, closed | 0 | 0 |

Fabio also wrote down:

- The reader is gray and is kept in a drawer under the counter.
- The same reader will be used at the fair.
- Taking cash requires $20,000 in change and one more person at the stall.
- The reader can be taken to the square where the fair will be on Tuesday the 10th at 5 p.m. and tested for an hour.

Fabio’s draft begins like this: “The reader works very well: it accepted 95% of the payments.”

Submit the executive summary for Renata. Explain which evidence you chose and why, what you’d do with Fabio’s sentence and what you left out.

**To pick this up later**, save the summary and mark the decision you’re least sure about.

## Compare (10 min)

In the practice field, leave the sentences you copied, both summaries with the table of facts, the reader’s answers, the corrections and the summary for Renata. Before you open the worked solution, write down where you expect a difference. Then compare the facts, not the words.

> **Sources:** link only to Open Oregon, [*Technical Writing*, §10.3](https://openoregon.pressbooks.pub/technicalwriting/chapter/10-3-abstract-and-executive-summary/), CC BY-NC-SA 4.0. David McMurrey, [“Executive Summaries and Abstracts”](https://mcmassociates.io/textbook/english/abstrax_english.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cases and instructions are our own.
