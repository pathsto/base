---
original: 8cb678a95b38
---

# Cases to check yourself in Writing and technical communication

Two cases, each with its variant. All of them are **fictional**, including the programs and their manuals, and none comes from the classes. In each one you get evidence you haven't seen and write short texts for someone who has to decide something.

## How to use them

1. **Answer.** Pick a case (A or B) and answer it **without notes, without searching and without help**. The only exception is a dictionary for single English words. Write answers 1 to 4. Say answer 5 out loud, recording yourself or in front of someone, and write down the prediction. If you don't speak or can't right now, answer it in writing or in sign language, without going back to fix it. Keep everything.
2. **Note your confidence.** Before comparing, write from 1 (very little) to 5 (a lot) for each question.
3. **Check, compare and tick.** Read only the first paragraph of “To compare”, the one with the new data, and cover the rest. Write whether you got it right and what explains the match or the difference. Only then read the rest and tick the [checklist](lista.en.md), with your own sentence or count next to each box.
4. **Another day, the variant.** Without looking at what you did before, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. It measures the same things in another situation: don't expect the same answer.

Allow about an hour and a quarter to answer and another half hour to compare and tick. You can take a break between the two. That's an estimate: we haven't measured it with students yet. If you take longer, finish anyway and write down how long.

Your texts don't have to look like the ones in “To compare”. The facts have to match. The order, the words and the recommendation can be different.

If a criterion ends up as “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.en.md) is optional: a text to paste into your own assistant, which gives you a practice oral with a new case and doesn't decide whether you passed. We haven't tested it in any assistant yet.

---

## Case A · The cameras in the reserve

A nature reserve counts its animals twice a year. It uses ten cameras that take a photo when something moves. The next count is on the night of Saturday, November 21, 2026. The one after that is in May.

Today is Thursday the 19th. Someone copied the camera log at 8 in the morning:

| Camera | `LOW` warning | Photos since the warning | Row updated |
|---|---|---|---|
| K1 | no | | Nov 19 |
| K2 | Nov 10 | 31 | Nov 19 |
| K3 | no | | Nov 12 |
| K4 | Nov 17 | 6 | Nov 19 |
| K5 | no | | Nov 19 |
| K6 | Nov 3 | 38 | Nov 19 |
| K7 | Nov 12 | 25 | Nov 19 |
| K8 | no | | Nov 19 |
| K9 | Nov 11 | 9 | Nov 14 |
| K10 | no | | Nov 19 |

The manual says:

> **Low battery.** The camera writes `LOW` in the log when about 40 photos remain. It writes `LOW` only once per set of batteries.
>
> **No signal.** While a camera has no signal, its row is not updated. It keeps the last known values.
>
> **Empty batteries.** The camera stops. Photos already taken are kept.

Facts about the place:

- In the last three counts, each camera took between 8 and 10 photos in the night. They won't take any until Saturday.
- If a camera stops, that spot goes uncounted for the rest of the night.
- There are four sets of new batteries. The next ones arrive on Monday the 23rd.
- On Friday afternoon, one person can go around to as many cameras as needed, check them and change batteries. All ten fit in the afternoon.
- The cameras are green and tied to the trees.

Reina coordinates the count. By Friday the 20th at 12 noon at the latest, Reina decides which cameras get a visit and where the four sets go.

In the group chat, people have already given their opinion:

- Nilda: “Half the cameras are going to die in the middle of the count.”
- Ovidio: “K3 has no warning, so it's fine.”

1. **Read the source with its conditions.** What does it mean for a camera to have `LOW`? And not to have it? Copy the sentence from the manual that backs you up in each case and say which rows need careful reading. Write down something the manual doesn't say that would help you.
2. **Write a finding that can be reproduced.** Write the technical report for someone who uses spreadsheets and doesn't know these cameras. The question is: how many of the ten cameras have the `LOW` warning in the log, and which rows aren't up to date? Include the material, the steps, the result and what it doesn't show. The steps include what to do with each doubtful item: one that is missing, old, repeated or right on the limit.
3. **Summarize for whoever decides.** Write Reina a summary of up to seven sentences.
4. **Describe the risk without exaggerating or falsely reassuring.** What's wrong with Nilda's sentence and with Ovidio's? Show it with a fact and write how each one should read. Then say what could happen on Saturday, what backs that up and what to do in the meantime and until when: what has to happen for that measure to be over.
5. **Present, predict and check.** In one minute, tell Reina the result and explain a decision you made while counting, with the alternative you ruled out. Reina objects: “If there are 40 photos left after the warning, K7 will make it for sure. Why check it?”. Answer. Finally, predict: nobody changes K7's batteries and on Saturday it takes 10 photos. Roughly how many would it have left? Does it last the night? Write the number and the reason before reading “To compare”.

