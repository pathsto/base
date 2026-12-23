---
original: 7c324d13fd15
---
# To review your verdicts

You chose your claims, so your cards will be different. Review them first with the criteria. Then read the example.

## Criteria for any card

| Line | It's right if… | Correct it if… |
|---|---|---|
| Claim | It's the same one you chose. If you changed it, both versions and the reason are there. | You kept adjusting it to what you found. |
| Source | It says who produced the fact, when, and who it belongs to. | You put the news story that copied it, or “the internet.” |
| Passage | They're words from the source, and someone else can find them. If you describe a chart, you say what can be seen. | Your summary is there instead of the passage. |
| Verdict | It's one of the three, and reading the passage gets you to it. If you added a smaller sentence, it has its own. | You need to add “surely…” |
| Why | It connects the passage with what you'd noted in “Would support it” or “Would rule it out.” | It repeats the verdict in other words. |
| How far it goes | It says which part wasn't shown. If it wasn't decided, it says what's missing, who would have it and where you looked. | It's empty, or you put “it isn't public” without anyone having said so. “I didn't find it” is enough. |

**One more check.** If you put “supported” and your only passages are from the report or the status page, review it. With those passages you know what the company says. That they come from a primary source doesn't change this: “primary” says where the fact comes from, not whether it's true. The verdict is “couldn't be decided; according to the company…,” unless your claim is about something in plain view in the report itself, like the lines of the change that it publishes.

**If all three were left undecided,** that's fine. It often happens with a report about something that took place behind closed doors. Your dossier shows how far it can be checked, and that's a finding.

## The Ohio State reading

1. The article that tells the research, because it's the closest thing to the data that exists for the reader.
2. **It's a primary source for both questions.** For “what did the company say,” because those are its words. For “what did the company do that morning,” because it's told by whoever did it. Note that it's one party telling its own story, and that it was written afterwards. It's also valid if you said it's primary because it's the closest thing that can be read.

   The records from that moment are primary too, and they would be more direct. If you answered that, it's right. If you answered that they're the only primary source, it's valid if you said what you relied on: the page says that some disciplines call only the data primary. With the definition from the class, the report is primary too, because having something more direct doesn't make it secondary. On your cards, use that one.
3. It depends on your card. For “at 06:32 UTC they declared an internal incident,” it would be the incident record: it would let you see the time that was saved when it was declared. If you don't find it, “Source” gets the closest thing you were able to read, and next to it which record you looked for. For now that's the report, which is a primary source. In part 3 another one may turn up, like a notice written at the time. If all you have is the company's word, the verdict carries “according to the company.” If your claim is about something the report shows, or about something that didn't end up happening, it's valid to answer that there's no more direct record and say why.

## Depending on what you chose

- **When it started.** Look at card 1.
- **When it ended or how long it lasted.** Kentik says about 30 minutes and the report goes up to 07:42. Before saying that they contradict each other, look at what each one takes as the end. Kentik takes it as resolved at 07:01, when the traffic **begins to return**. The report tells of fixes until 07:42. The measurement doesn't decide whether all the data centers were working at 07:42, because it adds up the traffic of all of them.
- **The 06:32 declaration.** The status page says “approximately 06:34AM UTC.” It's from the same company and was written a few minutes later. With that “approximately,” two minutes don't rule it out. They don't support it to the minute either. It's left as “according to the company”: the report says 06:32 and the status page, around 06:34.
- **The 03:56 change.** Kentik's chart starts at 06:00. It couldn't be decided with that. According to the company, it didn't affect any.
- **Which data centers went down.** Kentik says that traffic to the ones in Japan appeared to fall almost to zero. It fits with Tokyo and Osaka, which are on the report's list. It says nothing about the other 17.
- **A quantity, like the 19 data centers or the 4% of the network.** The report gives the number and the list of the 19. It doesn't show the record of which ones went down or how it worked out the 4%. If you didn't find another count, it's left as “according to the company.” For the 50% of requests, look at card 2.
- **The cause, or that it wasn't an attack.** The news stories that tell it quote the company. The fall in traffic would look the same with another cause. It couldn't be decided from outside. The report publishes the lines of the change, and that makes it possible to check the explanation. It doesn't show what happened in the equipment.
- **What was done or planned inside.** Most likely it's left as “according to the company.”
- **What would have happened.** There's no record of something that didn't happen. Without a test that repeats the change, it couldn't be decided. Note which trial would be needed and who could run it.

If you found another source and it takes you to another verdict, it's valid by the same criteria.

## A sample dossier

These are the three claims from the example in class 13.

**Card 1**

| Line | What goes in it |
|---|---|
| Claim | The outage started at 06:27 UTC. |
| Source | Kentik's measurement, June 21, 2022. It's another company and it uses data from the networks it observes. |
| Passage | “Beginning at 6:29 UTC.” In the chart, the traffic runs steady and plunges just before 06:30. |
| Verdict | Couldn't be decided to the minute. According to the company, it was at 06:27. A smaller sentence is supported: “The outage started shortly before 06:30 UTC.” |
| Why | I'd noted that a fall at 06:27 or a very few minutes later would support it. When I saw the 6:29, I realized that's enough for “around 06:27,” not for the exact minute. It doesn't rule it out either: it wasn't already down at 06:15 or still normal until 06:40, and the fall may have taken time to show in the total traffic. |
| How far it goes | Only the company gives the exact minute. Kentik adds up all the traffic to Cloudflare, so each data center can't be seen. |

