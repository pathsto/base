---
original: 8aef777ddcfe
---
# Close the dossier and rehearse the oral (130 min)

**Allowed help: none for classifying, deciding and talking.** To understand the English you can use the tables of words, a dictionary or a translator. You don't need another person or an assistant.

**Where to stop:** at the end of part 2. Don't read part 3 until you have the clock ready: it has the new argument.

## 1. Cause and trigger in appendix D (20 min)

Go back to [appendix D of *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/). It's a **fictional** report the book includes as an example. A search engine for words in Shakespeare's works stops working the day an unknown sonnet turns up.

| In the report | What it means |
|---|---|
| *trigger*, *triggered by* | What set something off; set off by. |
| *latent bug* | A defect that was already there and hadn't been noticed. |
| *resource leak*, *file descriptor leak* | The program takes something limited from the machine and doesn't give it back. |
| *corpus* | The texts it searches in. |
| *load shedding* | Rejecting some of the requests when there are too many, to be able to handle the rest. |
| *playbook* | The instructions for responding to a failure. |
| *prevent*, *mitigate* | Keep it from happening; make the damage smaller. |

1. **Before opening it**, put each fact where you expect to find it, in “Root Causes” or in “Trigger”:
   - (a) the program loses a resource when it searches for a word that isn't there;
   - (b) suddenly a huge number of people are searching;
   - (c) the sonnet has a word that wasn't in any of the works.
2. Read “Root Causes,” “Trigger” and the footnote to “Root Causes.” Note on which line each fact really appears. It can appear on both.
3. Does the appendix explain what it means by *trigger*? Look in the notes at the end.
4. Now ask the class's two questions yourself: what set the failure off that day and what made it possible. Does your division match the report's?
5. In “Action Items,” look at “Update playbook,” “Plug file descriptor leak” and “Add load shedding.” Write what each one acts on. Is there any action in the whole list that tries to get people to search less?
6. With the defect fixed, would that increase in searches have taken the service down all the same? Write what “Root Causes” and “Trigger” say about that, and what they don't say.

If the page doesn't open, use the summary at the end and note that you didn't see it.

**To pick up again:** keep what you expected, your division and the three actions.

## 2. Close your dossier (55 min)

### Gather (5 min)

Put together your three cards with their verdict, the strongest objection with your answer, and the finding you chose. If any of those is missing, complete it now with what you have. **If you don't have a dossier**, copy the prepared one, which is further down.

### Review (20 min)

Put these questions to each card. Correct next to it, without erasing what was there:

1. Does the claim say a single thing and can it be checked?
2. Is the passage in the source's words, with the address and the day you read it?
3. Cover the verdict. Do you reach the same one by reading only the claim and the passage?
4. If there are two sources, did each one observe it separately, and are they about the same thing?
5. If it couldn't be decided, does it say why, where you looked and who would have the evidence?
6. Does it say how far it goes?

### Write the verification report (20 min)

The project asks for a report that details the evidence for each result. One page is enough:

> 1. **What was checked:** the incident, its date and where the three claims come from.
> 2. **Each result:** the claim, the verdict, the passage, the address, the day it was read and how you get from the passage to the verdict.
> 3. **How many separate sources there are,** and which texts repeat another one.
> 4. **What turned up against it** and what was looked for without finding it, with the place.
> 5. **The strongest objection,** the answer and what changed.
> 6. **The finding,** who it matters to and its limit.
> 7. **Help received:** what I asked for, what I ruled out and why, and how I checked what I accepted. If there was none, “I received no help.”
> 8. **How you validated it:** what you checked it with and what you couldn't check.

From texts without an open license copy short phrases, with their link. Don't include anyone's personal data.

### Test that it can be repeated (10 min)

Close everything and keep only the report at hand. Following what you wrote, open each address and find each passage. If you don't get there, something is missing: add it. If a page doesn't open, try its copy in the Internet Archive. If that doesn't open either, write “I couldn't check it again” and the day.

### The prepared dossier

It's a draft we made for the class, about the Cloudflare outage of June 21, 2022. **There are things to fix.** It's useful for learning to close one. It doesn't replace yours: the project asks for three claims that you checked yourself.