### To compare (A)

**Sunday's data.** Nobody changed K7's batteries. It stopped on Saturday night, after taking 8 photos. K2 and K6 lasted to the end with new batteries. Did you get it right? Explain the match or the difference.

- **Read the source.** `LOW` means that about 40 photos were left at that moment (“when about 40 photos remain”). It doesn't say the camera is about to stop today. To know what's left you have to subtract the photos taken since the warning. Having no `LOW` only counts for rows that are up to date: with no signal, the row keeps the last values (“It keeps the last known values”). That's why K3, from the 12th, and K9, from the 14th, need careful reading. The manual doesn't say how far off 40 the count can be, whether cold changes it, or how close a camera without a warning is to getting one. Any of those works, or another one that is really missing.
- **A possible report.**
  - **What is being verified.** How many of the ten cameras have the `LOW` warning in the log, and which rows aren't up to date?
  - **Material.** The copy of the log from Thursday, November 19, 2026, at 8 a.m., saved with the report.
  - **Steps.** Open the copy: you should see 10 rows, K1 to K10. In the “`LOW` warning” column, mark the ones with a date. Count them and write down their codes. In “Row updated”, list separately the ones with a date before Nov 19: those values are old.
  - **Result,** on a separate sheet. 5 of 10 have the warning: K2, K4, K6, K7 and K9. Two rows aren't up to date: K3 and K9.
  - **What it doesn't show.** How K3 and K9 are today. Nor that all five are going to stop.
- **It's also fine** to separate “4 of 10 with a warning and an up-to-date row, plus K9, with a warning and an old row”, if the rule is written down. “5 of 10 are out of battery” is not.
- **A possible summary.** “Reina, I need you to decide before Friday at noon which cameras get a visit that afternoon and where the four sets of batteries go. Five of the ten have warned that they're running low. Going by the manual, K6 has about 2 photos left and K2 about 9, and a count night takes between 8 and 10. If the batteries aren't changed, K6 can be expected to stop, and K2 is at the limit: their spots would go uncounted until May. We've known nothing about K3 and K9 since the 12th and the 14th, because they have no signal. I recommend changing K2 and K6, checking K3 and K9 on site and keeping the other two sets for whatever turns up there. If they aren't needed, one should go to K7, which has about 15 left. The steps are in the report.”
- **It can't leave out** what Reina decides and by when, 5 of 10, what changes if one stops, and that K3 and K9 are unknown. **Other recommendations that work:** change K2, K6 and K7 and take the fourth set for K3 or K9; or change the four with a warning and an up-to-date row, if you say that K3 and K9 get checked anyway and what happens if one needs batteries; or go around to all ten, if you say which get batteries first. The color of the cameras stays out.
- **The risk.** Nilda **exaggerates**: the sentence takes for granted that all five will stop, and K4 has about 34 photos left. “If the batteries aren't changed, K6 can be expected to stop: it has about 2 photos left. K2 is at the limit, with about 9.” Saying that K6 “might” stop makes the problem look smaller. Ovidio **falsely reassures**: K3's row is from the 12th. “K3 had no warning on the 12th. Today we don't know.” In the meantime, change the ones at the limit and check the two without signal, until more batteries arrive on Monday. Even so, some risk can remain: “about 40” isn't exact.
- **Present.** Decisions you can explain: counting K9 even though its row is old, because the warning was already written; or keeping “warning” apart from “stopped”. The alternative is the one you ruled out. To Reina: “The manual says *about* 40 are left. K7 has already taken 25, so it would have about 15, and on Saturday it may use 10. It will probably make it, with little to spare. I wouldn't call it certain.”
- **Predict and check.** The calculation: 40 − 25 − 10 = 5. A reasonable prediction is that it had about 5 left and made it. The data contradicts that it made it: it stopped 33 photos after the warning. Being wrong here doesn't lower the criterion. You have to say what the calculation assumed: that exactly 40 were left and that only the batteries could stop it. The manual says “about 40”, so there may have been fewer. It could also have been the cold or another fault: this data isn't enough to know, and it doesn't show that the others stop at 33. If you predicted that it might not make it, because there was little to spare, say which fact made it doubtful.

