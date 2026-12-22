---
original: 39b5b3e66bc3
---
# Where each fact is (9 min)

The club's report fit in one paragraph. Real reports spread the information over several parts, and the same fact can be complete in one and summarized in another. It's worth noting **which part you found each thing in**, so you can go back.

## A real case

Between September 7 and 9, 2022, something small failed on Wikipedia: the suggestions that appear when you start typing in the search box. The [report](https://wikitech.wikimedia.org/wiki/Incidents/2022-09-09_Elastic_Autocomplete_Missing) is in English and the page is still marked as a draft. This is what it says:

| Question | What the report says | Where |
|---|---|---|
| Impact | For 4 to 8 hours, people typing in the search box often got strange suggestions that weren't very useful. | “Summary,” on the “Impact” line. |
| Cause | They were upgrading the search system. On the 7th, the preparation of the data the suggestions come from failed, and nobody found out. On the 8th they moved the traffic to the machines that had that data wrong. | “Timeline,” days 7 and 8. “Summary” only says it was an unexpected effect of the upgrade. |
| Detection | People who use Wikipedia noticed. The first warning it records is from 01:00 UTC on the 9th. No alarm went off. | “Detection” and “Timeline.” |

At 01:00, those people said they had been seeing it for about an hour. The report doesn't give the exact time when the first one noticed. It does say who noticed and when they told others. So, as the detection time, we note that first warning, even if the team finds out later.

It's different if a report only tells something they did once they already knew, such as asking for a repair. That time isn't the detection: it gives the latest time they could have noticed.

Look at three things in that table:

- **The cause has no heading of its own.** If you search for the word *cause*, you find it in a sentence praising the person who discovered it, and it doesn't say there what it was. You have to go to the timeline.
- **“4 to 8 hours” only makes sense once you read “Timeline.”** The problem started at 00:18. At 05:10 they changed the way of searching, but some old suggestions could stay stored for three more hours. That's why it gives a minimum and a maximum.
- **Something isn't there.** The report doesn't say how many people saw those suggestions.

The order we followed:

1. Read the summary and note what answers each question.
2. Go to the timeline and the other parts to complete or correct.
3. Write next to each fact where it is.

If two parts say different things, note both with their place. Choosing only one hides a question worth asking.

## Complete the reason

There's another line in the timeline: at 02:13, someone takes the problem to the channel where the team in charge of the search system talks.

Write on paper: “Detection is at 01:00 and not at 02:13 because ______. The 02:13 line is useful for knowing ______.”

Keep your answer for the check.

> **Source:** the case is adapted from [Incidents/2022-09-09 Elastic Autocomplete Missing](https://wikitech.wikimedia.org/wiki/Incidents/2022-09-09_Elastic_Autocomplete_Missing), by the Wikitech community, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, explanation without technical terms and arrangement in a table.
