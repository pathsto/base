---
original: cc082657c73b
---
# Answer an objection and choose your finding (130 min)

**Allowed help: none for placing, answering and choosing.** To understand the report you can use the table below, a dictionary or a translator. You don't need another person or an assistant.

**Where to stop:** if you've just read the three blocks, this is a good moment to leave it and go on another day. Within the practice, the best place to stop is at the end of part 2. If you need another break, stop when you finish the practice, before the planted error.

You're going to answer objections with the timeline in the report [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If the page doesn't open or has changed, use the [copy from June 22, 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If that doesn't open either, use the summary at the end and note that you didn't see the page.

| In the report | What it means |
|---|---|
| *outage* | A break in the service. |
| *data center*, *location* | A place with computers that handle requests. |
| *deploy*, *rollout* | Putting a change into operation, one place at a time. |
| *MCP* | The internal name of the 19 data centers with the new design. |
| *offline* | Out of reach: nobody can get to that place. |
| *router* | A device that decides where the traffic goes. |
| *revert* | To undo a change. |
| *Incident closed* | They considered the incident finished. |

## 1. Three objections to start with (45 min)

We wrote these three cards for the class. They're about what the company says, and there may be one that doesn't hold up.

| Line | Card 1 | Card 2 | Card 3 |
|---|---|---|---|
| Claim | According to the company, the outage started when the change reached the data centers with the new design, at 06:27 UTC. | According to the company, the outage left people who use Cloudflare all over the world without service. | According to the company, the outage ended at 08:00 UTC. |
| Source | Report, timeline, 06:27. | Report, introduction and list of cities. | Report, timeline, 08:00. |
| Passage | “The rollout reached the MCP-enabled locations” | “affected traffic in 19 of our data centers” | “Incident closed.” |
| Verdict | Supported. | Supported. | Supported. |
| Why | At that time, the change reaches those places and the incident starts. | There are cities in the Americas, Europe, Asia and Oceania. | At that time they consider the incident finished. |
| How far it goes | It doesn't show what happened inside the equipment. | It doesn't say how many people it was. | It doesn't say when each place came back. |

Someone read them and objected, once per card. This is a **fictional** character:

- **To 1:** “The change was already in place at 03:56. It's false that it arrived at 06:27.”
- **To 2:** “Oh, sure, ‘all over the world.’ You name four continents and that's it, as if there were nothing else.”
- **To 3:** “Closing an incident can be paperwork. With that line I don't know whether it was still failing at 07:59.”

Do this with each one, **15 minutes per card** at most:

1. Write the objection in its strongest version. If it already is, copy it.
2. Write down what the card's fact is. Note what the objection is aimed at: the premise, the evidence or the step. Say what falls if it's right.
3. **Before opening the report**, note what you expect to find and what you'll end up doing: showing a fact, narrowing or acknowledging.
4. Look in “Incident timeline and impact.” Look also at the lines before and after the time the card names. If that isn't enough, read the first two paragraphs of “Introduction.”
5. Copy the time and the passage you use, in ten words or fewer.
6. Write the answer in one or two sentences. If the card changes, write it again.
7. Suppose your answer is true. Is the objection just as strong? If it is, correct it.

Compare with what you expected. If it doesn't match, that doesn't mean you reasoned badly: write what you were taking for granted and which line made you change.

**To pick up again:** keep the three answers and what you expected.

## 2. An objection to your card (40 min)

Take your three cards from class 14. If you don't have them, use these, which are complete:

| Line | Card A | Card B | Card C |
|---|---|---|---|
| Claim | The outage started around 06:27 UTC. | The outage affected 50% of the requests Cloudflare handles. | According to the company, undoing the change took 44 minutes. |
| Source | [Kentik's measurement](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), another company, with data from the networks it observes. | Report, below the timeline. | Report, timeline, 06:58 and 07:42. |
| Passage | “Beginning at 6:29 UTC” | “impacted 50% of total requests” | “Work begins to revert”; “last of the reverts has been completed” |
| Verdict | Supported, with a two-minute difference. | Couldn't be decided. According to the company, it was 50%. | Supported. |
| Why | It puts the start two minutes later than the report, and measured it separately. Before looking, I noted that I would accept a few minutes' difference. | The number comes from the company. I didn't find the count. | From 06:58 to 07:42 there are 44 minutes. |
| How far it goes | Only the company gives the exact minute. It doesn't show each data center. | It doesn't say whether it's the worst moment or an average. | The times are the company's and have no seconds. |

1. Choose the card you'd most like to tell. Write its premise, its evidence and its step, one line for each.
2. Write three objections, one for each place. These questions help:

| Place | Questions for objecting to yourself |
|---|---|
| The premise | Does any other line give another time or tell something else? |
| The evidence | Who says it? What did they measure? How did they know? |
| The step | If the fact is true, what else could have happened? Is it about the same thing as my sentence? Did I say more than it shows? |

3. Keep the one that would bring more things down if it were true. Answer it with the seven steps from part 1.
4. For the other two cards, write in one line the strongest objection you can think of and what you'd do: show, narrow, acknowledge or keep looking.

**If you'd rather have someone else object**, give them the card and ask: “What doesn't convince you?” Listen without defending yourself, write what they said in its strongest version and ask whether that's it. If you don't have anyone, you're not missing anything: go on with your own.

**If the timeline has nothing about your objection**, go back to the card's source. If it hasn't turned up in ten minutes, write “I can't answer that yet,” say where you looked, and narrow the claim or change the verdict. With that the part is complete.

**To pick up again:** keep the objection, the answer and the card as it ended up.

## 3. A new case (20 min)

**Fictional** case. A group of cyclists counted how much an avenue's bike lane is used. On Monday, the city decides whether to keep it or remove it. The report says:

> “(A) 400 bicycles a day use the bike lane. (B) Most people use it to go to work.”

What they did:

- They put a sensor on the ground that adds one every time a bicycle crosses it. It was there from 6:00 to 22:00, on a single Wednesday, with no rain.
- It counted 400 crossings: 150 between 7:00 and 9:00, 140 between 17:00 and 19:00, and 110 during the rest of the day.
- Before installing it, they crossed it 50 times. It recorded 50. When they removed it they did the same, and it recorded 50 again.

Three messages came in:

1. **The owner of a store, who wants the parking spaces back:** “You people count whatever suits you. Anyone who goes and comes back adds two for you. No way it's 400 bicycles!”
2. **An engineer, who congratulates the group:** “Beautiful work! Just one thing: those sensors usually count badly. I wouldn't trust the number.”
3. **A neighbor:** “At those times people also go to study.”

Answer the three messages. Then choose a finding to take to the city and write its limit.

## 4. Choose your finding (15 min)

Go back to your dossier. You can choose among your three cards, as they ended up after the objections. If you used the prepared ones, choose among A, B and C.

1. Complete the table:

| Finding, in one sentence | Is it supported? With what? | Who would decide differently if they knew it? | Limit in one sentence |
|---|---|---|---|

2. Choose one. For “who,” think of a specific person. For example, someone who coordinates changes in a network, or someone who decides whether their store depends on a single company.
3. Write why that one and not another. If none meets the three criteria, narrow the one that's closest.

There isn't a single correct finding. Keep it with its source, the passage, the objection and your answer: it's what you're going to use in Writing.

## 5. Contrast (10 min)

On the site, paste the answers from part 1, your objection with its answer, the bike lane case and your finding. Before opening the solution, note which answer you're least sure of and why. Then compare.

## If a page doesn't open

A summary of the report's introduction and timeline, in our own words. The times are UTC.

| Time | What the report tells |
|---|---|
| 03:56 | They put the change in the first place. It doesn't affect any, because the previous design is used there. |
| 06:17 | The change reaches the busiest places, except the ones with the new design. |
| 06:27 | It reaches the ones with the new design. The incident starts and those 19 go offline in a short time. |
| 06:32 | They declare an internal incident. |
| 06:51 | They make a first change on a router to verify the cause. |
| 06:58 | They find and understand the cause. They begin to undo the change. |
| 07:42 | They finish undoing the last one. It was delayed because some people were undoing what others had fixed, and the problem came back now and then. |
| 08:00 | They close the incident. |

The introduction adds that at 06:58 the first data center came back, that at 07:42 all of them were already working and that in other places Cloudflare went on running normally.

**Kentik** ([copy](https://web.archive.org/web/20230131112123/https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/)) tells of a partial outage from 06:29, lasting about 30 minutes. The volume of traffic to Cloudflare dropped by 52% and began to return at 07:01. It quotes a notice from Cloudflare's status page about that incident.

> **Source:** the [report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) is by Tom Strickx and Jeremy Hartman, Cloudflare; the [measurement](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), by Doug Madory, Kentik. Neither has an open license: they're linked, short phrases are quoted and they're told in our own words. The cards, the objections, the bike lane case and the instructions are our own. Neither the company nor Kentik received these objections.