---

## Case A2 · Variant (another day)

A neighborhood keeps recordings of its residents telling stories. It uses a program that stores them on a machine with room for 40 hours. Today, the morning of Wednesday, November 18, 2026, 33 hours are in use. On Saturday the 21st there's an event to record that will last 10 hours, according to its schedule.

This is the full list, copied today:

| Recording | Recorded | Last played | Mark | Hours |
|---|---|---|---|---|
| G1 | Sep 2 | Nov 12 | | 4 |
| G2 | Sep 14 | Oct 20 | | 2 |
| G3 | Sep 28 | Oct 1 | `KEEP` | 6 |
| G4 | Oct 5 | Nov 2 | | 5 |
| G5 | Oct 21 | never | | 2 |
| G6 | Oct 9 | Oct 21 | | 1 |
| G7 | Oct 26 | never | | 3 |
| G8 | Sep 1 | Nov 6 | | 5 |
| G9 | Oct 30 | Oct 30 | `KEEP` | 5 |

The manual says:

> **Automatic cleanup.** Every night at 23:59, the program deletes any recording that has not been played for 30 days or more, unless it is marked `KEEP`. If a recording has never been played, the days are counted from the day it was made. Deleted recordings cannot be recovered.
>
> **Storage.** `KEEP` recordings still use storage. When storage is full, the recording in progress stops.

Facts about the place:

- October has 31 days. A recording last played on October 20 reaches 30 days on November 19.
- Copying one hour of recording to the library's computer takes 10 minutes. That computer has plenty of room.
- Nobody has kept copies of these recordings.
- On Friday the place is closed. On Saturday it opens at 9 and the event starts at 10.
- The list can be sorted by name or by date.

Samira coordinates the archive. By Thursday the 19th at 6 p.m. at the latest, Samira decides what to do with the recordings that will be deleted before Saturday.

In the group chat, people have already given their opinion:

- Tobías: “The program deletes 30 days after recording. By Friday night we lose the six that have reached that and don't have `KEEP`.”
- Lidia: “Let's mark them all `KEEP` and be done. That way there's no problem at all.”

1. **Read the source with its conditions.** From what date are the 30 days counted? What changes if nobody has played the recording, and what does `KEEP` change? Copy the sentences from the manual that back you up. Write down something the manual doesn't say that would help you.
2. **Write a finding that can be reproduced.** Write the technical report for someone who uses spreadsheets and doesn't know this program. The question is: if nobody touches anything, which recordings are deleted between today and the night of Friday the 20th, and how many hours do they add up to? Include the material, the steps, the result and what it doesn't show. The steps include what to do with each doubtful item: one that is missing, old, repeated or right on the limit.
3. **Summarize for whoever decides.** Write Samira a summary of up to seven sentences.
4. **Describe the risk without exaggerating or falsely reassuring.** What's wrong with Tobías's sentence and with Lidia's? Show it with a fact and write how each one should read. Then separate what will happen if nobody does anything from what only could happen, and say what to do in the meantime and until when: what has to happen for that measure to be over.
5. **Present, predict and check.** In one minute, tell Samira the result and explain a decision you made while counting, with the alternative you ruled out. Samira objects: “If they delete themselves, they make room for Saturday. Why not let them go?”. Answer. Finally, predict: on Thursday afternoon someone plays the whole of G5 and nobody does anything else. Which recordings are missing on Saturday morning and how many hours are free? Write the numbers and the reason before reading “To compare”.

### To compare (A2)

**Saturday morning's data.** On Thursday someone played the whole of G5 and nobody did anything else. G2 and G6 are missing. 10 hours are free. Did you get it right? Explain the match or the difference.

