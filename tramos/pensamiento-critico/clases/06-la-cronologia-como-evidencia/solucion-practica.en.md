---
original: 65603e33d14e
---
# A worked answer to compare with

Your words can be different. The times, where each one is and the reasons have to match.

## The table

| UTC time | What happened | Where it says so | What it doesn't say |
|---|---|---|---|
| 03:56 | They put the change in the first location. It affects none of them, because the older design is used there. | Timeline | How many locations received it afterwards, one by one. |
| 06:17 | The change reaches the busiest locations, except the MCPs. | Timeline | Whether anyone checked anything before going on. |
| 06:27 | The change reaches the MCPs' *spines*. The incident starts and the 19 go offline within a short time. | Timeline. The introduction also puts the start there. | Whether all 19 went down in the same minute. |
| 06:32 | They declare an internal incident. | Timeline | When they noticed it. |
| 06:43 | They publish the first notice. It says the incident was declared at approximately 06:34. | Status page | When the outage started. |
| 06:51 | They make a first change on a *router* to verify the cause. | Timeline | What effect it had. |
| 06:57 | They publish that they've identified the problem and are applying a fix. | Status page | At what time they identified it. |
| 06:58 | They find and understand the cause. They start undoing the change. | Timeline | Whether any data center was already back. |
| 06:58 | The first data center comes back. | Introduction | Which one it was and what brought it back. |
| No time | The problem reappears now and then, because some people undo what others had already fixed. | Timeline, in the 07:42 entry | How many times and where. It falls between 06:58 and 07:42. |
| 07:20 | They publish that they've applied a fix and are watching the results. | Status page | Whether the fix was already in every location. |
| 07:42 | They finish undoing the last change. | Timeline | When each data center came back. |
| 07:42, at the latest | All data centers are working correctly. | Introduction | The exact minute: *by 07:42* means that at that time it was already so. |
| 07:51 | They publish that they're still watching the results. | Status page | Whether they were still seeing failures. |
| 08:00 | They close the incident. | Timeline | Why at that time. |
| 08:06 | They publish that it's resolved. | Status page | When it was resolved. |

Another event without a time you could have chosen: it was harder to reach the affected equipment, and they used backup procedures. It goes after 06:27.

**About all the rows.** The report doesn't say whether each time came from a log or someone noted it. On the status page we know a bit more: it's the time of each post. Both sources are from the same company.

**The prediction.** Of the three times in the introduction, all three are in the list. 06:27 tells the same thing. 07:42 tells different events that fit well: they finish the last fix and, by then, everything is working. 06:58 tells different events, and how they fit isn't explained.

## Two close times

- **06:32 and 06:34.** They're about the same event, declaring the incident. The page says “approximately,” so a two-minute difference isn't enough to say they contradict each other.
- **08:00 and 08:06.** They are two events: closing the incident and publishing it. There's nothing to settle.

You could also have chosen 06:57 and 06:58. One is the time of publishing that they already knew what the problem was. The other is the time they considered the cause understood. The [page's data](https://www.cloudflarestatus.com/api/v2/incidents/xvs51y9qs9dj.json) keeps the seconds: the notice went out at 06:57:57. Seen that way, the difference may be just a few seconds.

## 06:58

**What each one says.** The introduction says the first data center came back. The timeline says they found the cause and started undoing the change. The 06:57 notice is closer to the timeline and doesn't mention any data center.

**How both could be true.**

- They started undoing the change and the first data center came back within that same minute. Without seconds, both things fit in 06:58.
- The 06:51 change, made to verify the cause, helped one data center come back, and only then did they start on the rest. The report doesn't say so.

It may also be that one of the two times is rounded or misplaced. **With what there is, you can't choose**, and it isn't enough to say the report has a mistake.

**What would settle it.** Each data center's traffic, minute by minute, between 06:50 and 07:05, together with the log of what was undone on each device.

**The chart.** Total requests fall shortly after 06:27, stay low and start rising around 07:00. It doesn't contradict either sentence. It doesn't decide either, because it adds up all the data centers: you can't see which one came back or why. Besides, you read the time by eye.

## The six sentences

1. **Contradicts it.** At 03:56 the change affected nobody. The incident started at 06:27.
2. **Supports it.** From 06:27 to 07:42 there are 75 minutes.
3. **Isn't enough.** At 06:32 they declared the incident. They may have noticed earlier and taken a while to declare it. If 06:27 and 06:32 are right, they took about five minutes at most. Without seconds, you can't be more exact.
4. **Contradicts it.** It's the event without a time: the problem reappeared now and then. If you left it out of the table, this sentence will have seemed true or doubtful to you.
5. **Isn't enough.** The 07:20 notice says they applied a fix, without saying in how many locations. At 07:42 they finished undoing the last change, and the introduction says that by then, at the latest, all of them were working. No row says when each one came back, so you can't tell whether any was still down at 07:20. If you wrote “contradicts it” because at 07:20 there was still something left to undo, try this case: all 19 were working at that time, then someone undid a fix, one data center failed again and they solved it at 07:42. No row changes.
6. **Isn't enough.** The order is the one there would have to be if the change was the cause. To support that, the report explains separately how the change cut those locations off. That explanation does the work the time alone can't do.

## The Los Ceibos pool (fictional case)

| Corrected time | Event | Source |
|---|---|---|
| 08:58 | The pump stops. | Panel: 09:10 minus 12 minutes |
| “Around 9” | The water turns cloudy. | Notebook, written at the end of the shift |
| 09:05 | The manager says the pump is stopped. | Message, phone with the right time |

- **“We gave notice before the pump stopped.”** The timeline contradicts it. The notice went out seven minutes later. Without looking at the note stuck to the panel, 09:05 seems earlier than 09:10. The message itself also gives a clue: it says the pump is already stopped.
- **“The cloudy water was the cause.”** Isn't enough. To be the cause it would have had to come first, and we don't know that. The notebook says it came first, but it was written hours later and with an approximate time. “Around 9” can be before or after 08:58. Even if it had been first, how it stopped the pump would still have to be shown.

A photo of the water with its time would help, and so would checking the pump.

> **Source:** the facts about the outage come from [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman, and from the [Cloudflare Status notices](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj). Neither has an open license. They are told in our own words. The ways of making 06:58 fit are this class's, not the report's.
