---
original: 722578566953
---
# To compare your passages

Your passage may start or end at another word. It has to include what decides.

## 1. The three pending sentences

| Sentence | Passage | Corrected sentence |
|---|---|---|
| 3 | “by 07:42 UTC all data centers were online.” At 06:58, “the first data center” came back. | At 06:58 the first data center came back. By 07:42 at the latest, all of them were working. |
| 5 | “it was also peer reviewed by multiple engineers” | Several engineers reviewed the change before it was applied. |
| 6 | “only 4% of our total network” | Those data centers are 4% of the network, and the outage affected 50% of the requests. |

In 6, the second half stays: “50% of total requests.” The first falls, and so does the “that's why.” The report explains that those data centers carry a large share of the traffic, even though they're few.

## 2. The new answer

Other passages that decide the same thing are also valid. In 2, “you may have been unable to access websites.” In 3, “not include an MCP data center until the final step.” In 7, “what we are working on immediately.”

| Sentence | Mark | Passage, or where to look |
|---|---|---|
| 1. It wasn't an attack | Says it | “not the result of an attack” |
| 2. It kept working all over the world | Contradicts it | “In other locations, Cloudflare continued to operate normally” |
| 3. The 19 data centers first | Contradicts it | 03:56, “our first location,” with the earlier design. 06:27, “reached the MCP-enabled locations” |
| 4. Hard to reach and they used backup procedures | Says it | “added difficulty in reaching the affected locations” and “backup procedures” |
| 5. A customer reported it | Doesn't say it | You have to read the list and the rest of the text |
| 6. There was a trial beforehand | Says it, with another citation | “includes a dry-run of the change,” in “Technical description” |
| 7. They had already finished the improvements | Contradicts it | “We have already started working on the changes,” in “Conclusion” |
| 8. Nobody lost data | Doesn't say it | You have to read the whole text |

**Sentence 2 is a trimmed quote.** The words in quotation marks are in the report. The beginning is missing: *In other locations*. The sentence before says that, depending on where you were, you may have been unable to get into sites that rely on Cloudflare. Corrected: “Depending on the place, some people couldn't get in, and in other places the service carried on as normal.”

**Sentence 3 turns the order around.** At 03:56 the change reached the first place, which had the earlier design. At 06:17 it reached the busiest ones, except the MCP ones. At 06:27 it reached the MCP ones and the outage started.

**Sentences 5 and 8 have no passage.** The report says at what time they declared the incident. It doesn't say who reported it first. It doesn't talk about lost data either. In the text of the report, the word *data* always appears inside *data center*, and that's why counting results isn't enough. Sentence 8 is the most tempting: it's reassuring and sounds likely. It may be true. This report doesn't support it, so it doesn't go in your version with that citation.

If you put “I didn't find it” for either of them because you didn't read everything, that's fine. It's what you knew up to that point.

**Sentence 6 is useful.** “Background” doesn't mention the trial. The fact is in “Technical description,” where they say what the change request included. The reference gets corrected.

**Sentence 7 confuses starting with finishing.** They had *started*. In the section cited, the point “Architecture” also looks ahead: “will be redesigned.” If you chose that passage, it's also valid. The report doesn't say whether they finished them later.

### Sentence 9

It's advice and it rests on sentence 3. It implies that the new ones failed because they went first, and that's why it suggests leaving them for last. The report tells the opposite: the new data centers **were** the last ones. In “Process,” the company says that the staged plan didn't include any MCP data center until the final step, and that it has to add tests specific to them.

The advice is left without support. That doesn't hand you the opposite answer ready-made. The report is about another network, and it doesn't say which order suits your cooperative. It does leave you a useful question for tomorrow: at which step is the change tested, on a small scale, on a new device?

### A possible version

> The outage was the company's own error and not an attack [*Introduction*]. Depending on the place, some people couldn't get into sites that rely on Cloudflare [*Introduction*]. The change request included a trial beforehand [*Technical description*]. The change first reached a place with the earlier design and, last, the 19 new data centers, and that's where the outage started [*Incident timeline and impact*]. The engineers found it hard to reach the data centers and used backup procedures [*Incident timeline and impact*]. When it published the report, the company had started working on the improvements [*Conclusion*].

Sentences 5 and 8 are left out: the report doesn't say who reported it or talk about lost data.

**The prediction.** Compare the column you made earlier with this one. Where they don't match, look at what had made you expect something else. In sentence 2, perhaps the quotation marks.

## 3. The sound system (fictional case)

| Sentence | Mark | Passage |
|---|---|---|
| A. It's enough for you | Contradicts it | “Outdoors, the second speaker has to be added” |
| B. You pay for just one day | Says it | “until 12 noon the next day” |
| C. If you cancel, they return your deposit | Doesn't say it | The condition is missing: “if you cancel more than 48 hours ahead” |
| D. They bring it to you | Contradicts it | “Transport is the renter's responsibility” |
| E. Two microphones | Doesn't say it | I read all four conditions |

**Decision:** I don't pay yet. I ask for the price with the second speaker, ask whether there are microphones and see how I'll transport it. If it works out, I pay the deposit and note until what time I can cancel more than 48 hours ahead.

- **Sentence A** looks settled by a calculation: 60 is less than 100. The calculation is right and applies to halls. What decides is the patio, which is in the next sentence.
- **Sentence C.** If you put “contradicts it” because you read that they always return it, look at what the text says for less than 48 hours: nothing. They probably don't return it. It's worth asking.
- **“You can pay the deposit now”** is advice. It rested, among other things, on A and D.

All five references lead to a condition that exists. In A, C and D, which don't hold up as written, the condition is about the same topic as the sentence. A citation leading to the right topic isn't enough.

> **Source:** the passages are short quotes from [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman, with no open license. The rest is told in our own words. The marks, the corrections and the sound system case belong to this class.
