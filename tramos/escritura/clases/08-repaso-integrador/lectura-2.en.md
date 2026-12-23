---
original: 3f9caace82c6
---
# Closing a report (11 min)

A report is closed when someone else can check each result without asking you and publishing it doesn’t expose anyone. It takes four reviews.

**1. The two versions.** The technical and the executive version give the same numbers, and the limit that can change the decision is in both.

**2. The evidence for each result.** It goes in the **verification report**, with one row per result.

**3. The help.** If someone or something helped you, you say what you asked for, what you rejected and why, and how you checked what you accepted.

**4. What doesn’t get published.**

## A case to complete

Fictional case. A school’s parents’ association tested 24 laptops on Tuesday, November 10, 2026. Five didn’t turn on. Nina repeated the steps and got the same five codes. Then Raúl plugged those five into a charger that worked with the others, and 3 turned on. Nobody opened them or tested their own chargers.

| Result | Evidence | How it was checked | What it doesn’t show |
|---|---|---|---|
| 5 of 24 don’t turn on | `prueba.csv`, one code per device | Nina repeated the steps: the same 5 codes | Why they don’t turn on |
| 3 of those 5 turn on with another charger | `prueba.csv`, “With another charger” column | ______ | ______ |

On paper, fill in the two missing cells. Careful with the last one: it’s easy to write the cause you imagine. Keep it for the check.

“I checked it” won’t do in the third column. Say what was done, who did it and what came out.

## What to remove before publishing

| What may show up | What to do |
|---|---|
| Names, phone numbers, addresses, emails | Delete them or replace them with codes. The list that says who each code is stays out of the folder |
| A description that points to someone: “the only person who teaches harp” | Say it another way: “someone on the team” |
| Screenshots with tabs, notifications or a username in view | Crop them, or take them again with made-up data |
| Passwords, and links that open something without asking for one | Remove them. If they were published or anyone else could have seen them, change them too |
| A flaw that’s still open in a system | Don’t publish it until whoever administers the system fixes it and agrees |

Data doesn’t become yours because you counted it, either. Ask permission from whoever gave it to you.

## The history gets published too

A repository keeps the history of the folder. Each saved version is a **commit**. If you added a spreadsheet with phone numbers in the first one and deleted it in the second, the spreadsheet no longer shows in the folder, and **it’s still in the first commit**.

So the order is: clean up first, then make the first commit. If you had already saved it and haven’t published anything yet, the simplest thing is to start a new repository. Copy only the clean files, not the whole folder: the history is in a hidden folder, `.git`.

If it was already published, deleting it isn’t enough:

- A password gets changed first.
- Personal data can’t be changed. The history has to be rewritten, and it’s a good idea to ask for help. Even then, the old version may still be reachable on the site where you published it and in other people’s copies. Ask the site to remove it and tell whoever needs to know.

> **Source:** the points that data stays in the history, that a secret gets changed first and that the old version may remain on the site and in other copies are adapted from [“Removing sensitive data from a repository”](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), by GitHub Docs, accessed on December 22, 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and application to a report. The four reviews, the first table, the list of what to remove and the case are our own.
