---
original: 5db63dc6f370
---
# What’s needed minus what they already know (8 min)

The **technical version** of a finding is the report for whoever will repeat the verification. You already know it needs material, steps and a result. One decision remains: how much to explain. Google’s technical writing course puts it as a subtraction:

> **what you need to know to do the task − what that person already knows = what goes in the report**

To work out what they know, ask three questions:

- **What do they do?** It gives you a first idea, and it isn’t enough by itself.
- **How close are they to this topic?** Two people with the same job can know different programs, places or spreadsheets.
- **How long since they last used it?** What we don’t use, we gradually forget.

## A worked case

Fictional case. Gael manages a building and suspects that water is being lost at night. Gael took two photos of the meter, which shows eight digits: five black and three red. On this meter, the black digits count cubic meters and the red ones count liters.

| Photo | When | Black | Red |
|---|---|---|---|
| `medidor-1.jpg` | June 8, 2026, 11 p.m. | 00482 | 317 |
| `medidor-2.jpg` | June 9, 2026, 6 a.m. | 00482 | 443 |

Two people will repeat the calculation, each on their own. Tomás is the caretaker of another building and reads an identical meter every month. Inés is an accountant, lives on the fourth floor and has never looked at a meter.

| To do the calculation you need to know… | Tomás | Inés | Does it go in the report? |
|---|---|---|---|
| How to subtract two numbers | Knows | Knows | No |
| What the red digits count | Knows | Doesn’t know | Yes |
| Which photo comes first | Doesn’t know | Doesn’t know | Yes |

The fact that Gael suspects a leak isn’t in the table: you don’t need it to subtract. It can go somewhere else, never mixed in with the steps.

This is the finished report:

> **Who it’s for.** Someone who can subtract and has never read a meter.
>
> **What is being verified.** How many liters did the meter advance between 11 p.m. on June 8, 2026 and 6 a.m. the next day?
>
> **Material.** `medidor-1.jpg` and `medidor-2.jpg`, saved with this report.
>
> **Steps.**
> 1. Open `medidor-1.jpg`, the 11 p.m. photo. Write down the eight digits in a row: the five black ones, which are cubic meters, and the three red ones, which are liters.
> 2. Open `medidor-2.jpg`, the 6 a.m. photo, and write down its eight digits in the same way.
> 3. Subtract the first number from the second. The result is in liters.
>
> **Result** (on another sheet)**.** 126 liters.
>
> **What it doesn’t show.** That there’s a leak. The photos show that water went through, not where it came out.

In class 2, the finding already included the number, and the result was in the same file. That file is still useful for keeping what you found. When someone else is going to verify it, turn the finding into a question and put the result on another sheet. That way they don’t know the number before they count.

Without the explanation of the red digits, Inés might copy only the black ones, which look more important, and subtract 482 from 482. The answer would be zero.

## Which of the two to write for

Tomás doesn’t need that explanation. Even so, the report is written for Inés: if Tomás reads one sentence too many, the result is the same. If Inés is missing one, there’s nowhere to get it from. When several people will follow the same steps, start from the one who knows the topic least.

> **Source:** the subtraction and the questions about job, closeness and time are adapted from Google, [“Audience”](https://developers.google.com/tech-writing/one/audience), from *Technical Writing One*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and application to a verification report. The case and the parts of the report are original.