**What I found against it.** *Computer Weekly* says that, according to DownDetector, it began just before 7.15am. It doesn't say the time zone. The same story puts at 8.20am a fix that the status page published at 07:20 UTC. So it seems to use one hour more than UTC, and that would be just before 06:15 UTC. *The Verge* also cites DownDetector and says around 06:30 UTC. I didn't see the original reports and I can't explain the difference. It isn't enough to rule the claim out: they're two different accounts of the same site, and in Kentik's measurement the traffic stays normal after 06:15. It's noted.

If you put “supported, with a two-minute difference,” that's valid if you'd noted that margin before looking and the card says so. Without the margin in view, someone reading the passage doesn't get to that verdict.

**Card 2**

| Line | What goes in it |
|---|---|
| Claim | The outage affected 50% of the requests Cloudflare handles. |
| Source | The company's report, from June 21, 2022. It's a primary source: the company handles those requests and gives its own figure. The count of requests would be more direct. I didn't find it. Separately, the measurement by Kentik, which is another company. |
| Passage | Report: “impacted 50% of total requests.” Kentik: “52% drop in traffic volume.” |
| Verdict | Couldn't be decided. According to the company, it was 50%. |
| Why | Kentik measures traffic volume in the networks it observes. The claim is about requests, across all of Cloudflare. Downloading a huge file can be a single request and an enormous amount of traffic. |
| How far it goes | Kentik shows, on its own, a big fall. It makes the size more believable. It doesn't check the number. Cloudflare would have the count. |

The 50 and the 52 invite you to write “confirmed.” Look at what each one counts. If you want a “supported,” you need another sentence: “According to Kentik's measurement, the volume of traffic to Cloudflare fell by about half.”

**Card 3**

| Line | What goes in it |
|---|---|
| Claim | The stepped plan left the data centers with the new design for the last step. |
| Source | The company's report, from June 21, 2022. It's a primary source: the company tells what it did. The plan for the change would be more direct. I didn't find it. |
| Passage | “not include an MCP data center until the final step” |
| Verdict | Couldn't be decided. According to the company, that's how it was. |
| Why | The report's timeline says that those data centers were the last to receive the change. It's from the same company, and it shows the order that was followed, not the written plan. |
| How far it goes | I looked on the status page, in Kentik and in the three news stories. None of them talks about the plan. Cloudflare would have it. |

**How many sources there are.** The report, the status page and *iTnews* look like three. The status page is the company's. *iTnews* tells the report. For what happened inside, there's a single origin. Kentik's measurement is another. The user reports are another, and we know them through the news stories.

**What I expected.** Compare your verdicts with what you'd noted in part 1. If any changed, there has to be a passage that explains it.

## The train (fictional case)

| Sentence | Source and passage | Verdict | How far it goes |
|---|---|---|---|
| (A) Less than an hour | The locomotive's record: “From 11:04 to 12:19, 0 km/h” | **Ruled out.** That's 76 minutes in a row without moving. | It doesn't say why it took so long. |
| (B) 120 passengers | The conductor's sheet: 98 get on, 25 get on and 3 get off | **Supported.** 98 + 25 − 3 = 120. | They're the ones on board on reaching the tree. It doesn't count the staff. |
| (C) They had gone along the track | Email: “The inspection report is an internal document” | **Couldn't be decided.** According to the company, they inspected it. | The company has the report and doesn't show it. |

- **A** has three texts in favor and one record against. The newspaper says “the company reported.” The tourism page doesn't make clear where it comes from, and it has the three facts in the statement: most likely it copied them. The three texts lead to a single origin. **There are two different sources:** the company, with its statement, and the device. The record belongs to the company too. A machine saved it at the time, and that's why it's closer to the event. If you answered “one,” because both belong to the company, that's valid if you noted that the record doesn't come from the statement.
- **If you put 75 minutes** in A, that's fine. It depends on whether you count the first minute. Either way it's more than an hour.
- **B** isn't supported by the newspaper or by the page. It's supported by the sheet. If you counted only 98, you missed the second stop. If you got 123, you didn't subtract those who got off.
- **In C**, the photo is tempting. A dry tree makes you think that nobody inspected. They may have inspected and not seen it, or seen it and left it for later. The photo says nothing about the week before. Their not showing the report doesn't decide it either.

> **Source:** the passages are brief quotes from the [Cloudflare report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman; from the [Cloudflare Status notices](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj), and from [Kentik's measurement](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), by Doug Madory. The rest comes from [*Computer Weekly*](https://www.computerweekly.com/news/252521789/Cloudflare-outage-temporarily-takes-down-hundreds-of-websites), [*The Verge*](https://www.theverge.com/2022/6/21/23176519/cloudflare-outage-june-2022-discord-shopify-fitbit-peleton) and [*iTnews*](https://www.itnews.com.au/news/cloudflare-black-holed-its-own-traffic-for-an-hour-581660), and it's told in our own words. None has an open license. The verdicts and the train case are from this class, not from the sources.