- **Read the source.** They're counted from the last time it was played (“has not been played for 30 days or more”), not from when it was recorded. If it was never played, from the day it was made (“from the day it was made”). `KEEP` saves it from being deleted (“unless it is marked `KEEP`”) and it still takes up room (“still use storage”). The manual doesn't say how much of it you have to play for it to count, whether the program warns before deleting, or whether the cleanup can be turned off. Any of those works, or another one that is really missing.
- **A possible report.**
  - **What is being verified.** If nobody touches anything, which recordings are deleted between Wednesday, November 18 and the night of Friday, November 20, 2026, and how many hours do they add up to?
  - **Material.** The list copied on the morning of Wednesday the 18th, saved with the report, and the two rules in the manual.
  - **Steps.** Open the list: you should see 9 recordings, G1 to G9. Leave out the ones that say `KEEP`. For the rest, take the date in “Last played”; if it says “never”, take the one in “Recorded”. Mark the ones dated October 21 or earlier: by Friday the 20th they have reached 30 days. Write down the codes and add up their hours.
  - **Result,** on a separate sheet. 3 of 9: G2, G5 and G6. They add up to 5 hours. G2 is deleted on Thursday night; G5 and G6, on Friday.
  - **What it doesn't show.** That the program does what its manual says: nobody has watched a deletion. Nor whether someone will play one before then.
- **A possible summary.** “Samira, I need you to decide before Thursday at 6 p.m. whether we copy three recordings or let them be deleted. If nobody does anything, the program deletes G2 on Thursday night and G5 and G6 on Friday. There are no copies and they can't be recovered. Copying all three to the computer takes about 50 minutes. If we then let them be deleted from the machine, 12 hours are free for Saturday; the event lasts 10, according to its schedule, and we don't know whether it will run over. I recommend copying them on Thursday and not marking them `KEEP`: that way we keep both the stories and the room. The steps are in the report.”
- **It can't leave out** what Samira decides and by when, the three recordings, that they can't be recovered, the calculation of the free hours, and that it isn't known whether the event will run over. **Other recommendations that work:** mark just one as `KEEP` and copy the other two. If it's G2 or G5, exactly 10 hours are left; if it's G6, 11: you have to say how much there is to spare. Playing it all instead of marking it gives the same figures. Also, letting one be deleted if Samira knows what's in it and chooses that. How the list is sorted stays out.
- **The risk.** Tobías **exaggerates**: counting from “Recorded” and leaving out `KEEP` gives six. There are three: “If nobody plays or marks them, G2, G5 and G6 are deleted before Saturday.” Lidia **falsely reassures**: with all of them marked, nothing is deleted and 7 hours are free for a 10-hour event. “`KEEP` saves the three, and Saturday's recording would stop after 7 hours.” What will happen, according to the manual: those three are deleted. What could happen: the event runs over 10 hours and there isn't enough room. Here you have to say the first one plainly: softening it to “one might get deleted” also makes the problem look smaller. In the meantime, copy G2, G5 and G6 on Thursday, without marking them `KEEP`. The measure ends when someone checks, before that night, that the three copies open and are as long as the originals, and listens to a bit of the beginning, the middle and the end of each one. That doesn't guarantee they sound right all the way through: to know that, someone has to play them in full. Even so, some risk remains: if the event runs over 12 hours, the recording stops. If you chose another measure, it needs its own end.
- **Present.** Decisions you can explain: using “Last played” and not “Recorded”; or counting G5 from the day it was made. To Samira: “It's true that they make room: 5 hours. But there's no copy and they don't come back. In 50 minutes we get both: the stories on the computer and the free room.”
- **Predict and check.** Once it's played on Thursday, G5's 30 days start again. G2 and G6 are deleted, which add up to 3 hours. There were 7 free: 7 + 3 = 10. The data matches. It doesn't show that 10 hours are enough if the event runs over, or that playing a few minutes would have been enough: they played it all.

---

## Case B · The book deliveries

A group of neighbors takes books to people who can't leave their homes. Each delivery is made by one person. A calendar sends that person a reminder at 9 a.m. the day before.

On Monday, November 30, 2026, the calendar program was updated to version 6.0. On Tuesday, December 1, Efraín imported `deliveries.csv`, the file with December's deliveries. In the file, the date is written as day, month and year:

| Row | Date in the file |
|---|---|
| L1 | 05/12/2026 |
| L2 | 06/12/2026 |
| L3 | 09/12/2026 |
| L4 | 10/12/2026 |
| L5 | 11/12/2026 |
| L6 | 12/12/2026 |
| L7 | 12/12/2026 |
| L8 | 16/12/2026 |
| L9 | 19/12/2026 |
| L10 | 22/12/2026 |

When it finished, the program showed: “10 rows read. 7 imported. 3 skipped, impossible date: L8, L9 and L10.”

The release notes for version 6.0 say:

> **Dates.** Dates in imported files are now read as month/day/year, unless *Day first* is turned on in Settings.
>
> **Import report.** Rows with an impossible date are skipped and listed. All other rows are imported without a message.
>
> **Importing again.** A new import adds rows. It does not replace or delete existing ones.

