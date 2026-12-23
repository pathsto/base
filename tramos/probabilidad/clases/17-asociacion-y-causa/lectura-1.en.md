---
original: b36e56fc058f
---
# Two answers in the same table (10 min)

In 1986, a comparison of treatments for removing kidney stones was published. Here we look at two of them: **A**, open surgery, and **B**, an operation through a small opening (percutaneous nephrolithotomy). The data are real and old. They're useful for learning to read a table, **not for choosing a treatment**.

| | A | B |
|---|---|---|
| It went well | 273 out of 350: **78%** | 289 out of 350: **83%** |

“It went well” means that three months later there were no stones left.

B looks better. Now the same 700 cases, split by size. “Small” means under 2 cm. Under “large”, the study put together stones of 2 cm or more and cases with several stones.

| | A | B |
|---|---|---|
| Small stones | 81 out of 87: **93%** | 234 out of 270: **87%** |
| Large stones | 192 out of 263: **73%** | 55 out of 80: **69%** |
| All | 273 out of 350: 78% | 289 out of 350: 83% |

With small stones, A does better. With large ones, too. And in the total, B wins. There's no mistake in the sums: 81 + 192 = 273 and 234 + 55 = 289.

## Why it flips

**First, look at the rows.** Both treatments do better with small stones. Size matters for the result.

**Then, look at how many hard cases each one had.** Of A's 350, 263 were large: 75 out of every 100. Of B's 350, 80: 23 out of every 100.

**Last, put the two things together.** A's 78% is made up mostly of large cases. B's 83%, mostly of small ones. When we compare the totals, we compare treatments and difficulty at the same time.

The size was already there before the operation, it matters for the result, and it ended up spread differently across the two treatments. That may have happened because the choice depended on size, or because different cases arrived in each period: the table doesn't say. Something like that, which comes before and is linked to both the treatment and the result, is called a **confounder**. When the order seen within each group reverses once they're put together, people speak of **Simpson's paradox**.

## Comparing with the same mix

To take size out of the way, we give both of them the **same** cases: the 700 in the study, 357 small and 343 large.

- With A: 93.1% of 357 plus 73.0% of 343 comes to about 583 cases. Out of 700, **83%**.
- With B: 86.7% of 357 plus 68.75% of 343 comes to about 545 cases. Out of 700, **78%**.

The calculation assumes that each treatment would keep its percentage for each size. With the same mix, the order in the total matches the order in the rows.

The figures 83 and 78 are almost the same as before, swapped. That's a coincidence of these numbers, not a rule.

## What the table doesn't prove

Splitting by size fixes **one** problem, not all of them.

- **There was no random draw.** The open surgeries were done between 1972 and 1980; the others, between 1980 and 1985. Besides the size, the period changed. Something else that the table doesn't show may have changed.
- **The differences are small.** Suppose that the two treatments came to the same and that the results were dealt between them at random. A difference at least this large would come up about 13 out of every 100 times for the small stones and about 48 out of every 100 for the large ones.

So, what did we learn? That 83 against 78 isn't enough to say that B is better. It hasn't been proven that A is, either.

> **Source:** the table is adapted from [“Simpson's paradox”](https://en.wikipedia.org/w/index.php?title=Simpson%27s_paradox&oldid=1376978176), by Wikipedia contributors, version of September 27, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own explanation and the calculation with the same mix. The years and the lack of a random draw are in [“Confounding and Simpson's paradox”](https://pmc.ncbi.nlm.nih.gov/articles/PMC2541623/), by Steven Julious and Mark Mullee (1994), with no open license: link only. The data, the years and the definition of each group come from the study by [Charig and colleagues (1986)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1339981/), also link only. The random deals were counted by our own program.
