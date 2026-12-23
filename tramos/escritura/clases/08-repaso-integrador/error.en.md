---
original: b1b829ccaf8a
---
# The notes before publishing (20 min)

**No help.** The whole case is **fictional**. A community garden waters with an automatic timer. It has two sections, North and South. Ramiro wrote this report:

> **What is being verified.** In how many waterings in September 2026 did a section get no water?
>
> **Material.** `riego.log`, the file where the timer writes down the date and time of each watering and the liters that went through each section. There are 40 waterings.
>
> **Result** (on a separate sheet)**.** South: 6 of 40 with 0 liters. North: 0 of 40.
>
> **What it doesn’t show.** Why it happened. Nor what happened before September.

Facts about the place:

- When South gets no water, its plants wait until the next day.
- Before counting, Ramiro had written down that they expected 3 waterings without water.
- On 2 of those 6 occasions it was very hot and 18 of South’s 300 plants dried up.
- Elena followed Ramiro’s steps with the same `riego.log` and also counted 6.
- The folder has `informe.md`, `resumen.md` and `riego.log`. In the first commit there was also a `contactos.csv` with the phone numbers of the people who look after the garden. In the second, Ramiro deleted it. Nothing has been published yet.
- `resumen.md` doesn’t have the steps and says that the cause isn’t known. It’s for whoever decides whether to buy another timer.
- The garden gave permission to publish the report and the log.

Before publishing, Ramiro left these notes. **Three have an error.** A note has an error if the report or the facts contradict it, or if it claims something that doesn’t come from them.

1. The scope is the South section: 6 of 40 waterings without water. In North it didn’t happen at all in September.
2. The timer leaves South without water 6% of the time: 18 of its 300 plants dried up.
3. The impact is that South goes a day without water, and on two of those six occasions there were plants that dried up.
4. Elena also counting 6 supports the count. It doesn’t explain why the water didn’t get to South on those days.
5. Before counting I wrote down that I expected 3, and I got 6: in September, South went without water twice as often as in an ordinary month.
6. Elena and I counted with the same log. If the timer wrote down the liters wrong, both counts would still give 6.
7. I’ve already deleted `contactos.csv` with a new commit, so I can publish this repository.
8. `riego.log` has only dates, times and liters per section. With the garden’s permission, it can be published as it is.
9. I left the steps out of the summary. I did put in that we don’t know the cause, because it can change whether it’s worth buying another timer.

First mark the three you’d check first and why. Then, for each error, copy **the fact that contradicts it or the one that’s missing** and write the correction. For the others, write down what supports them.