It's the morning of Wednesday the 2nd. Efraín opened two deliveries in the calendar: L1 is on May 12 and L6 is on December 12. Nobody has opened the others. Nobody has checked how *Day first* is set.

Facts about the place:

- The calendar link was going to be sent today at 6 p.m. to the ten people who make the deliveries.
- All ten know they have a delivery in December. They're waiting for the calendar to find out which day.
- Turning on *Day first*, deleting what was imported and importing again takes about 20 minutes. Checking all ten in the calendar afterwards, another 10.
- Calling all ten takes about an hour.
- The calendar has a light blue background.

Olinda coordinates the group. Today, before 6 p.m., Olinda decides whether to send the link, fix it first or let people know some other way.

In the group chat, people have already given their opinion:

- Efraín: “It nearly all went well: 7 of 10 went in. I'll add the missing 3 by hand and we send the link.”
- Otilia: “The update deleted all our December deliveries.”

1. **Read the source with its conditions.** How did the program read the dates, and under what condition would it have read them differently? What does it mean for a row to be imported without a message? Copy the sentences from the notes that back you up. Write down something the notes don't say that would help you.
2. **Write a finding that can be reproduced.** Write the technical report for someone who uses spreadsheets and doesn't know this program. The question is: according to the rule in version 6.0, how many of the ten deliveries ended up on their date? Include the material, the steps, the result and what it doesn't show. The steps include what to do with each doubtful item: one that is missing, old, repeated or right on the limit. It has to be clear what was seen in the calendar and what was worked out.
3. **Summarize for whoever decides.** Write Olinda a summary of up to seven sentences.
4. **Describe the risk without exaggerating or falsely reassuring.** What's wrong with Efraín's sentence and with Otilia's? Show it with a fact and write how each one should read. Then say what could happen if the link is sent as it is, to whom, and what to do in the meantime and until when: what has to happen for that measure to be over.
5. **Present, predict and check.** In one minute, tell Olinda the result and explain a decision you made while counting, with the alternative you ruled out. Olinda objects: “The program warned about three. It said nothing about the other seven. Couldn't they be fine?”. Answer. Finally, predict: someone turns on *Day first* and imports the same file again, without deleting anything. How many entries does the calendar show and how many are on their date? Count the repeated ones too. Write the numbers and the reason before reading “To compare”.

### To compare (B)

**Data at 11 a.m.** Someone turned on *Day first* and imported again without deleting. The calendar shows 17 entries. There are four on December 12. There's still one on May 12, one on June 12, one on September 12, one on October 12 and one on November 12. Did you get it right? Explain the match or the difference.

- **Read the source.** It read them as month, day and year (“read as month/day/year”), unless *Day first* is on (“unless *Day first* is turned on”). L1 being in May shows that it wasn't. Imported without a message means that the date exists, not that it's the right one: only impossible ones are skipped (“Rows with an impossible date are skipped”). The notes don't say whether the update turned the option off, whether turning it on fixes what was already imported, or what happens with reminders for dates in the past. Any of those works, or another one that is really missing.
- **A possible report.**
  - **What is being verified.** According to the rule in version 6.0, how many of the ten deliveries ended up on their date?
  - **Material.** `deliveries.csv`, the message from the import on Tuesday, December 1, 2026, and the version 6.0 notes. Copies saved with the report.
  - **Steps.** Open `deliveries.csv`: you should see 10 rows, L1 to L10, with dates as day, month and year. In each one, read the first number as the month and the second as the day. If the first number is over 12, the date is impossible: write “skipped” and check that it's in the message. If you get the same date as in the file, write “on its date”. If you get another one, write which. Count each group.
  - **Result,** on a separate sheet. 2 of 10 on their date: L6 and L7. 3 skipped: L8, L9 and L10. 5 on another date: L1 (May 12), L2 (June 12), L3 (September 12), L4 (October 12) and L5 (November 12).
  - **What it doesn't show.** Only L1 and L6 were seen in the calendar, and they match the rule. L2, L3, L4, L5 and L7 were worked out. Nor does it show why *Day first* wasn't on.
