---
original: b3b6b8aa8ae0
---
# One possible report, and how to check yours

## One possible report

**Summary**

> Aldo, I need you to decide on Monday the 9th whether the computer gets reinstalled on Tuesday. Today the backups aren’t enough: the ones from the 6th, 7th and 8th copied 0 files, even though the log says “OK.” The last one with files is from Thursday the 5th and has 45 of the 48 recordings. If we reinstall as things are, at least 3 are lost, and maybe more, because of the 5 that were tested, one gave an error. I recommend copying the whole folder to the external disk on Monday night, after saving the last show, and checking that the copy has all the files and that they play. It takes two hours. If there isn’t time, it’s better to move the reinstallation to Tuesday the 17th.

**Technical report**

> **What is being verified.** How many of the 7 backups from November 2 to 8, 2026 have files, and how many recordings does the last one with files cover?
>
> **Material.** `backup.log`, copied on Sunday the 8th at 10:00 a.m., and the `grabaciones` folder, looked at at the same time.
>
> **Steps.**
> 1. Open `backup.log`. You should see 7 lines, from November 2 to 8.
> 2. In each one, read the number after *files copied*. Don’t use *status*: it says OK in all seven.
> 3. Count the ones that have 0 and write down their dates.
> 4. Find the last one with a number greater than 0 and compare it with the number of files in the folder.
>
> **Result.** 3 of 7 backups have 0 files: the 6th, 7th and 8th. The last one with files is from the 5th: 45. The folder has 48. 3 are missing. Of 5 files from that backup that were opened, 1 gave an error: `2026-10-20.wav`.
>
> **What it doesn’t show.** Why it copied 0 files. What state the 40 that weren’t opened are in. Whether the original of `2026-10-20.wav` is damaged too.

## How to check others

Your report can have another order, other words and another recommendation. Look for this:

| It has to be there | Why |
|---|---|
| The 6th, 7th and 8th copied 0 files | It’s the finding. “OK” doesn’t say that anything was copied |
| 45 of 48 | It’s what the last backup with files covers |
| 1 of 5 gave an error and 40 are still unopened | Without this, 45 looks like a safe number |
| Reinstalling deletes the folder | It’s the impact: afterward there’s nowhere to get them from |
| A measure before deleting | Aldo decides on Monday |

| It can’t say | Why |
|---|---|
| “7 of 7 backups went well” | It copies the *status* and doesn’t look at how many files there are |
| “They’ve failed since the disk was replaced,” as a cause | It happened at the same time. Nobody checked it. As a possibility to look into, it’s fine |
| “20% of the recordings are damaged” | They’re 5 files and it doesn’t say how they were chosen |
| “3 recordings were lost” | They’re still in the folder. They’d be lost on reinstalling |

**Other reports that work.** Someone can verify only “how many backups have files?” and answer 4 of 7. That works if they then say that none of them has all 48. Recommending a move to the 17th directly works too. In that case there’s one more thing to say: if the backups stay at 0, the one from Thursday the 5th gets deleted once seven newer ones have piled up. Waiting isn’t enough without copying the folder.

**A fine detail.** If you recommend copying on Monday morning, that night’s recording is missing. It doesn’t invalidate your report: write it down and correct the time.

The window and the names of the other files stay out.

**If you ran out of time,** look at what you wrote first. With the result and its limit, the report is already useful. If you started with the material and didn’t get to the result, change the order next time.

**If you didn’t see the zeros,** it’s not unusual: “OK” appears seven times. Write down at what point in the reading you could have found them.

> **Source:** the case and its analysis are our own.
