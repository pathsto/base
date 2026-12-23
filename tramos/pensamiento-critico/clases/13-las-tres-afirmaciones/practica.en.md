---
original: 80ed27c4ea7f
---
# Choose the three claims for your dossier (120 min)

**Allowed help: none for choosing and writing the cards.** To understand the English you can use the tables below, a dictionary or a translator. You can take a break between one part and the next.

The project for this stage is a **dossier**: a folder where you review three claims about a public incident. Today you choose them and write what evidence each one would call for. Don't look for evidence yet or decide whether they're true.

The source is the report [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If the page doesn't open, or if it has changed and you can't find something, use the [copy from June 22, 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If that doesn't open either, do part 4, which doesn't need it, and go back to the others when you can.

| In the report | What it means |
|---|---|
| *outage* | A break in the service. |
| *data center*, *location* | A place with computers that handle requests. |
| *requests* | Each time a page or an app asks for something. |
| *change request* | The formal request to make a change. |
| *peer reviewed* | Reviewed by other people in the same line of work. |
| *stagger*, *stepped rollout* | To apply a change in steps. |
| *revert* | To undo a change. |
| *reliability* | How rarely something fails. |
| *would have* | Something that didn't happen and is supposed. |

## 1. Gather six candidates (30 min)

Find six claims, from at least **three different sections**. This table tells you where each kind can be found. To search for a word on the page, use Ctrl+F (Cmd+F on a Mac).

| Section | What you'll find | Words to search for |
|---|---|---|
| “Introduction” | What failed, at what time, whose error it was | `19`, `started`, `error` |
| “Background” | What they say about their new design | `converted`, `improvements` |
| “Incident timeline and impact” | Times and scope | `offline`, `delayed`, `impacted` |
| “Technical description of the error and how it happened” | How the change was prepared and what it did | `dry-run`, `stopped` |
| “Remediation and follow-up steps” | What was missing and what would have helped | `final step`, `would have` |
| “Conclusion” | Judgements and promises | `invested`, `ensure` |

Write them down like this. If a sentence says two things, cut it and keep one.

| No. | What it claims, in your own words | Section | Passage, up to ten words |
|---|---|---|---|

Then write your prediction: **for how many of the six could someone outside Cloudflare have the evidence?**

**To pick up again:** keep the list and the prediction.

## 2. Filter and choose three (20 min)

For each candidate, write in a few words what result would rule it out and who would have it. Then give it a mark: **usable**, **needs rewriting** or **better to change it**.

- Compare with your prediction.
- Choose one that isn't usable as it is. Write a version that is, with “my measure” if you added one, or explain why you'd change it. If all six are usable, look for one in “Background” or “Conclusion.”

Now choose **three** for the dossier:

- Each one has a result that would rule it out.
- They're about different things.
- They're the ones that would most change your idea of the outage if they were false.

Try to have one that can be checked, at least in part, against something public other than this report. Times are often a good choice: in class 7 you saw a news story with user reports. Don't look for it yet.

If all three depend on internal data, that's fine too: note it. The dossier goes on all the same. On those cards you'll write what the company says, what evidence is missing and who has it, without taking the claim as true or as false.

**To pick up again:** keep the marks and your three choices, with a line saying why you chose each one.

## 3. Write the three cards (40 min)

This one is done for you. Don't use it as one of yours.

| Line | Worked card |
|---|---|
| Claim | Before the change was applied, two or more engineers reviewed it. |
| Where it is | “Technical description”: “peer reviewed by multiple engineers.” |
| Would support it | The history of the change request, with reviews by at least two people, earlier than 03:56 UTC on June 21, when the change reached the first location. |
| Would rule it out | That this history, if it saves every review, has only one from before that time. |
| Wouldn't decide it | That the change failed: something that was reviewed can fail too. |
| Who would have the evidence | Cloudflare. It isn't public, as far as I know. |

1. Write a card for each claim, with the same six lines. In the last one, put “it's public,” “it isn't public” or “I don't know yet.”
2. In “Wouldn't decide it,” use something that's **in the report itself** at least once.
3. Test each card. Imagine you found the result that rules it out: can the claim still be true? Imagine the claim is false: would you see the result that supports it just the same? Correct it and keep both versions.
4. Mark the line you think came out weakest.

If you get stuck on “Would rule it out,” suppose the report got that very sentence wrong. What would a record from that moment show, then? If you can't think of anything, go back to part 2 and choose another one.

**To pick up again:** keep the three cards. They're the beginning of the dossier.

## 4. A new case (20 min)

**Fictional** case. You're going to leave your bag for a week at a bus terminal's left-luggage office. The leaflet says:

> (A) “In January no bag was lost.”
>
> (B) “On January 14 we opened to the public at 6:00.”
>
> (C) “We're the safest place in the city. Anyone who complains just doesn't know us.”

There are four things to look at:

1. **The complaints book for January.** They've already shown it to you and it's empty.
2. **The bag sheet for January.** On the morning of the 1st there were no bags in storage. Each bag that comes in gets a number. When it comes in and when it's collected are written down, always. On the night of the 31st they also wrote down the numbers that were still in storage.
3. **The sign on the door.** It says “Open every day from 6:00.”
4. **The lock's record.** It saves the date and time of every opening of the door, which is the only entrance.

You can ask for **two**. Decide which ones and justify the decision with what you expect to find in each. Say too what you do with sentence C.

## 5. Contrast (10 min)

On the site, paste the three cards, the sentence that wasn't usable and the new case. Before opening the solution, note which line you're least sure of and why. Then compare with the criteria.

> **Source:** the [Cloudflare report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) is by Tom Strickx and Jeremy Hartman, with no open license: it's linked, brief phrases are quoted and it's told in our own words. The worked card, the left-luggage case and the instructions are our own.
