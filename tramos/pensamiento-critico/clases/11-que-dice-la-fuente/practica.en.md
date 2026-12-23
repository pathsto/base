---
original: f11d26ae8a2f
---
# Check the answer against the report (115 min)

**Allowed help: none for marking and deciding.** To understand the English you can use the tables below, a dictionary or a translator. If you translate, always go back to the sentence in English: the passage is copied from there. You can take a break between one part and the next.

The source is the report [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If the page doesn't open, or if it has changed and you can't find something, use the [copy from June 22, 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If that doesn't open either, do part 3, which comes with its own source, and go back to the others when you can.

| In the report | What it means |
|---|---|
| *outage* | A break in the service. |
| *data center*, *location* | A place with computers that handle requests. |
| *online*, *offline* | Working and connected, or not connected. |
| *deploy*, *rollout* | To put a change into operation, one place at a time. |
| *older architecture* | The earlier design. |
| *busiest locations* | The places with the most activity. |
| MCP | The internal name of the 19 data centers with the new design. |
| *spines* | Devices that connect everything inside those data centers. |
| *revert* | To undo a change. |
| *dry-run* | A trial that shows what a change would do, without applying it. |
| *by 10:00* | At 10:00 or before. |
| *only*, *other*, *not*, *until* | Small words worth a second look. |

To search for a word on the page, use Ctrl+F (Cmd+F on a Mac). On a phone, use the browser's “Find in page” option.

## 1. Three sentences left pending (25 min)

In class 10 you marked a **fictional** answer about this outage. Three of its sentences had a false fact, put there by us. They're these:

- **Sentence 3.** “By 06:58 all the data centers were working again [*Introduction*].”
- **Sentence 5.** “The change was applied without other engineers reviewing it [*Technical description*].”
- **Sentence 6.** “Those 19 data centers are half of the network, and that's why the outage affected half of the requests [*Incident timeline and impact*].”

For each one, find the passage that refutes it.

| Sentence | Where to look | What to look for |
|---|---|---|
| 3 | “Introduction,” first paragraph | The times |
| 5 | “Technical description of the error and how it happened,” second paragraph | `review` |
| 6 | “Incident timeline and impact,” below the first chart | `%` |

On paper, copy **no more than ten words** from each passage, say in your own words what it says and correct the sentence. In 6, separate the two halves: one is in the report.

**To pick up later:** keep the three passages and the three corrected sentences.

## 2. A new answer (60 min)

Your cooperative is going to change the configuration of all its network devices. It has old devices and new devices, and tomorrow you have to propose the order in which the change is applied. You asked an assistant to tell you about the Cloudflare outage, with the section each thing comes from.

The answer is **fictional**. We wrote it for this class and **put mistakes in some of its sentences**. Don't use it as a source about the outage.

> “(1) The outage wasn't an attack [*Introduction*]. (2) The service kept working all over the world: the report says that ‘Cloudflare continued to operate normally’ [*Introduction*]. (3) The change reached the 19 data centers with the new design first and the rest afterwards [*Incident timeline and impact*]. (4) The engineers found it hard to reach the affected data centers, and used backup procedures [*Incident timeline and impact*]. (5) The first to report the problem was a customer [*Incident timeline and impact*]. (6) The change request included a trial beforehand [*Background*]. (7) By the time it published the report, the company had already finished the improvements to keep it from happening again [*Remediation and follow-up steps*]. (8) No customer lost data [*Introduction*]. (9) That's why your cooperative should leave the new devices for last.”

**Before opening the report**, note for each sentence from 1 to 8 which mark you expect: says it, contradicts it or doesn't say it.

Then open it and check. This table tells you where to start. If you don't find something in the section cited, look for it in the rest of the page.

| Sentence | Where to start | Words to search for |
|---|---|---|
| 1 | The third paragraph of “Introduction” | `attack` |
| 2 | The second paragraph of “Introduction” | `normally` |
| 3 | The first three times in the list | `location` |
| 4 | The paragraph before the list of times | `engineers` |
| 5 | The whole list of times | `customer`, `alert`, `detect` |
| 6 | The section cited | `dry-run` |
| 7 | The three points in the section and the “Conclusion” paragraph | `working on`, `will` |
| 8 | The section cited | `data`, `lost`, `loss` |

Complete this table:

| Sentence | Mark | Passage, or where I looked | Corrected sentence |
|---|---|---|---|

- Copy only the words that decide, no more than ten.
- Read the whole sentence before marking.
- If the section cited isn't the right one, note which one is.
- For 5 and 8, read as much as you need to decide between “I didn't find it” and “doesn't say it.” You can skip the blocks of code.

To finish:

1. **Sentence 9.** Which fact does it rest on? What happens to it after checking? Look in “Process,” inside “Remediation and follow-up steps,” for what the report says about the order.
2. **Your version.** Write the corrected answer in five or six lines, only with what the report says, and with the section for each fact.

**To pick up later:** keep the prediction, the table and your version.

## 3. A new case (20 min)

A **fictional** case. You want to rent a sound system for a birthday: 60 people, on a patio, on Saturday night. These are the shop's **complete** conditions:

> 1. Rental is by the day. Each day runs from when the system is picked up until 12 noon the next day.
> 2. The system is enough for halls of up to 100 people. Outdoors, the second speaker has to be added, which is charged separately.
> 3. Bookings are made with a deposit. We return it if you cancel more than 48 hours ahead.
> 4. Transport is the renter's responsibility.

An assistant answers:

> “(A) The system is enough for you, because it's for 100 people and there are 60 of you [condition 2]. (B) If you pick it up on Saturday at 17 and return it on Sunday at 11, you pay for just one day [condition 1]. (C) If you cancel, they return your deposit [condition 3]. (D) They bring it to your home [condition 4]. (E) It includes two microphones [condition 2]. You can pay the deposit now.”

Decide what you do before paying. Hand in your marks with their passages and three or four lines justifying it.

## 4. Compare (10 min)

On the site, paste or summarize your answers to the three parts, with the prediction. Before opening the worked answer, note which mark you're least sure of and why. Then compare. Where they don't match, go back to the report and read the whole sentence.

> **Source:** the [Cloudflare report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) is by Tom Strickx and Jeremy Hartman, with no open license: it's linked, short phrases are quoted and it's told in our own words. The fictional answers, the sound system case and the instructions are our own.
