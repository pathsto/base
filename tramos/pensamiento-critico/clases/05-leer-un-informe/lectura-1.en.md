---
original: fe80bc12eac5
---
# Three questions for any failure (8 min)

When something fails, many organizations write a report that tells what happened. In the trade it's called a *postmortem*. It can be long and full of technical words. To start reading one, three questions are enough:

- **Impact**: what happened to the people or the activity, how many were affected and for how long?
- **Cause** (*root cause*): why did it fail?
- **Detection**: who or what first noticed that something was wrong, and when? It can be a person or an alarm.

## A worked case

A **fictional** report from a club:

> On Thursday the heated pool was cold in the morning. We cancelled classes from 7 to 11 and 64 people couldn't swim. The boiler had been off since the previous afternoon: after the gas meter was replaced, nobody opened the valve again. We realized at 7, when the first group touched the water. At 8:30 we found the closed valve.

| Question | What the report says | Why it goes there |
|---|---|---|
| Impact | 64 people couldn't swim, from 7 to 11. | It tells what happened to the people and for how long. |
| Cause | The gas valve stayed closed after the meter was replaced. | It explains why the boiler went off. |
| Detection | At 7, the first group touched the cold water. | It's the first moment when someone notices the problem. |

Three things were left out of the table, and each one gets confused with a row:

- **“The pool was cold in the morning”** is the failure. The impact is what that failure did to people. If the pool had gone cold on a day without classes, the failure would be the same and the impact would be different.
- **“Since the previous afternoon”** says when it started. At that point nobody had noticed, according to the report.
- **“At 8:30”** says when they found the cause. By then they had known there was a problem for an hour and a half.

Notice that there's one time for the start, another for detection and another for finding the cause. A report can give all three, and all three can be right. To place a fact, ask **which question it answers**. Being a time or a number isn't enough.

> **Source:** the definition of detection is adapted from the questions under “Detection” in [Incident response/Full report template](https://wikitech.wikimedia.org/wiki/Incident_response/Full_report_template), by the Wikitech community, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and our own example. The idea of impact as an effect on people or on the activity is told in our own words, based on [appendix D of *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).
