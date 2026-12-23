---
original: 0770dfd07210
---
# What's the total? (160 min)

**Help allowed: documentation.** You can use a basic calculator and the chapter indicated in part 1. The calculations and decisions are without help, and parts 2, 3 and 4 are done without going back to the readings on the first attempt.

You need paper and ten identical slips of paper. In each calculation write the fraction first, then the percentage with one decimal. If you're off by one unit in that last decimal, that's fine: it's the rounding.

It's 160 minutes in four parts. You can stop at the end of any of them and pick up another day with your notes.

## 1. The book's trial (35 min)

Open chapter 13 of *Introduction to Data Science*, by Rafael Irizarry, and read from §13.3 to §13.5.2: [in English](https://rafalab.dfci.harvard.edu/dsbook/probability.html) or [in Spanish](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html). You can skip the R code. The book writes Pr where we write P.

Its courtroom example is imagined, and it resembles the real case in the reading.

1. In §13.3, the book computes the probability that the second card is a King when the first was already a King. What changed in the total and what changed in the part?
2. In the courtroom example (§13.5.2), copy the exact calculation where independence is assumed. Write in your own words what you'd need to know about men with beards to be able to do it.
3. Think of 1,000 men with the book's numbers. Before calculating, write down how many you expect to have a beard and a mustache. Then build the two-way table, with the four cells and the totals, using the conditional the book gives.
4. With your table, compute P(beard | mustache). The book gives the other conditional; it doesn't give this one.
5. The book calls its second result "correct." Which number does it depend on, and where does that number come from?

**If the page doesn't open,** work with this summary. *Cards:* a deck of 52 has 4 Kings; one King is dealt and not put back. *Trial:* an expert says that 1 in 10 men has a beard and 1 in 5 has a mustache, multiplies and gets 0.02. The book suggests imagining that, of the men with a beard, 95% also have a mustache, and redoes the calculation. Note that you used the summary.

**To pick up later:** keep the table of the 1,000 men.

## 2. Rain and absences (50 min)

**Fictional** data. For eight weeks, Monday to Friday, a workshop recorded whether the day was wet, with rain (W), or dry (D), and how many people were absent. "W 4" means: it rained and 4 were absent.

| Week | Monday | Tuesday | Wednesday | Thursday | Friday |
|---|---|---|---|---|---|
| 1 | D 2 | W 4 | W 2 | D 1 | D 4 |
| 2 | D 4 | D 2 | D 3 | D 1 | W 5 |
| 3 | D 5 | D 2 | D 1 | W 3 | D 3 |
| 4 | D 3 | W 4 | D 3 | D 1 | W 6 |
| 5 | D 1 | D 0 | D 2 | D 0 | W 1 |
| 6 | D 0 | D 2 | D 3 | D 1 | D 0 |
| 7 | W 0 | D 1 | D 0 | W 3 | D 1 |
| 8 | W 2 | D 0 | D 2 | D 6 | D 1 |

A is "**3 or more** were absent" and B is "it rained." The case is the day, not the person.

1. Before counting, write down which you expect to be larger: P(A | B) or P(B | A).
2. Count with tally marks and build the two-way table. The totals must add up to 40 by rows and by columns. If they don't, count again week by week: each one has five days.
3. Compute P(A), P(B), P(A | B), P(B | A) and P(A and B). Next to each one write a sentence that starts with "of the … days."
4. Explain in two lines why P(A | B) and P(B | A) are different, if they use the same days. Name the two totals.
5. Get to P(A and B) by multiplying, through both routes. Check both against the cell in the table.
6. Now multiply P(A) × P(B) directly. How many days out of 40 does it predict? How many are there? Which assumption failed?
7. Someone picks one of the 40 days at random and tells you only that 3 or more people were absent. Would you bet that it rained? Answer with a fraction.

**To pick up later:** keep the table with its totals.

## 3. Slips that remember and slips that don't (35 min)

Mark four slips with R and six with A. Fold them all the same way and mix them. You're going to draw two, **without putting back** the first.

1. There are 10 × 9 = 90 ways to draw two in order, all equally likely if you mixed well. In how many is the first one R? In how many are both R? Compute P(second R | first R).
2. Also compute P(second R | first A). Does the first slip change what you expect from the second?
3. Do it for real: draw two, write down the pair in order (for example, RA), put both back, mix and repeat until you have **20 pairs**. Before starting, write down how many pairs you expect to start with R.
4. Separate your pairs into two piles: those that start with R and those that start with A. Which one answers P(second R | first R)? Count in that pile. How many pairs were left as your total?
5. Compare with the result of 1. Is your run enough to know what the exact probability is?
6. Without drawing any more slips: what would change if you put the first one back before drawing the second? In which of the two games can you multiply 4/10 × 4/10 for "both are R"?

If you don't have slips, any ten things you can't tell apart by touch will do, such as buttons or beans with a mark. If you can't do the draw, use this run, drawn by a program: RA AA RR AA AA AA RR AR RA RA RA AR AA AA AA RA RA AA AA RA. If no pair started with R, draw five more pairs: without cases there's no total.

**To pick up later:** keep the 20 pairs.

## 4. The store and the exchanges (40 min)

**Fictional** case. An online store recorded 500 orders last season:

- 100 were ordered gift-wrapped.
- 150 went by express shipping.
- 60 ended in a product exchange. Of those 60, 27 were gifts and 18 had gone by express shipping.

The team is preparing next season and asks you four things:

- (i) "For every 100 gift orders that come in, how many exchanges should we prepare for?"
- (ii) "When someone comes to the counter to make an exchange, how often will we need the gift receipt?"
- (iii) "A colleague estimated the orders that are gifts and also get exchanged: 20% times 12% is 2.4%, about 12 out of every 500. Do we use it?"
- (iv) "If we see that an order went out by express, do we adjust the chance that it ends in an exchange?"

Write an answer for each one that someone can follow without knowing the notation. Each answer includes the fraction with its total, and what you're assuming in order to use last season's numbers for the next one. At the end, make up a question about those 500 orders that the data **can't** answer and say which number is missing.

Before opening the solution, write down which answer you're least sure of and why. On the site, paste your table from part 2, your 20 pairs with the calculation and the four answers.

> **Source:** part 1 refers to Rafael A. Irizarry, [Introduction to Data Science, chapter 13](https://rafalab.dfci.harvard.edu/dsbook/probability.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): it's only linked and summarized in our own words. Parts 2, 3 and 4 are our own, with fictional data.
