---
original: 513deda489ab
---
# Compare the rule before the number

The files you wrote can have more than one correct result. What has to hold is that your rule is written down and that following it gives your rows.

## Locate the parts of a report

1. “it must allow any reader to perfectly replicate your method.” The book uses *replicate* in the everyday sense of repeating. In The Turing Way, *replicable* means something else: the same steps with different data.
2. The list of materials and a detailed description of the procedure, in chronological order.
3. The data goes in *Results* and the interpretation in *Discussion*. The sentence is “In the Results section, you should avoid interpreting or explaining your data, as this belongs in your Discussion section.”
4. The sentences:

| Sentence | Section | Why |
|---|---|---|
| a | *Materials and Methods* | It says what was looked at |
| b | *Materials and Methods* | It’s a rule of the procedure |
| c | *Results* | It’s what was obtained |
| d | *Discussion* | It interprets; the list doesn’t show it |
| e | *Appendices* or *Materials and Methods* | The book sends full tables to the appendix. It’s also the starting material, so both placements work |

## Write the file

One possible file:

- **Finding.** Of the 10 tools returned by April 17, 2026, 3 came back after their due date.
- **Material.** The center’s loan spreadsheet, copied on Friday, April 17, 2026, at closing time, with 12 rows (P01 to P12). The copy is saved with this file.
- **Steps.**
  1. Set aside the rows with an empty Returned column. You should have 10 left.
  2. In each row, take the Due date. If the note says it was renewed, use the new date.
  3. Mark the rows where Returned is later than that date. If it’s the same day, don’t mark it.
  4. Count the marked rows and write down their numbers.
- **Result.** 3 of 10: P02, P06 and P09. The other 7 came back on time.
- **Interpretation.** Maybe the person who said it was remembering the longest delays: the saw, 4 days, and the ladder, 3.
- **What it doesn’t show.** Why they came back late, or whether the same happens in other months. Nor that the dates were written down correctly.

With that result, “always” doesn’t hold up. The interpretation, on the other hand, is an assumption: the spreadsheet doesn’t show what that person had in mind.

## Look for another reading

| If the rule is… | Total | Rows |
|---|---|---|
| The one in the file above | 3 of 10 | P02, P06, P09 |
| The same day also counts as late | 6 of 10 | Adds P01, P05, P07 |
| The renewal is ignored | 4 of 10 | Adds P04 |
| Overdue tools that haven’t come back also count | 4 of 12, or 4 of 11 if you set aside P11, which isn’t due yet | Adds P08 |
| Late returns are divided by all the loans | 3 of 12 | P02, P06, P09 |
| The list is checked from bottom to top | 3 of 10 | P02, P06, P09 |

The last reading changes nothing, so there’s no need to specify the order. The others change the number of late tools or the overall total, and the step has to decide between them.

The third and fourth both give 4 late tools. One adds P04 and the other adds P08. If the file only said “4 late,” nobody would notice they had counted different things. The list of rows is what lets you see it.

## A finding about a real source

The advisory has 14 entries.

| Rule | Total | Entries |
|---|---|---|
| The title says use-after-free | 5 of 14 | CVE-2026-84119, 84120, 84121, 84122 and 84124 |
| The title or the description says it | 6 of 14 | Those above and CVE-2026-84641 |
| The title **starts** with *Use-after-free* | 3 of 14 | CVE-2026-84120, 84122 and 84124 |

All three counts are done correctly and answer different questions. The third leaves out two titles that say “Sandbox escape due to use-after-free,” so it only works if the finding is about how the title starts.

The browser finds 6 matches. If you counted only titles, the extra one is in the description of CVE-2026-84641: “A malicious IMAP server can trigger use-after-free and heap-memory disclosure.”

One possible finding: “In MFSA 2026-87, accessed on December 22, 2026, 5 of the 14 entries name use-after-free in the title.”

**What you can’t claim:** that the other 8 or 9 entries are another type of flaw. Some entries have no description, and two mention memory corruption without saying which kind. The advisory tells you how Mozilla describes the flaws. You didn’t check them in the program.

## Four people repeat the same file

| Person | What you can say | First difference | Change to the file |
|---|---|---|---|
| Bruno | Reproduced the result: same material, same total, same arrivals | None | Their result calls for none |
| Carla | Didn’t reproduce it, even though the total matches. Included E5 and missed E1 | Step 2, for E5. E1 was an execution mistake | Write: “Mark arrivals before 9:00 a.m. and after 5:00 p.m. Exactly 9:00 a.m. and exactly 5:00 p.m. are within opening hours” |
| Darío | Doesn’t contradict Lola. Counted from another version of the logbook | Material | None is essential: the file already said to use the photo. Step 1 could reinforce it: “In the photo, look at the time…” |
| Elsa | Reproduced the count. The conclusion about opening hours doesn’t come from those steps | None in the result | Separate result and interpretation. Deciding on opening hours would take other data, such as more days or the reasons for the arrivals |

Carla’s case is the most misleading one. E5 arrived at exactly 5:00 p.m., and the original step didn’t say what to do with that edge. E1, at 8:40 a.m., was outside opening hours under any reading: that one was an oversight. The new step helps with both, because it names both ends.

Darío’s result supports a different finding: “With Sunday’s additions, it was 5 of 9.” If the two added times are correct, that one describes Saturday better. Even so, Lola’s still says what was in the photo. It would help to add “according to the logbook, on Saturday at 8:00 p.m.” to the sentence.

> **Sources:** The Turing Way Community, [“Definitions”](https://book.the-turing-way.org/reproducible-research/overview/overview-definitions/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Suzan Last, [Technical Writing Essentials](https://openlibrary-repo.ecampusontario.ca/jspui/bitstream/123456789/636/6/Technical-Writing-Essentials-1563391799.html), §7.6 (2019), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Mozilla, [MFSA 2026-87](https://www.mozilla.org/en-US/security/advisories/mfsa2026-87/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection of quotes, count and original analysis.
