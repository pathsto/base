---
original: 5cdd658a3020
---
# A sample report and a real one (155 min)

**Allowed help: none for placing the facts.** To understand the English you can use the word tables, a dictionary or a translator. Work on paper. You can take a break between one part and the next.

Use this card for every case:

| Question | What it says, in your own words | Which part it's in | How it knows |
|---|---|---|---|
| Impact | | | |
| Cause | | | |
| Detection | | | |

Under **How it knows**, write “it shows where it comes from,” “it estimates it,” “it states it” or “it doesn't say.” If a row has two facts, split it.

## 1. The sample report (45 min)

[Appendix D of *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/) is in English and is **fictional**: the book includes it to show how a *postmortem* is written. A search engine for words in Shakespeare's works stops working on the day an unknown sonnet appears.

| In the report | What it means |
|---|---|
| *outage* | The service stops working. |
| *queries* | Searches people make. |
| 1.21B | A *billion* is a thousand million: 1,210 million. |
| *revenue* | The money coming in. |
| *trigger* | What set off the failure that day. |
| *HTTP 500s* | Error responses sent by the service. |
| *on-call* | The person on duty. |
| *pager*, *paged* | The device or app that alerts that person, and the alert. |
| *cascading failure* | One part goes down, the others get its work and go down too. |
| *resource leak* | The program takes something limited from the machine and doesn't give it back. |

Read from “Date” to “Detection.” Skip “Action Items” and “Lessons Learned.” Then read “Timeline” from 14:51 to 15:18 and look further down for the lines in capitals. You don't need to understand every step.

1. Complete the card. The report puts “Trigger” separately: note it below the cause, without mixing them.
2. “Timeline” includes 14:54, 14:55, 15:01 and 15:18. Write what happens at each one and which of the three questions it helps answer. There may be one that doesn't answer any.
3. The summary says how long the service was down. Note which two lines of “Timeline” you'd use to check it and what result you expect. Then do the sum.

**To pick up later:** keep the card, the four times and the sum.

## 2. A real report (60 min)

Go back to the report from class 1: [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Cloudflare is a company that requests for many websites pass through. This time you'll read more than the introduction.

Before opening it, write your prediction: **which of the three facts will be best supported and which worst? Why?**

| In the report | What it means |
|---|---|
| *data center*, *location* | A place with computers that answer requests. |
| *prefix* | A group of neighboring internet addresses. |
| *advertise*, *withdraw* | To tell other networks that those addresses can be reached this way, and to stop telling them. Without that notice, nobody finds the way. |
| BGP | The system networks use to pass those notices to each other. |
| *policy*, *term* | The rules that decide what gets advertised, and each line of those rules. They're read in order. |
| *deploy*, *rollout* | Putting a change into effect, often one place at a time. |
| MCP, *spines* | MCP is the name they give their new data center design. *Spines* are the equipment that connects everything inside. |
| *revert* | To undo a change. |

Read, in this order:

- “Introduction.”
- “Incident timeline and impact,” all of it, with its charts.
- “Technical description of the error and how it happened”: the first two paragraphs. Skip the code and read from “As this term is now before” to the end of the section. You don't need to understand every term.
- “Remediation and follow-up steps”: only “Process.”

While you read:

1. Complete the card.
2. Choose three times from the timeline. For each one, write which question it helps answer and what it does **not** show.
3. If you can't find a fact, note which parts you looked in, how far you can get with what is there and what you'd ask.
4. Look at the two charts. Write which part of the card they support and what they lack for checking the figures in the text.

Compare the result with your prediction and note what surprised you.

**To pick up later:** keep the prediction, the card and the three times.

## 3. The two side by side (15 min)

Answer in a few lines:

- Which fact is easier to find in one than in the other? Why is that?
- Someone wants to show that “automatic systems detect outages within a minute” and cites appendix D. What would you tell them?

## 4. A new case (25 min)

A **fictional** report from a senior center:

> **What happened.** The answering machine where people leave their appointment requests stopped recording.
>
> **Cause.** Because of this failure, about 30 people couldn't request an appointment.
>
> **Detection.** On Thursday at 16:00, the technician detected that the memory was full. The machine doesn't delete old messages by itself and nobody at the center knew that.
>
> **Solution.** The technician deleted the messages. At 16:20 the answering machine was recording again.
>
> **Acknowledgements.** To Norma, who came in on Tuesday at midday to tell us she was calling and couldn't leave a message.

Make the card and add the two questions you'd ask the center.

## 5. Compare (10 min)

On the site, paste or summarize the three cards and your answers. Before opening the worked answer, mark the row you're least sure of and write why. Then compare. Where they differ, go back to the report and find the sentence.

> **Source:** appendix D is from [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), edited by Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy, © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). The Cloudflare report is by Tom Strickx and Jeremy Hartman, with no open license. Both are linked and told in our own words. The instructions and the senior center case are our own.
