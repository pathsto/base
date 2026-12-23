---
original: df96da6695aa
---
# The advisory and your report

**Help allowed: no help** for deciding, correcting and writing. **Documentation** for the English: you can use a dictionary. Don’t use page translators or assistants. Paper or a text file is enough. You don’t need to create accounts, install anything or publish.

Keep the first version of everything. If you’re doing it in two sessions, stop after “An advisory for two audiences.”

## An advisory for two audiences (40 min)

The advisory is real: [MFSA 2025-79](https://www.mozilla.org/en-US/security/advisories/mfsa2025-79/), published on September 28, 2025. It’s about Firefox for iOS, Mozilla’s browser for iPhone. *Incognito* and *private tabs* refer to private browsing. A *cookie* is a piece of data that a site stores in the browser. *Non-HTML* is anything that isn’t a web page, such as a PDF.

The place is fictional. A community center lends out four devices. It’s the morning of Monday, September 29, 2025.

| Device | What it is | Browser | How it’s used |
|---|---|---|---|
| E1 | iPhone | Firefox for iOS 143.0 | Several people ask for it each day. They use private tabs for their paperwork |
| E2 | iPhone | Firefox for iOS 143.1 | Same as E1 |
| E3 | iPhone | Firefox for iOS 143.0 | Only one person at the center uses it, without private tabs |
| E4 | Android tablet | Firefox 143.0 | Same as E1 |

Elba administers the devices and arrives at 2 p.m. Updating one takes ten minutes. Matías is at the desk from 10 a.m. and decides whether E1 is lent out before Elba arrives.

Before you open the advisory, write down how many of the four devices you expect it to reach.

1. Copy from the header the product, the fixed version, the impact and the date.
2. Read the description and set up two columns: **scope** and **impact**. In each one, copy the words from the advisory that say it.
3. Go through the devices one by one. Does it reach each one today? Write yes, no or not known, and which word in the advisory or fact in the table shows it.
4. Write down three things you’d like to know and the advisory doesn’t say. Don’t fill them in with what seems likely to you.
5. Write a note for Elba and another for Matías, up to six sentences each. If you recommend something, make it clear that it’s a recommendation.
6. Put the two notes side by side. Do they agree on what happens, who it reaches and under what condition?

If the page doesn’t open, use this copy from December 22, 2026 and write down that you did:

> **Impact** moderate. **Products** Firefox for iOS. **Fixed in** Firefox for iOS 143.1.
>
> **CVE-2025-10859: Data stored in cookies for non-HTML content while browsing Incognito could be viewed after closing private tabs.** Cookie storage for non-HTML temporary documents was being shared incorrectly with normal browsing content, allowing information from private tabs to escape Incognito mode even after the user closed all tabs.

**To pick this up again**, keep the two columns and the notes.

## Closing the report (60 min)

**If you have the two versions of a finding of your own**, close them here with the six points below. In point 1, compare every sentence of your executive version with the technical one. If you’re missing a version, or you don’t have a finding, close this one.

Fictional case. A neighborhood association lends out a rehearsal room. Bookings come in through a form. Lila coordinates the room and gave you permission to check. You wrote this **technical version**, with the count done correctly:

> **Who it’s for.** Someone who uses spreadsheets and doesn’t know the room.
>
> **What is being verified.** How many confirmed bookings in the week of October 12 to 17, 2026 overlap with another one?
>
> **Material.** `reservas.csv`, copied on Monday, October 19, 2026.
>
> **Steps.** If at any step you don’t see what it says, don’t go on. Write down the step number and what you see.
> 1. Open `reservas.csv`. You should see 10 rows, from R1 to R10.
> 2. Keep only the ones that say “Confirmed” and write down how many are left.
> 3. Compare the ones on the same day. Two bookings overlap if they share any time. If one starts when the other ends, they don’t overlap.
> 4. Count the bookings that overlap with another one and write down their numbers.
>
> **Result** (on a separate sheet)**.** 4 of 9: R1 with R2 and R8 with R9.
>
> **What it doesn’t show.** What happened in other weeks. Nor whether the groups ran into each other in the room: nobody wrote down who came.

| No. | Day | Time | Status |
|---|---|---|---|
| R1 | Monday 12 | 6 to 8 p.m. | Confirmed |
| R2 | Monday 12 | 7 to 9 p.m. | Confirmed |
| R3 | Tuesday 13 | 6 to 8 p.m. | Confirmed |
| R4 | Tuesday 13 | 8 to 10 p.m. | Confirmed |
| R5 | Wednesday 14 | 5 to 7 p.m. | Confirmed |
| R6 | Wednesday 14 | 6 to 8 p.m. | Canceled |
| R7 | Thursday 15 | 7 to 9 p.m. | Confirmed |
| R8 | Friday 16 | 6 to 9 p.m. | Confirmed |
| R9 | Friday 16 | 8 to 10 p.m. | Confirmed |
| R10 | Saturday 17 | 10 a.m. to 12 p.m. | Confirmed |

Facts about the place:

- On Tuesday the 20th, with Lila’s permission, you used the form to ask for a time that was already taken. It accepted it without a warning. Then you canceled it. You saved a screenshot.
- On Monday, October 5, the form was changed. Nobody looked at the bookings before that.
- On Friday the 23rd, Lila confirms the following week’s times to the groups.
- Confirming bookings by hand takes about ten minutes a day.
- The fix for the form should be ready on Monday, November 2.

This is the draft of the **executive version**:

> (1) Lila, I need you to decide by Friday the 23rd whether we confirm bookings by hand until the form is fixed or carry on as we have been. (2) In the week of October 12 to 17, 4 of the 10 bookings overlapped. (3) Two groups were left without a rehearsal. (4) The form accepted a taken time without a warning when I tried it on Tuesday the 20th. (5) The problem started on Monday the 5th, with the change to the form. (6) Confirming by hand takes about ten minutes a day. (7) The fix should be ready on Monday, November 2.

An assistant suggested two titles: “Chaos in the rehearsal room” and “Overlapping bookings in the rehearsal room.” You used the second.

The folder you plan to publish has this in it:

- `informe-tecnico.md`, the technical version.
- `resumen-ejecutivo.md`, addressed to Lila, with first and last name.
- `reservas.csv`. Besides the four columns above, it has the name and phone number of whoever made the booking.
- `captura-formulario.png`. At the very top you can see a tab with Lila’s email.
- `notas.txt`, with the address and password of the form’s admin panel.
- Two commits. In the first you saved everything. In the second you deleted `notas.txt`. You haven’t published anything yet.

1. **The two versions.** Write down how many sentences of the draft you expect to correct. Then check them one by one. Look also for what each version is missing.
2. **The executive version.** Write it corrected, in up to eight sentences, with the scope, the impact and a measure.
3. **The verification.** Set up the four-column table from the second reading, with one row per result. With this case, at least two: the bookings that overlap and what the form did.
4. **The help.** Write what was asked for, what was rejected and why, and how what was accepted was checked. If you had no help with your own finding, write that.
5. **The folder.** Decide what you do with each file and with the history. Don’t publish anything as part of this practice.
6. **The last read-through.** Choose a path:
   - **With someone else:** give them the technical version without the result. Ask them to repeat the steps, and compare.
   - **Without anyone else:** take a break, which doesn’t count in these minutes. Set the clock for ten minutes and follow the steps to the letter. Then answer the list.

**List for the last read-through.** Answer yes or no and point to where it is.

- Did I repeat the count with the written steps and get the same?
- Are the numbers the same in both versions?
- Is the limit that can change the decision in both?
- Does each result have its evidence and say who checked it?
- Is it clear who it reaches and what happens to them?
- Is there any data left that points to a real person or opens something private?

If an answer is no, correct that and answer that question again. If the count doesn’t come out the same, find the first step where you went a different way. If nothing turns up, write that down: don’t make up a correction.

The list helps you find what’s missing. **It doesn’t replace the review by two peers and by the person who maintains the path.** If you closed it without anyone else, write in the verification report “repeated only by the person who wrote it.”

**To pick this up again**, keep the folder as it is and what’s left to do.

## Compare (10 min)

In the practice field, leave the two columns from the advisory with their notes, the corrected executive version, the verification table and what you decided about the folder. Before you open the worked solution, write down where you expect a difference. Then compare the facts, not the words.

> **Sources:** Mozilla, [MFSA 2025-79](https://www.mozilla.org/en-US/security/advisories/mfsa2025-79/), accessed on December 22, 2026, [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection of fields and explanation of terms. The community center, the rehearsal room and the instructions are our own.