- **It's also fine** to answer “8 of 10 aren't on their date”, if it separates the 3 that are missing from the 5 that are on another day.
- **A possible summary.** “Olinda, I need you to decide today, before 6 p.m., whether we send the calendar link or fix it first. Only 2 of the 10 December deliveries ended up on their date. Three weren't loaded and, according to the program's notes, another five moved to a different month with no warning: we saw one, L1, in May. The people making those eight deliveries wouldn't have the reminder the day before, as they expect, and the first one is this Saturday, the 5th. Today we opened two of the seven that were imported; five still need checking. I recommend turning on *Day first*, deleting what was imported, importing again and checking all ten before sending the link: it takes about half an hour. If anything fails, we call all ten.”
- **It can't leave out** what Olinda decides and by when, 2 of 10, that five are on another date and not just three missing, who is affected, and that five of the imported ones haven't been opened. **Other recommendations that work:** call all ten today and fix the calendar without rushing; or send the link tomorrow, if you warn whoever makes Saturday's delivery, whose reminder goes out on Friday at 9. The calendar's color stays out.
- **The risk.** Efraín **falsely reassures**: imported doesn't mean on its date. “7 went in, but only 2 are on their day. 8 need fixing.” Otilia **exaggerates**: nothing was deleted. Two are fine and the original file is intact. “Eight of the ten deliveries aren't on their date, and they can be imported again.” If it's sent like this, someone making one of those eight deliveries may think they don't have one or go on another day, and the person waiting for the book goes without the visit. It hasn't happened yet. In the meantime, don't send the link until all ten have been checked. Even with all ten fixed, some risk remains: it isn't known whether another update turns the option off.
- **Present.** Decisions you can explain: counting “on its date” and not “imported”; or keeping what was seen apart from what was worked out. To Olinda: “The program warns when the date doesn't exist. May 12 exists, so it said nothing. We opened L1 and it's in May.”
- **Predict and check.** The new import adds 10 rows to the 7 that were there: 17. 12 are on their date: the 10 new ones and the old L6 and L7, which are now duplicated. “All 10 deliveries are on their date, and two appear twice” also works. The data matches: there are four on December 12, and the five in other months are still there. It doesn't show that each person will get just one reminder, or that the option will still be on after another update.

---

## Case B2 · Variant (another day)

A community center is holding a day of workshops on Saturday, November 28, 2026, from 10 a.m. to 6 p.m. It's going to print 300 copies of a 16-page booklet. Today is Thursday the 26th and it's 4 p.m. The print shop's program checked the file and left this report, which ends with “12 problems found”:

| Page | What's on it | Messages |
|---|---|---|
| 2 | Photo of the building | `WARN`: 180 |
| 4 | Four photos from other years | `WARN`: 190, 185, 170 and 160 |
| 5 | Three photos from other years | `WARN`: 150, 190 and 195 |
| 9 | Time and room of the 14 workshops | `ERROR`: missing font |
| 12 | Two logos | `WARN`: 120 and 110 |
| 15 | Map for finding the rooms, placed as a photo | `WARN`: 90 |

The other ten pages aren't in the report. The number next to `WARN` is the image's dots per inch.

The program's manual says:

> **`WARN`.** The page will print. The image has fewer than 200 dots per inch and may look blurry.
>
> **`ERROR`.** The page will be left blank.
>
> **Reading the report.** The report has one line per image or font, so a page can appear more than once. The check does not compare the pages with your original document.

Facts about the place:

- If the print run is confirmed today before 7 p.m., the booklets arrive on Friday at 6 p.m. If it's confirmed on Friday, they arrive on Saturday at 2 p.m.
- The time and room of each workshop aren't published anywhere else.
- Replacing page 9 with an image of that same page takes 20 minutes, and running the check again, 5.
- The print shop can make a test copy in 15 minutes, until 7 p.m.
- There are no sharper versions of the photos or the map.
- The booklet has a yellow cover.

Gladys coordinates the event. Today, before 7 p.m., Gladys decides whether to confirm the print run and what to fix first.

In the group chat, people have already given their opinion:

- Hernán: “Twelve problems in 16 pages: we have to call off the printing.”
- Noelia: “They're minor warnings and it prints anyway. Confirm it now.”

