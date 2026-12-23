---
original: 94a30ed56a76
---
# Does every case carry the same weight?

Counting cases lets you compute a probability with a division:

$$
P(A) = \frac{\text{cases where } A \text{ happens}}{\text{all the cases}}
$$

P(A) is read “probability of A.” The division is valid **only if all the cases are equally likely**. If they aren't, the calculation gives a number that's tidy and wrong.

## Two dice

You roll a red die and a blue one and add them up. The sums go from 2 to 12: there are 11. Is the probability of getting 7 equal to 1 in 11?

To find out, look at where each sum comes from. Assume each die is fair, meaning its six faces are equally likely, and that one die doesn't influence the other. Then the 36 pairs of faces are equally likely. Each cell is a pair and shows its sum.

| red \ blue | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | 2 | 3 | 4 | 5 | 6 | 7 |
| **2** | 3 | 4 | 5 | 6 | 7 | 8 |
| **3** | 4 | 5 | 6 | 7 | 8 | 9 |
| **4** | 5 | 6 | 7 | 8 | 9 | 10 |
| **5** | 6 | 7 | 8 | 9 | 10 | 11 |
| **6** | 7 | 8 | 9 | 10 | 11 | 12 |

The 7 is in 6 cells and the 2 is in just one. P(sum 7) = 6/36, about 17 out of every 100 rolls. P(sum 2) = 1/36, about 3 out of every 100. The 11 sums are counted correctly. What goes wrong is giving them the same weight.

The colors help you see something else: red 3 and blue 4 isn't the same cell as red 4 and blue 3. Even if both dice were white, both things could happen. “A 3 and a 4” comes from two cells. “Two 3s” comes from one.

## Ordered or unordered?

To compute a probability, choose the list in which every case carries the same weight.

- **Two dice.** If you ignore order there are 21 pairs, but they don't carry the same weight: doubles come from one cell and the rest from two. Use the 36.
- **Two different people drawn from four.** All 6 pairs come from two cells, so they carry the same weight. You can divide by 6 pairs or by 12 ordered pairs and you get the same result.

What you can't do is mix them: if you count the favorable cases without order, count the total without order too.

## And how do I know they carry the same weight?

You need a reason, and it's worth writing it down: the die is fair, the slips of paper are identical and well mixed. Without a reason, counting isn't enough. A train arrives on time or it doesn't arrive on time. That's two cases, and it doesn't tell you that it's on time half the time. To know that, you have to look at a record of trips.

Before the check, go back to the fair's sign in the opening question. Find the winning cells in the table and count them.

## Key points

- A fixed order (list, table or tree) gives each case exactly one place. Multiply only if every branch splits into the same number.
- If you choose more than once from the same group, ask before counting whether there can be repeats and whether order matters.
- If order doesn't matter, look for the case you counted twice.
- Dividing favorable cases by total cases is valid only if they all carry the same weight. Write down why you assume so.

> **Sources:** the sum of two dice with 36 pairs and the condition that outcomes be equally likely are adapted from [Sample space](https://en.wikipedia.org/w/index.php?title=Sample_space&oldid=1361460384), section “Equally likely outcomes,” by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The same condition is in the summary of [Grade 7, unit 8, lesson 9](https://im.kendallhunt.com/MS/students/2/8/9/index.html), by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: the table, the colored dice and the examples are our own.
