---
original: e02e142f30ed
---
# A worked answer to compare with

Your words may be different. The times, the version each one comes from and the reasons must match.

## 1. The times in the news story

In June, the eastern United States uses daylight saving time: four hours less than UTC. To go from ET to UTC, add four.

| In the news story | In UTC |
|---|---|
| Reports of problems started around 2:30AM ET | Around 06:30 |
| The company reported that it resolved it at 4:06AM ET | 08:06 |
| 4:36AM ET update | 08:36 |

If you added five, your start came out at 07:30. By then, according to the status page, a repair had already been applied. A difference like that, exactly one hour in every row, is a sign to check the conversion.

## 2. The comparison

| News story, in UTC | My table | Same event? | Result |
|---|---|---|---|
| Around 06:30, reports of problems start | 06:27, the incident starts (report) | Not exactly. One tells of users' reports and the other, of the failure. | They're different events, and they fit: reports would be expected to come after the failure. “Around” isn't enough to show the order. |
| 08:06, resolved | 07:42, the last change is undone (report) | No, if “resolved” is telling about the notice. | They're different events. |
| 08:06, resolved | 08:00, the incident is closed (today's report) | Not known. “Resolved” may mean “closed” or “we're announcing that it's resolved.” | Not enough to compare. |
| 08:06, resolved | 08:06, “resolved” is published (status page) | Yes, if the sentence is telling about that notice, which is the one it links to. | They match. |

All four rows allow another result, if you gave the reason:

- **The first.** “They match” is also valid if you take the reports as a sign of the start: “around” leaves room for three minutes.
- **The second.** “They differ” or “not enough to compare” is also valid if you read “resolved” as the moment everything was working again. The news story doesn't say what it means by it.
- **The third.** “They're different events” is also valid if you read the sentence as the time of the notice. In class 6 you compared the closing with the notice, and they were two events. Here you're comparing the closing with a sentence that can be read in two ways.
- **The fourth.** “Not enough to compare” or “they're different events” is also valid if you read that the problem was resolved at 4:06. The notice says when it was published, not when the problem was resolved.

In no row is a result valid without its reason, nor is “the news story was wrong” by three, six or twenty-four minutes. “The problem was resolved at 08:06, because the times match” isn't valid either.

1. **Where it comes from.** The news story links to the status page. The times being equal fits with it having taken the time from there. It isn't a second measurement of the end. Besides, the sentence can be read as the time the problem was resolved, and the notice doesn't give that time.
2. **The durations.** From 2:30 to 4:06 there are about 96 minutes. From 06:27 to 07:42 there are 75. The first count runs up to a notice; the second, up to the undoing of the last change. Neither is “the” duration of the outage for each person.
3. **It couldn't have been used for this sentence**, if those data are right. The report came out at 12:38 UTC. The update says 08:36, and a copy from 09:07 already has 4:06AM.

## 3. The news story, before and after

| Copy from 07:50 UTC | Today's version |
|---|---|
| The problems appear to have started around 2:30AM ET. | Reports of problems started around 2:30AM ET. |
| As of 3:20AM ET, the company reports that they are applying a repair. | The company reported that it resolved it at 4:06AM ET. |

The time of the start is the same and the event changed: before, it was the problems; now, it's the reports. The new sentence claims less. We don't know why it was changed.

**3:20AM ET** is 07:20 UTC. At 07:20 the status page published that the repair **had already been applied**. For that time, the news story quotes that they **were applying it**. Those are the words of the previous notice, the 06:57 one. It looks like a contradiction. Some possible explanations:

- The writer looked at the page a moment before the new notice. The [page's data](https://www.cloudflarestatus.com/api/v2/incidents/xvs51y9qs9dj.json) store the seconds: it went out at 07:20:37. At 07:20:10, for example, the latest notice was still the 06:57 one, and both things would be true.
- The writer copied the sentence earlier and noted the time of writing.
- The writer mixed the time of the new notice with the text of the previous one.

There's no way to choose with this. A copy of the status page from that minute, or the writer's notes, would help.

**The update notice** is about the confirmation that it was resolved. It doesn't mention the change in the sentence about the start. You may also have noticed other changes, such as the move from present to past tense or the name Peloton, which had been misspelled.

## 4. The report, before and after

| Version | Last line |
|---|---|
| Copy from June 21, 2022, 12:40 UTC | 09:00, incident closed |
| Copy from June 21, 2022, 17:31 UTC, and today's page | 08:00, incident closed |

It changed **between 12:40 and 17:31 UTC**.

If you opened other copies, you can give a narrower range: the [16:06 one](https://web.archive.org/web/20220621160621/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) still says 09:00 and the [16:43 one](https://web.archive.org/web/20220621164322/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) already says 08:00. The page's data in that last copy record a modification at 16:23. It's a clue: they don't say what was modified.

Two possible explanations. Both are this class's own: in the copies and on today's page we didn't see the change explained.

- **A time zone.** Someone may have noted the closing in the time of a place at UTC+1, where 08:00 UTC is 09:00. In favor: the difference is exactly one hour. Against: the other seven lines didn't move, so it would have had to happen only in that one.
- **A mistyped number**, at first or when it was changed. A draft or note from the authors with a different time from the published one, both in UTC, would support it. A note saying “09:00, local time” in a place at UTC+1 would weaken it: that would support the time zone.

The record of the closing would say which time is correct, but on its own it doesn't separate these two explanations.

They may also have changed what they meant by “closing.”

**08:06 doesn't decide.** At that time the company published that it was resolved. It may have closed the incident earlier, at 08:00, or gone on with internal tasks until 09:00. The internal record of the closing would settle it.

If you wrote “today's version is the correct one because they corrected it,” check which fact shows that. It's reasonable to think so, because authors usually change a text to improve it. It's still an assumption: neither version shows the record.

## 5. Two sample cards

**A match**

1. *The Verge*, version updated at 08:36 UTC on June 21, 2022: the company reported that it resolved the problem at 4:06AM ET. Cloudflare's status page: *Resolved* notice published at 08:06 UTC.
2. The time in the news story and the time of the notice match: 4:06AM ET in June is 08:06 UTC. The notice doesn't say at what time the problem was resolved.
3. Explanations: the news story took the time from the status page, or from the company's tweet shown in the June 22 copy.
4. The first is supported by that sentence linking to the page. The second would be weakened if the tweet had another time. If it had the same one, it would still be possible, but that doesn't separate it from the first.
5. This doesn't tell us when service came back for each person. A traffic measurement made by others would.

**A difference**

1. Cloudflare's report, copy from 12:40 UTC on June 21, 2022: incident closed at 09:00. The same report, copy from 17:31 UTC and today's page: closed at 08:00.
2. They differ by one hour in the same line, “incident closed.” I'm assuming both versions mean the same thing by “closed.”
3. Explanations: a time noted in another time zone, or a mistyped number.
4. The first is weakened by no other time having moved; a note with “09:00, local time” at UTC+1 would support it. The second would be supported by a draft in UTC with a different time from the published one.
5. Which time is correct isn't known, nor why it changed. The record of the closing would give the time. The authors would give the reason.

## 6. Villa Quebracho (fictional case)

**The radio station.** There's no evidence that it made anything up. Twenty minutes earlier, the page said the water had come back **to the Norte neighborhood**. The story says “the water is back” and doesn't say where. With what we have, the difference may be in the scope: the words “to the Norte neighborhood” are missing. Maybe the station read that version and shortened it. Maybe someone at the town hall told it something else by phone. For a neighbor in Sur, the sentence may have been false at that time. That doesn't tell us where it came from.

**The news site.** It matches today's page and cites the town hall. It copied correctly. It isn't a second source about when the water came back.

**A possible reply:** “At 16:10 the town hall was saying that the water had come back to Norte. The radio station didn't name the neighborhood, so its sentence says more than that version. Only the town hall gave 17:40; the news site repeats it. To confirm it I'd look at a pressure gauge or ask at several homes what time it came back.”

If you only compared the times, 15:50, 16:30 and 17:40, you may have missed it: the difference that matters is in **where**, not in **when**.

> **Source:** the facts come from [the news story in *The Verge*](https://www.theverge.com/2022/6/21/23176519/cloudflare-outage-june-2022-discord-shopify-fitbit-peleton), by Jon Porter; from [Cloudflare's report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman; from the [Cloudflare Status notices](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj); and from Internet Archive copies. None has an open license. They are told in our own words. The explanations of the differences are this class's own.