| Line | Card 1 | Card 2 | Card 3 |
|---|---|---|---|
| Claim | According to the company, the change reached all its data centers at the same time. | According to Kentik's measurement, traffic volume to Cloudflare fell by about half. | An alarm warned about the outage before any person did. |
| Source | [Cloudflare's report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) ([copy](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/)), timeline. | [Kentik's measurement](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/) ([copy](https://web.archive.org/web/20230131112123/https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/)), another company. | Cloudflare's report. |
| Passage | 03:56, “We deploy the change to our first location”; 06:27, “The rollout reached the MCP-enabled locations” | “52% drop in traffic volume to Cloudflare” | |
| Verdict | Ruled out. | Supported. | Couldn't be decided. |
| Why | There are two and a half hours between the first place and those with the new design, which they call *MCP*. | Cloudflare's report says the outage affected 50% of requests. Two sources give almost the same number. | It isn't there. |
| How far it goes | The times are the company's. We didn't see the logs. | | |

For card 3, look for it yourself, ten minutes at most: in the report's timeline and in the [status page notices](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj). Note only the places you looked at. If a page doesn't open, note that.

These two things are missing as well:

- **Objection, unanswered:** “Kentik doesn't see the whole internet. How do you know it fell by half?”
- **Finding:** “The outage could be seen from outside the company.” Who it matters to and its limit are missing.

**To pick up again:** keep the corrected cards and the report. This is the best place to stop.

## 3. Rehearse the oral (35 min)

### Prepare (5 min)

You need a clock, a sheet of paper and a place where you can talk. If you like, record yourself: it's only for you. Copy the table of the 20 minutes from “Saying it out loud.”

- **With another person:** give them this part and the fact at the end of the page. They read the case, watch the clock and ask you two of the follow-up questions. They don't need to know the stage. They don't tell you whether it's right until the end.
- **Without another person:** talk out loud all the same, as if you were explaining it to someone. Don't write it beforehand. When you finish, answer one follow-up question out loud.
- **If you don't speak or can't do it out loud right now:** do it the way you always communicate: in sign language, with a text reader or writing straight through. Use the same 20-minute clock and don't go back to correct. Where it says “out loud,” go on your own way.

### The argument (20 min)

Start the clock and only then read.

**Fictional** case. A museum lends audio guides, devices that tell you about the visit through an earphone. There are two models, the gray one and the blue one. The person in charge of lending writes to the management:

> “In October 20 audio guides came back broken, and 15 were gray. The gray ones are badly made. Let the 40 we're going to buy all be blue.”

A tour guide adds: “I've been saying it since day one. On Saturday another gray one broke; there you go.”

The management asks an AI assistant, which answers: “According to the lending notebook, the gray ones break three times more than the blue ones.”

The notebook records each loan and the state of the device when it comes back. In October:

| Model | Loans | Came back broken |
|---|---|---|
| Gray | 900 | 15 |
| Blue | 300 | 5 |

Out loud, following the division of the minutes:

1. Take apart the argument of the person in charge of lending.
2. Say whether the reasons justify the conclusion and, if they don't, what the flaw is.
3. For “the gray ones break more than the blue ones,” say whether it can be checked or it's an opinion, which source is useful, whether it's primary for that question, what it can and can't say, what would rule it out and how much certainty there is.
4. Say what the tour guide did with Saturday's fact and what you do with the assistant's answer.
5. Decide what you recommend to the management. Then predict: in November the split changes, with **300 loans of gray ones and 900 of blue ones**. How many broken ones of each model do you expect? What would the person in charge expect if they were right?
6. At minute 17, read “November's fact,” at the end of the page. Say whether you got it right and what it doesn't prove.

**Follow-up questions:** “What would the notebook have to show for you to change your mind?” “The gray ones are used more by school groups. Does that change anything?” “Which part of your answer is the weakest?”

If you're stuck for more than a minute, note where and go on to the next thing. If the 20 minutes run out, stop there: what was left out is also a result.

### Take notes right away (10 min)

Without correcting it, write in one line what you said on each point and where you got stuck. Next to it put your confidence, from 1 to 5.

**To pick up again:** keep those lines.

## 4. Compare (20 min)

On the site, paste your division for appendix D, your verification report and the lines from the oral. Before opening the solution, note which of the three parts seems weakest to you. Then compare. If something in the dossier doesn't meet the criteria, correct it today.

## If the appendix doesn't open

A summary in our own words. “Root Causes” says that several parts of the service went down in a chain because of a combination: an exceptional load and a resource that was lost when a search failed because the word wasn't in the works. It adds that the sonnet had a new word, the very one people were searching for, and that on a normal day those losses go unnoticed. Its footnote says that the circumstances in which the incident happened go there. “Trigger” says that a sudden increase in traffic set off a defect that was already there. It has no note. “Action Items” gathers nine actions. Among them: updating the instructions for responding, fixing the loss of the resource, being able to reject requests if there are too many, sharing out the load better, rehearsing a chain failure and adding tests.

## November's fact

Don't read it before saying your prediction. With 300 loans of gray ones, 6 came back broken. With 900 of blue ones, 14 did.

> **Source:** appendix D is from [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), by Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (eds.), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en). The [report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) is by Tom Strickx and Jeremy Hartman, Cloudflare, and the [measurement](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), by Doug Madory, Kentik; neither has an open license. They're linked, short phrases are quoted and they're told in our own words. The prepared dossier, the museum case and the instructions are our own.
