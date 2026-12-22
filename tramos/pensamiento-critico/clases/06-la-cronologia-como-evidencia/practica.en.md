---
original: 93398064ae64
---
# The timeline of a real outage (155 min)

**Allowed help: none for ordering and deciding.** To understand the English you can use the table below, a dictionary or a translator. Pencil and paper are enough. You can take a break between one part and the next.

| In the texts | What it means |
|---|---|
| *deploy*, *rollout* | Putting a change into operation, one place at a time. |
| *spines* | Network equipment that joins the parts of a data center. |
| *router* | A device that decides which way traffic goes. |
| *root cause* | The underlying cause. |
| *revert*, *rollback* | Undoing a change and going back to what was there before. |
| MCP | The internal name of the 19 data centers with the new design. |

## Read and collect the times (35 min)

Open the report [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Read the introduction and the list of times in “Incident timeline and impact.” What comes before the list is technical: skim it.

Before building anything, write down your prediction: **how many of the times in the introduction are also in the list, and telling the same thing?**

Then copy onto a sheet each time you find and where it is. Use UTC, like the report.

**To pick up later:** keep the list of times and the prediction.

## Build the table (35 min)

One row for each event. If two parts of the report give the same time, make one row for each.

| UTC time | What happened, in your own words | Where it says so | What it doesn't say |
|---|---|---|---|

- Under **Where it says so**, write “introduction” or “timeline.”
- Under **What it doesn't say**, write a fact someone might assume from that row and that isn't there.
- Add at least one event **without a time** and note which rows it falls between.

At the end, write one line about all the rows: does the report say who or what stored each time?

**To pick up later:** keep the table uncorrected. If you change something afterwards, cross it out and leave both versions.

## Add another source (20 min)

During the outage, the company published notices on its [status page](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj). The page may show the times in your zone. Check which one it uses and convert them to UTC.

Add to your table the notices from *Investigating* to *Resolved*. In each one, separate the time it was published from the time of the event it tells about, if it gives one.

Mark two places where the page and the report give times that are close but different. For each, write whether they're about the same event.

**To pick up later:** keep the table with both sources.

## 06:58 (15 min)

Put the 06:58 rows and the 06:57 row together. Write:

1. What each one says, without deciding which is right.
2. Two ways in which both of the report's sentences could be true.
3. Which record would settle it.

Then look at the *HTTP requests globally* chart, which is below the list. Before opening it, note what you expect to see around 07:00. Write **what it shows and why it is or isn't enough** to decide.

**To pick up later:** keep the three answers and what you saw in the chart.

## Test six sentences (20 min)

For each sentence, write whether your table **supports it**, **contradicts it** or **isn't enough**, and with which row.

1. “The outage started as soon as they put the change in the first location.”
2. “75 minutes passed between the start of the outage and the end of the reverts.”
3. “The company took five minutes to notice.”
4. “Once they started undoing the change, the problem didn't come back.”
5. “The 07:20 notice shows that by then all 19 centers were already fixed.”
6. “The change arriving at 06:27 is enough to demonstrate that it caused the outage.”

## A new case (20 min)

A **fictional** case. At the Los Ceibos club, the swimming pool pump stopped. There are three papers:

- **The pump's panel** stored: “09:10, pump stopped.” Stuck next to it is a note from that same day: “Careful, this clock is 12 minutes fast.”
- **A message from the manager**, sent at 09:05 from a phone with the right time: “The pump is stopped, I'm on my way.”
- **The lifeguard's notebook**, written at the end of the shift: “Around 9 the water turned cloudy. Then the pump stopped.”

The club posted: “We gave notice before the pump stopped. The cloudy water was the cause.” Build the timeline and decide what can be said about each of those two sentences.

## Compare (10 min)

On the site, paste or summarize your table, what you wrote about 06:58, the six sentences and the new case. Before opening the worked answer, choose the row you have most doubts about and write why. Then compare.

> **Source:** the report is by Tom Strickx and Jeremy Hartman, Cloudflare, and the notices are from Cloudflare Status. Neither has an open license. They are linked; the instructions are our own.
