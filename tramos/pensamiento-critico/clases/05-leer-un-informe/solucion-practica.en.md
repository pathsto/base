---
original: f0507564cc0c
---
# Three cards to compare

Your words can be different. What has to match is which question each fact answers and where it is.

## 1. The sample report

| Question | What it says | Which part it's in | How it knows |
|---|---|---|---|
| Impact | About 1,210 million searches were lost. | “Impact” | It estimates it, and doesn't explain how. |
| Impact | It didn't affect revenue. | “Impact” | It states it. |
| Impact | It lasted 66 minutes. | “Summary” | It states it, and it can be checked against “Timeline.” |
| Cause | An exceptional load combined with a *resource leak* that appeared when searching for a word that wasn't in the works. | “Root Causes” | It states it. At 15:18, “Timeline” says they found it in the logs and confirmed it in the code. |
| Detection | The monitoring system noticed many error responses and alerted the person on duty. | “Detection.” The time, 14:55, is in “Timeline.” | It states it. It doesn't show the alert. |

**Trigger:** a sudden increase in traffic activated a defect that was already there. It goes separately, because it says what set off the failure that day.

If you wrote “it shows where it comes from” for the cause because of the 15:18 line, that's fine too. It names two things you could ask for: the logs and the code.

**The four times:**

- **14:54.** The outage starts. It's useful for the impact: since when.
- **14:55.** The person on duty gets the alerts. Detection.
- **15:01.** They declare the incident and get organized. It doesn't answer any of the three: they had already detected it and didn't know the cause yet. It's useful for knowing how long they took to coordinate.
- **15:18.** They find the *resource leak*. It's the discovery of one part of the cause. It isn't detection.

**The sum.** From 14:54 to 16:00, when the report marks the end of the outage, there are 66 minutes. It matches. It shows that the report is consistent with itself on that fact. 15:36 is in capitals and can be confusing: by then the outage was mitigated, meaning the damage was already smaller, but it wasn't over yet.

## 2. The real report

| Question | What it says | Which part it's in | How it knows |
|---|---|---|---|
| Impact | Depending on where you were, you may not have been able to open sites that depend on Cloudflare. | “Introduction” | It states it. |
| Impact | The outage affected 50% of requests, even though the 19 data centers that failed are 4% of the network. | “Incident timeline and impact,” after the timeline | It states it. The chart shows the drop, but the vertical axis has no numbers. |
| Impact | From 06:27 until 07:42 UTC at the latest. In between, they gradually came back. | “Introduction” and timeline | It states it. |
| Impact | How many people, how many sites and how much money. | Looked for in all four parts | It doesn't say. |
| Cause | A change to the rules that decide which addresses are advertised to other networks left some lines in the wrong order. An important group stopped being advertised and those places became unreachable. | “Incident timeline and impact,” before the timeline, and “Technical description” | It shows where it comes from: it publishes the lines of the change. |
| Cause | The change was applied in stages, but the data centers with the new design only came in at the last one. That's why they didn't see the error earlier. | “Technical description,” second paragraph, and “Process” | It states it. |
| Detection | Who or what noticed, and at what time. | Looked for in all four parts. It isn't in the rest either. | **It doesn't say.** |

**The 19 data centers offline** are the failure. The impact is what happened to people trying to open those sites. If you noted them separately, or next to the impact to show its scope, that's fine.

**The 50%.** If you wrote “it shows where it comes from” because of the chart, that's fine too, as long as you noted its limit: you can see there was a drop, but without numbers on the vertical axis the figure can't be checked.

**Detection.** At 06:32 the company declared an internal incident. To declare it, it already had to know something was wrong. So, if the times are right, they noticed between 06:27 and 06:32. That's as far as you can get. The report doesn't say whether an alarm, someone on the team or a customer raised it. I'd ask: who or what raised it first, and at what time?

Two answers are tempting and don't work:

- **“06:32, detection.”** That's when they declared it. In the sample report you saw that those moments can be apart: 14:55 and 15:01.
- **“06:58, because that's when they discovered it.”** At 06:58 they found and understood the cause. At 06:51 they had already made a change to confirm it. In the timeline, both times are about the cause. The introduction adds another event at 06:58, the first data center coming back, and that fact is useful for the impact.

**Three possible times.** If you chose others, check that the reason is of the same kind.

- **06:27.** Impact: the outage starts. It also supports the cause, because it's when the change reaches those places. The two things coinciding doesn't prove it on its own. The explanation about the order of the rules is what links one to the other.
- **06:32.** It puts a limit on detection. It doesn't show that they noticed in that minute, or how.
- **07:42.** Impact: they finish undoing the change and, according to the introduction, by then all the data centers were working. It doesn't say when each one came back.

**The charts.** They support the impact: you can see when requests drop and when they come back. They aren't enough to check the 50%, and they don't say why requests dropped. The second one having the time of the change marked helps you compare, and the company put that mark there.

**The prediction.** There isn't a right one. If you expected the cause to be the weakest, since it's the most technical, here it's the most detailed, and something that seems simple is missing. One part being very well explained says nothing about the others.

## 3. Side by side

- Detection. The sample report has a line for it and Cloudflare's doesn't. When there's a dedicated line, the gap is in plain view if nobody fills it in. Another difference is fine too if you show it in both texts.
- Appendix D is fictional. It's good for learning to read and doesn't prove what happens in reality. Even if it were real, it would be a single case.

## 4. The senior center (fictional case)

| Question | What it says | Which part it's in | How it knows |
|---|---|---|---|
| Impact | About 30 people couldn't request an appointment. | “Cause” | It estimates it, and doesn't explain how. |
| Impact | Until Thursday at 16:20. It doesn't say since when. At the latest, Tuesday at midday, because it had already happened to Norma. | “Solution” and “Acknowledgements” | It states the end. It doesn't say the start. |
| Cause | The memory filled up: the machine doesn't delete old messages by itself and nobody knew. | “Detection” | It states it. The technician saw it. |
| Detection | Norma told them on Tuesday at midday that she couldn't leave a message. | “Acknowledgements” | It states it. |

**The headings mislead.** Under “Cause” is the impact. Under “Detection” is the cause, and it even uses the verb *detected*. Detection ended up in the acknowledgements.

**It matters for deciding.** If detection were on Thursday at 16:00, the problem would have been solved in twenty minutes. With Norma's warning, more than two days went by. Read the first way, the center reacted right away. Read the second way, what happens when someone raises a problem needs reviewing.

**Two questions that help:**

- Where do the 30 people come from? If the answering machine wasn't recording, their calls weren't left there. Maybe the phone company counted them, or they complained later.
- What did they do with Norma's warning between Tuesday and Thursday?

It's also useful to ask when the last message was recorded: that way they'd know since when it had been failing.

> **Source:** the facts in the sample come from [appendix D of *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). Those in the real case come from [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman, with no open license. They are told in our own words. The cards belong to this class, not to the reports.
