---
original: fcb2b76f2dcd
---
# Five explanations of a real outage (130 min)

**Help allowed: no help for deciding and writing.** For vocabulary you can use the word tables, a dictionary or a translator. Work on paper. You can take a break between one part and the next. If you do the class in two sessions, stop after part 2.

## 1. Two fallacies in their book (25 min)

You're going to read two short excerpts from *Fundamental Methods of Logic*. You don't need to read the rest: the chapter has many examples from United States politics and one with coarse language.

Before opening it, write down your prediction: **will the author say that order gives no reason to suspect a cause, or that it gives some?**

- In [§2.3](https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Fundamental_Methods_of_Logic_%28Knachel%29/02%3A_Informal_Logical_Fallacies/2.03%3A_Fallacies_of_Weak_Induction), find the subheading “Post hoc ergo propter hoc.” Read from there through the example of the author's birth.
- In [§2.4](https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Fundamental_Methods_of_Logic_%28Knachel%29/02%3A_Informal_Logical_Fallacies/2.04%3A_Fallacies_of_Illicit_Presumption), find the subheading “False Choice.” Read the first two paragraphs, through the vegetable example.

| In the book | What it means |
|---|---|
| *crudely and schematically* | Put bluntly and as an outline. |
| *inductive argument* | It gives reasons that make the conclusion more likely, without guaranteeing it. |
| *not nearly enough* | Not even close to being enough. |
| *resignation* | Giving up a position. |
| *illicit presumption* | Something taken for granted without the right to do so. |
| *additional options* | Other options, besides the ones that are named. |

Answer on paper:

1. What reason does the author give for order being good for something? What does he say it isn't enough for?
2. In the vegetable example, which options were left out of what the daughter is told?
3. Write an argument of your own with each form. The reasons have to be true, or seem to be. Next to it, put the case that breaks it or the option that's missing.

If the page doesn't open, do point 3 using the class readings and carry on. The other parts don't need it.

**To pick up again:** save your prediction and your two arguments.

## 2. Five explanations (45 min)

On June 21, 2022 there was an outage at Cloudflare, the company in the report from class 1. This is what [its report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) says, summarized:

| | What the report says |
|---|---|
| A | At 03:56 UTC, a change to the network's rules reached the first location. It had the older design and no location was affected. |
| B | At 06:17 it reached the busiest locations, except the ones with the new design. |
| C | At 06:27 it reached the 19 data centers with the new design. That's when the outage started. A data center is a place with computers that handle requests. |
| D | In those data centers, the change left the rules that announce certain addresses behind one that rejects everything. The network stopped announcing them, and without that announcement those data centers couldn't be reached. |
| E | It wasn't an attack. |
| F | At 06:58 they started undoing the change. They finished at 07:42. It was delayed because some engineers overwrote other engineers' fixes. |

The five explanations below are **fictional**: we wrote them for this class, and some contain a fallacy. The report doesn't reason this way. Don't use them as a source.

> **1.** “The outage started as soon as the change reached the 19 data centers. Therefore, the change caused the outage.”
>
> **2.** “The outage started at 06:27. The engineers overwrote each other's fixes when they were already undoing the change, from 06:58 on. Therefore, that isn't what started the outage.”
>
> **3.** “Either it was an attack, or it was carelessness by the person who wrote the change. It wasn't an attack. Therefore, it was carelessness by that person.”
>
> **4.** “In the 19 data centers, the change left some rules behind another one that rejects everything. That's why the network stopped announcing those addresses, and without the announcement they couldn't be reached. Where the older design was in place, at 03:56, the same change didn't affect any location. Therefore, the change caused the outage in those data centers.”
>
> **5.** “The change caused the outage. Therefore, the way it was applied, in steps, had no influence on the size of the outage.”

**Before you start**, write down how many of the five you think hold up.

Complete the table. First accept the reasons and see whether the conclusion follows. If a reason says “either this or that,” also check whether the list is complete: with an incomplete list, the conclusion may follow and the argument still doesn't hold up.

Judge each explanation **only by the reasons it gives**, even if you know something more from the table above or from class 1. Don't open the report yet.

| No. | Does it hold up? | If not, what fails: the case that breaks it or the missing option | What evidence is missing |
|---|---|---|---|

At the end, if you like, add the name of the fallacy. If you're torn between two, write both and move on.

**To pick up again:** save your prediction and the table.

## 3. Find what's missing and fix it (25 min)

Now open the [report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If it doesn't open or has changed, use the [copy from June 22, 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). If neither opens, do only point 2 and come back later.

| In the report | What it means |
|---|---|
| *stepped rollout*, *stagger* | Applying a change in steps, a few locations at a time. |
| *peer reviewed* | Checked by colleagues. |
| *procedural gap* | A gap in the procedure. |
| MCP | The internal name of the 19 data centers with the new design. |
| *lessened* | Reduced, made smaller. |

Read only this: the paragraph in “Technical description of the error and how it happened” that mentions the *Change Request ticket*, and the “Process” and “Automation” points in “Remediation and follow-up steps.”

For each explanation you marked “doesn't hold up”:

1. **Look for the evidence that was missing.** It may be in the table above, in what you've just read, or nowhere. Write down where it is and copy ten words or fewer. If it isn't there, write “I didn't find it in these parts.”
2. **Lower the conclusion** to where the reasons still standing reach.
3. **Decide what happens to the original conclusion**: the report supports it, contradicts it, or isn't enough to know.

**To pick up again:** save the corrected conclusions.

## 4. A new case (25 min)

A **fictional** case. The organizer of a milonga, a tango dance night, sends this message to the club's committee:

> “The music cut out in the middle of the milonga the last two Saturdays. On the Thursday before the first cut they had installed the big fan, and before that it had never cut out. Yesterday we ran a test. With the fan off, the music played all afternoon. We turned it on and it cut out within a minute. We did it three times in all, without touching anything else, and the same thing always happened. In other words, the music cuts out because the fan is turned on. The technician checked the sound system and it's fine. Either the sound system was failing, or they installed the fan badly. So they installed it badly. And since the fan is to blame, the hall's electrical wiring has nothing to do with it. Let's not pay the installer.”

There's another milonga on Saturday. Write to the committee, in 120 words at most, saying what to do on Saturday and what to do about the payment. Below it, justify which parts of the message you accepted and which you didn't.

## 5. Compare (10 min)

On the site, paste or summarize your two arguments, the table, the corrected conclusions and the message to the committee. Before opening the solution, mark the answer you're least sure of and write why. Then compare. Where they don't match, check whether your case leaves the reasons alone or shows that an option is missing from the list.

> **Source:** the two excerpts are from [*Fundamental Methods of Logic*](https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Fundamental_Methods_of_Logic_%28Knachel%29), by Matthew Knachel, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) is by Tom Strickx and Jeremy Hartman, Cloudflare, with no open license: it's linked and told in our own words. The five explanations, the milonga case and the instructions are our own.
