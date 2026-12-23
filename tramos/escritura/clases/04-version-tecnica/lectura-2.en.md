---
original: 19a625918187
---
# Where, what to do and what you should see (9 min)

You know what to explain. Now it has to go into steps. A step that someone else can follow has up to three pieces:

1. **Where.** The file, the screen, the column.
2. **What to do.** A single action, starting with a verb: open, copy, count.
3. **What you should see** if it went well. That’s a **check**.

With the check, the person can tell on their own that they’ve gone off course. So that they know what to do then, write this once, before step 1:

> If at any step you don’t see what it says, don’t go on. Write down the number of the step and what you see.

## Where a check is needed

Not every step needs one. Ask yourself: **if this step goes wrong, can the next one still be done?**

- If it can’t, the mistake shows up by itself. Someone who couldn’t open the file won’t be able to count its rows.
- If it can, add a check. Someone who opened the file for another month will count rows without noticing.

## A check is not the result

“You should see 30 rows” helps to tell whether the right file is open. “You should be left with 4 rows without a signature” gives away the ending. Whoever reads it knows which number to look for and may stop looking on reaching 4.

You can say how many rows have to be reviewed. Don’t say how many meet the condition: that’s the number the person has to find. If the only possible check gives away the result, leave the step without one. This often happens in the last step.

That’s why the meter report started with a question and left the number on another sheet. The person writes down their result and only then compares it.

## A case to complete

Fictional case. Selva uses spreadsheets every day and has never seen the club’s membership one. Selva is going to verify how many members still need their phone number entered. This is the copy from June 5, 2026, `socios.csv`:

| Member | Phone | Member | Phone |
|---|---|---|---|
| S1 | 555-0101 | S5 | 555-0105 |
| S2 | | S6 | |
| S3 | 555-0103 | S7 | 555-0107 |
| S4 | - | S8 | 555-0108 |

In this club, a hyphen means the person said they don’t have a phone. Whoever wrote the draft knows that. Selva doesn’t.

1. Open `socios.csv`, the copy saved with this report. You should see 8 members, from S1 to S8.
2. Filter the ones who don’t have a phone.
3. Count the members left and write down their codes.

Step 1 has all three pieces. In step 2, Selva may be left with two members or three, and step 3 can be done either way. Copy and complete on paper:

> 2. In the ______ column, keep only the cells that are ______. A cell with a hyphen ______, because it means that ______. In the members left, that column should look ______.

Make sure the last blank is a check and not the result. Keep your answer for the next step, “Recall without looking.”

> **Source:** the recommendation to start each step with a verb that asks for an action is adapted from Google, [“Lists and tables”](https://developers.google.com/tech-writing/one/lists-and-tables), from *Technical Writing One*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The three pieces, the test for the check and the case are original.
