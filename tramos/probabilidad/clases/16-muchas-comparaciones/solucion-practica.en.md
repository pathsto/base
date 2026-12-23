---
original: 1e458bb42dad
---
# To compare your calculations

## 1. Your prediction

Any number is useful for comparing. 1 finding is expected on average and about 36 out of every 100 batches end up at zero. In a single batch, 4 or more come up in fewer than 2 out of every 100. In 1,000 batches, the count at zero falls between 329 and 388 in at least 95 out of every 100 attempts.

## 2. The two batches

In the program's batches, batch 1 has **0 findings** and batch 2 has **1**: the last book, 456. Trio 123 appears once in each batch. With the second rule, that's 1 and 2 findings.

Your numbers may be different. This is what to expect from one batch, if the slips are well mixed:

| Findings | Out of every 100 batches |
|---|---|
| 0 | 36 |
| 1 | 38 |
| 2 | 19 |
| 3 | 6 |
| 4 or more | 2 |

They add up to 101 because of rounding. With 0 to 3 you're within what's common. 4 or 5 is rare and can happen. With 6 or more, check whether you marked only 456 and whether you mixed well; if everything is in order, your batch is valid.

## 3. The exact calculation

| | One trio counts | Two trios count |
|---|---|---|
| A book gives a finding | 1/20 = 0.05 | 2/20 = 0.10 |
| It doesn't | 0.95 | 0.90 |
| Expected in 20 | **1** | **2** |
| None | **0.358** | **0.122** |
| At least one | 0.642 | 0.878 |

The steps for 0.95: 0.9025 (2 times), 0.81451 (4), 0.66342 (8), 0.44013 (16) and 0.44013 × 0.81451 = 0.35849 (20). A difference in the last decimal place is due to rounding.

**Exactly one:** 0.35849 ÷ 0.95 = 0.37736, and 20 × 0.05 × 0.37736 = **0.377**. You multiply by 20 because the finding can be in any of the 20 books.

**What each one assumes.** All of them assume that the card changes nothing and that the draw is fair. The expected 1 and 2 ask for nothing else, so they hold even if the same 6 people see all the books. The rest come from multiplying and need the comparisons to be independent: with the same people you can no longer be sure of them.

Nobody changed the people or the books between one column and the other. The rule changed.

## 4. The thousand batches

| Findings | Exact calculation, out of 1,000 | The program's batch | Where it falls in at least 95 out of every 100 attempts |
|---|---|---|---|
| 0 | 358 | 359 | 329 to 388 |
| 1 | 377 | 361 | 347 to 408 |
| 2 | 189 | 193 | 165 to 213 |
| 3 | 60 | 60 | 45 to 75 |
| 4 or more | 16 | 27 | 9 to 24 |

The average of the batch was 1.043, and it's common for it to be between 0.94 and 1.06.

Look at the last row: 27 falls outside its range. It wasn't swapped for another. It's the first one that came up. Looking only at that row, 27 or more comes up in fewer than 1 out of every 100 attempts. But we looked at five rows, and at least one falls outside its range in about 18 out of every 100. That's what this class is about.

The five repetitions, from 344 to 386, are within the range of the first row. With the second rule, 122 batches at zero are expected. The program's batch had 116, and it's common to get between 102 and 142.

**If something doesn't come out right:**

- Fewer than 300 or more than 420 batches at zero with the first rule: count the columns. There have to be 20, from A to T.
- Column U gives only 0 or 20: the 20 columns are using the same draw. Paste A4 again over the whole block.
- Z10 is 20 or 0: you fixed the column without putting 1 back in B1. Put 1 and copy to W4 again. Z9 doesn't catch it, because it's still 1000.
- Z9 isn't 1000: check that Z4 to Z8 look at the whole of column W.

## 5. The book

- **Poldrack.** The figure is for **a million** tests per batch: the graph on the left is centered around 50,000, which is 5% of a million. The text talks about roughly 500 false findings and a cutoff of 0.000005. Those two numbers correspond to **10,000** tests: 10,000 × 0.05 = 500 and 0.05 ÷ 10,000 = 0.000005. With a million they'd be 50,000 and 0.00000005. The figure and the text don't match, but the idea doesn't change.
- **Statistics Done Wrong** gives 64% with 20 comparisons and 90% with 45. They're right: 1 − 0.358 = 0.642, and 0.95 multiplied 45 times is 0.099. It assumes that the comparisons are independent and doesn't say so there. It also assumes that none has an effect, and that it does say for the 20.

## 6. The bike report

1. 16 × 0.05 = **0.8** false findings are expected. None appears in 0.95 multiplied 16 times, 0.440: at least one appears in **56 out of every 100** batches. Both figures are a ceiling, because the 5 is slightly higher than the real chance.
2. 5 ÷ 16 = **0.31 out of every 100**. Puerto gave 3 and doesn't pass. The other way around, 3 × 16 = 48.
3. One possible version:

> We tested an arrow projected onto the ground at 16 stations, with a separate draw at each one. Before measuring we decided to look at those with a p-value of 5 out of every 100 or less. One met the rule: Puerto, with 3. There, 61 out of 100 people returned the bike correctly with the arrow and 45 out of 100 without it. The other 15 gave between 9 and 95. Even if the arrow changed nothing, we could see up to 0.8 stations like this on average. Puerto is a lead, not proof. We propose repeating the draw there with other people, and not installing it at all 16 yet.

4. A real improvement might be lost. With the lower cutoff it's easier for an arrow that helps to slip through, and 100 people per group may not be enough to notice a small improvement.

It's also valid to propose installing it only at Puerto if it's cheap, or putting the 16 stations together in a new comparison, set before measuring with other people. **What can't be missing** is that there were 16 and that the other 15 didn't meet the rule. There's no need to say that someone wanted to deceive: the report doesn't show that.

## 7. The two cases

**The supermarket.** The conclusion doesn't hold up. With 25 comparisons, the corrected cutoff is 5 ÷ 25 = 0.2 out of every 100, and 0.1 passes it. The other way around, 0.1 × 25 = 2.5. Even counting all 25, chance only rarely gives something like this. Having run many tests asks for more; it doesn't erase everything. It isn't proven either that the change is worth it: you still have to see how much sales change and what it costs. I'd go on with that one.

**The radio show.** It doesn't hold up either. It did one calculation, but it chose among **15** after looking at the table. The corrected cutoff is 5 ÷ 15 = 0.33, and 4 doesn't reach it. You can't be sure that a false finding would come up in 54 out of every 100 batches, because the 15 things come from the same listeners. The correction works all the same. I'd run another draw, with new listeners, and look only at the evening messages.

The report with more comparisons is the one with the firmer result. If you believed the radio show more because it says “only one”, that's the mistake this part was looking for.

> **Source:** the data in part 5 come from [Statistical Thinking for the 21st Century, §9.4](https://statsthinking21.github.io/statsthinking21-core-site/hypothesis-testing.html), by Russell A. Poldrack, CC BY-NC 4.0, link only, and from [Statistics Done Wrong](https://www.statisticsdonewrong.com/p-value.html), by Alex Reinhart, in English, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The other calculations and batches come from our own programs.
