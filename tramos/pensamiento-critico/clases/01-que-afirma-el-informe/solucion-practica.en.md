---
original: e3d03ee1e3c1
---
# A worked answer to compare with

Your parts may be different. What has to match is the reason for each label.

## The nine sentences

Under **What I have**, every row says “the report says so”: so far we have only read. Words without a measure are in bold.

| No. | Part, in our own words | Label | What I'd look at | What I'd see if it were false |
|---|---|---|---|---|
| 1 | There was an outage on June 21, 2022 that affected traffic in 19 data centers. | Checkable | That day's traffic in each center. | Normal traffic in one of the 19, or an outage in another one. |
| 2 | It's a pity it was those ones. | Opinion (a judgement) | — | — |
| 2 | Those 19 handle a **large** part of the world's traffic. | Checkable once it has a measure | What percentage of the traffic goes through them. | A lower percentage than the one we set. |
| 3 | The outage was caused by a change. | Checkable | The list of changes and what happened when it was undone. | The outage began before the change, or continued after it was undone. |
| 3 | The change was part of a **long** project to withstand failures better in the busiest places. | Checkable; “long” needs a measure | The project documents and its start date. | The change isn't in the project, or the project had another purpose. |
| 4 | The change was to the network configuration in those places. | Checkable | What was modified and where. | Something else was modified. |
| 4 | The outage began at 06:27 UTC. | Checkable | The time at which traffic drops. | A drop at another time. |
| 5 | The first center came back at 06:58 UTC. | Checkable | The time at which each center recovers. | No center recovered at that time. |
| 5 | By 07:42 UTC they were all working, and working **well**. | Checkable; “well” needs a measure | Each center's traffic and errors, compared with another day. | A center with more errors than usual. |
| 6 | Depending on where you were, you may not have been able to open sites that depend on Cloudflare. | Checkable | Access tests from different places at that time. | Trouble-free access from everywhere. |
| 7 | In other places, the service stayed **normal**. | Checkable; “normal” needs a measure | Errors in the other centers, compared with another day. | More errors than usual. |
| 8 | They apologize. | Something else | — | — |
| 9 | It was the company's own error. | Partly checkable | Who made the change. | Someone from outside made it. |
| 9 | It wasn't an attack or anything malicious. | Checkable | The access logs and who authorized the change. | Access that nobody authorized. |

**The count.** There is one clear judgement, in sentence 2, and an apology, in 8. If you counted one or two, that's fine as long as you explained why. If you had predicted many more, perhaps you expected a company to defend itself with opinions. Here almost everything can be checked, and we haven't checked anything yet: we have Cloudflare's word.

**Two debatable labels.**

- **Sentence 8.** You can see that the report includes an apology by reading it. How sorry they are can't be measured. The apology doesn't tell you how the outage unfolded, so it goes under “something else.” If you wrote “opinion” because it expresses a feeling, that's a good reason.
- **Sentence 9, “error.”** Who made the change can be checked. Calling it an “error” also says it should have been avoided, and that is already a judgement. What matters is having separated the two.

Sentence 9 often gets labelled an opinion because we can't see the logs from outside. That changes what we have, not the kind of statement.

## The measures

- **The “large” part of the traffic.** In “Incident timeline and impact,” after the timeline, the report says those places are 4% of its network and that the outage affected 50% of total requests. That doesn't measure exactly the same thing: it's about the requests affected that day, while the introduction is about what those centers handle. It helps, and the difference is worth noting.
- **The “long” project.** “Background” says they had been at it for 18 months.
- **“Well” and “normal.”** The report gives no measure in words for either of them. “I didn't find it” is also a result.

**The count of cities.** There are 19 names, which matches the first sentence. That one you did check. It shows that the report is consistent with itself on that number. It doesn't show that those 19 centers failed, because the same company wrote both parts.

## The El Junco club (fictional case)

- **15:20.** Checkable: the regatta record or the notice that was sent.
- **Above 40 km/h.** Checkable: the record from a nearby wind gauge.
- **“The decision was right.”** Opinion. It sits next to two facts and looks like one more, but no record says what “right” is. “The decision followed the rules” would be checkable, if the rules set a wind limit.
- **18 of 20 said the club takes good care of them.** Checkable: you count the answers. What gets checked is **what they said**. That the club takes good care of them is still a judgement, theirs.
- **Nobody was hurt.** Checkable, even though it says something did not happen. A single record of an injury would show it's false.

The trap is in the survey. The word “good” makes it look like an opinion, and the numbers make it look like proof that the club takes care of people. It's neither.

> **Source:** the facts about the outage come from [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman, Cloudflare, with no open license. They are retold in our own words. The labels belong to this class, not to the report.
