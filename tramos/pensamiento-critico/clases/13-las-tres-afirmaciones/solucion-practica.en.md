---
original: 9257229db0cc
---
# To review your three cards

You chose your own claims, so your cards will be different from these. Review them first with the criteria. Then read the example.

## Criteria for any claim

| Line | It's right if… | Correct it if… |
|---|---|---|
| Claim | It says one thing and goes no further than the passage. | It has an “and” that joins two facts, or adds something the report doesn't say. |
| Where it is | With the section and the passage, someone else can find it. | The passage is missing, or you cut it short and changed what it says. |
| Would support it | It names a record and what it would have to show. If the claim were false, you wouldn't expect to see it. | You put “that the report says so” or something you'd see just the same if it were false. |
| Would rule it out | It's a result that can't be true along with the claim. | You put “that it's a lie,” something from another day or another place, or “that there's no data” without saying why it would have to be there. |
| Wouldn't decide it | It explains why that result leaves everything the same. | That result, looked at closely, does rule it out. |
| Who would have the evidence | It names someone and says whether it's public, or that you don't know yet. | It's empty, or you took its not being public as a sign that it's false. |

If all three pieces of evidence are internal to Cloudflare, that's fine. A report about a failure tells many things that only the company could record. The dossier goes on all the same: “according to the company, this happened; we didn't see that record, because it isn't public” is a result too.

**Depending on what you chose:**

- **A time or a duration.** The evidence is a record from that moment. A clearly different time, from a clock that's right, rules it out. If the measurement comes from outside, note what it takes as the beginning and the end.
- **A quantity or a percentage.** You need the count, and to know what total it's out of. A clearly different number rules it out. Rounding doesn't.
- **A cause.** One thing having happened after another isn't enough to support it. You need something that shows how one produced the other. It would be ruled out if the effect had begun before the cause. “It wasn't the result of an attack” is about the cause too: an attack that same day doesn't rule it out. It would be ruled out by a record showing that an attacker made or triggered the change that took those data centers offline.
- **Something that was done**, such as a test or a review. The evidence is a record of that step. Its not being listed rules the claim out only if that record always saves those steps and is complete.
- **Something that didn't happen**, such as the change not affecting any data center at 03:56. A single data center affected by the change at that time rules it out. To support it, you have to go over the records where that case would have had to show up.
- **What would have happened** (*would have*). There's no record of something that didn't happen. You can imagine a test: repeating the change on a trial network, with and without the improvement. It's hard. If you can't think of a test like that, change it.
- **A promise.** It's about the future. It's better to change it.

## The sentence that wasn't usable

Two examples. Others work too, if you gave the reason.

- **“We take availability very seriously,”** in “Remediation and follow-up steps.” It's a judgement about themselves. With outages or without them, they can go on saying it. It's better to change it.
- **“Significant reliability improvements,”** in “Background.” It says the new design brought important improvements. It's vague: it doesn't say how much or in what. It can be rewritten: “Since they moved to the new design, those data centers have been out of service for fewer minutes a month than before” (my measure). It would be ruled out by a record with the same number of minutes or more. That brings down my version. The company may have had another measure in mind. My version also says less: it doesn't show that the design was the reason.

## A sample dossier

**Card 1**

| Line | What goes in it |
|---|---|
| Claim | The outage started at 06:27 UTC. |
| Where it is | “Introduction”: “started at 06:27 UTC.” |
| Would support it | The requests handled by each of the 19 data centers, minute by minute: normal until 06:26, and starting to fall at 06:27 or a very few minutes later. |
| Would rule it out | That in that record all 19 are already down at 06:15, or go on handling requests as usual until 06:40. |
| Wouldn't decide it | That the report's timeline also says 06:27. The same company wrote it. |
| Who would have the evidence | Cloudflare, for each data center. It isn't public, as far as I know. Someone who measures traffic from outside might have a part of it. |

**Card 2**

| Line | What goes in it |
|---|---|
| Claim | The outage affected 50% of the requests Cloudflare handles. |
| Where it is | “Incident timeline and impact”: “impacted 50% of total requests.” |
| Would support it | The count of requests during the outage, compared with a normal moment: half of them failed or didn't arrive. |
| Would rule it out | That in that count, even at the worst moment, only 20% failed or were missing. |
| Wouldn't decide it | The report's chart. It shows a drop, and the vertical axis has no numbers. |
| Who would have the evidence | Cloudflare. It isn't public, as far as I know. |

Two questions remain, and they're worth noting on the card:

- **The report doesn't say whether the 50% is the worst moment or an average.** That's why the line that rules it out says “even at the worst moment”: that way it clashes with both readings.
- **It doesn't say what counts as impacted either.** This card assumes requests that failed or didn't arrive. If delayed ones counted too, they'd have to be added to the count.

**Card 3**

| Line | What goes in it |
|---|---|
| Claim | The stepped rollout plan left the data centers with the new design for the last step. |
| Where it is | “Remediation and follow-up steps,” under “Process”: “not include an MCP data center until the final step.” |
| Would support it | The plan for the change, written before applying it, with those 19 data centers only in the last step. |
| Would rule it out | That one of those data centers appears in an earlier step of the plan. |
| Wouldn't decide it | That those data centers were the last to receive the change. It could have turned out that way because of a delay, even if the plan said something else. |
| Who would have the evidence | Cloudflare. It isn't public, as far as I know. |

**Why these three.** They're about different things: when, how much and how it was done. If the first were false, the cause would have to be reviewed. If the second were, the size of the outage. If the third were, the explanation of why they didn't see it earlier.

**What we don't know yet.** No card says whether the claim is true. That means looking for the evidence, and we haven't looked for it yet.

**The prediction.** There's no right number. If you expected almost everything to be checkable from outside, look at which lines made you change your mind.

## The left-luggage office (fictional case)

**I ask for the bag sheet and the lock's record.**

- **The sheet decides A.** It would be supported if every number that came in has its collection time or is among those in storage on the 31st. It would be ruled out by a number that came in, that nobody collected and that isn't among those in storage. One is enough.
- **The lock's record decides B, in part.** It would be ruled out if the first opening on January 14 were at 6:40: through that only door, nobody could come in at 6:00. An opening at 6:00 or a little earlier supports it and doesn't settle it, because it could have been someone from the cleaning staff.

**Why not the other two:**

- **The complaints book** is the most tempting for A. It's empty and that looks like good news. But someone who loses a bag may complain by phone or not complain. Its being empty fits with no bag having been lost and also with one having been lost. Besides, you already know what it says.
- **The sign** repeats what the leaflet says about every day. It doesn't tell what happened on the 14th.

**C** isn't usable as it is. “Safest” doesn't say how it's measured, and the second sentence brings an excuse for any complaint. It can be rewritten: “In January fewer bags were lost here than at the city's other left-luggage offices” (my measure). Checking it would take the sheets from the other places. Leaving it aside and deciding with A and B is fine too.

> **Source:** the passages are brief quotes from [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman, with no open license. The rest is told in our own words. The cards and the left-luggage case are from this class.