1. **Read the source with its conditions.** What happens to a page with `WARN` and what happens to one with `ERROR`? What does the 12 at the end count? Copy the sentences from the manual that back you up. Write down something the manual doesn't say that would help you.
2. **Write a finding that can be reproduced.** Write the technical report for someone who uses spreadsheets and doesn't know this program. The question is: how many of the 16 pages have any message, and how many will come out blank? Include the material, the steps, the result and what it doesn't show. The steps include what to do with each doubtful item: one that is missing, old, repeated or right on the limit.
3. **Summarize for whoever decides.** Write Gladys a summary of up to seven sentences.
4. **Describe the risk without exaggerating or falsely reassuring.** What's wrong with Hernán's sentence and with Noelia's? Show it with a fact and write how each one should read. Then separate what will happen if it's confirmed as it is from what only could happen, and say what to do in the meantime and until when: what has to happen for that measure to be over.
5. **Present, predict and check.** In one minute, tell Gladys the result and explain a decision you made while counting, with the alternative you ruled out. Gladys objects: “Eleven of the twelve messages don't stop the printing. Why waste time on a test?”. Answer. Finally, predict: page 9 is replaced with an image and the check is run again. How many `ERROR` and how many `WARN` does it give? Write the numbers and the reason before reading “To compare”.

### To compare (B2)

**Data at 4:30 p.m.** With page 9 replaced by an image, the check gives 0 `ERROR` and 12 `WARN`. The new one is for page 9: 140. Did you get it right? Explain the match or the difference.

- **Read the source.** With `WARN` the page prints and the image may look blurry (“The page will print”, “may look blurry”). With `ERROR` it's left blank (“will be left blank”). The 12 counts messages, not pages: there's one line per image or font (“one line per image or font, so a page can appear more than once”). The manual doesn't say how blurry an image at 90 looks or whether the pages without a message are right: it points out that it doesn't compare them with the original. Any of those works, or another one that is really missing.
- **A possible report.**
  - **What is being verified.** How many of the 16 pages have any message, and how many will come out blank?
  - **Material.** The report of the check on Thursday, November 26, 2026, and the program's manual. Copies saved with this report.
  - **Steps.** Open the check's report: it should end with “12 problems found”. Write down the pages that appear, once each, and count them. List separately the ones with any `ERROR`: according to the manual, those are left blank.
  - **Result,** on a separate sheet. 6 of 16 pages have a message: 2, 4, 5, 9, 12 and 15. One comes out blank: page 9. The other five print, with 11 images that may look blurry.
  - **What it doesn't show.** How those images will look on paper. Nor that the other ten pages are the same as the original.
- **A possible summary.** “Gladys, I need you to decide today, before 7 p.m., whether we confirm the 300 booklets and what we fix first. As the file stands, page 9 comes out blank: it's the one with the time and room of the 14 workshops, and that isn't anywhere else. Replacing it and checking again takes 25 minutes. Another five pages print with images that may look blurry; the one that matters is the map on page 15, which has the lowest quality, and we don't know yet whether it can be read. I recommend fixing page 9, asking for a test copy, which takes 15 minutes, looking at 9 and 15 and confirming before 7. If we leave it for tomorrow, the booklets arrive on Saturday at 2 p.m., with the event already under way.”
- **It can't leave out** what Gladys decides and by when, that page 9 comes out blank and what's on it, that the rest prints, and that it isn't known whether the map can be read. **Other recommendations that work:** fix page 9 and confirm without a test, if you say what goes unchecked; or print a separate sheet with the times. Confirming tomorrow is a possible choice only if you say they arrive once the event is under way. The cover color stays out.
- **The risk.** Hernán **exaggerates**: it's 12 messages on 6 pages, and five of them print. “One of the 16 pages comes out blank and it can be fixed today.” Noelia **falsely reassures**: with `WARN` the page prints, but the map may be unreadable, and there's also an `ERROR`. “Nearly everything prints, except page 9, which has the times.” What will happen, according to the manual: 300 booklets with no times. What could happen: the map can't be read. In the meantime, don't confirm until page 9 is fixed and the test has been looked at. Even then some risk remains: nobody has compared the other ten pages with the original.
- **Present.** Decisions you can explain: counting pages and not messages; or separating the one that comes out blank. To Gladys: “It's true that eleven don't stop it. The one left leaves the page with the times blank. And one of the eleven is the map. The test is 15 minutes and we still make it by 7.”
- **Predict and check.** With the missing font gone, `ERROR` goes down to 0. If you predicted 11 `WARN`, something is missing: page 9 is now an image and gets checked too. If you predicted 12, you had to say why: the new image could be under 200. Both predictions count if you explain the difference or the match. The data doesn't show that the times are readable on paper or that no workshop is missing from the image.

---

> Fictional cases written for Paths To, under the same license as the rest of the material (CC BY-SA 4.0).
