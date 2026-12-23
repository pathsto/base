---
original: 73a4cbb6594b
---
**Allowed help:** none on your first attempt at each part, with paper and an ordinary calculator. In the first part, documentation: the two passages indicated.

# Two alerts on paper

Before each calculation, write down a rough guess of what you expect. Keep your attempts, even if you correct them. Round to one decimal place only at the end, unless told otherwise. All the cases are fictional and their percentages are made up.

## The two terms, on two pages (35 min)

**On Wikipedia.** Open [Bayes’ theorem](https://en.wikipedia.org/w/index.php?title=Bayes%27_theorem&oldid=1381079899), section “Statement of theorem.” Below the formula there is a list with three items.

1. Copy which expression is the prior probability and which is the posterior probability.
2. Next to each one, write the number that corresponds to it in the stadium from the reading when the gate beeps.
3. The formula also has P(B). Say what it counts in the stadium table and how much it is.

Further down, the page writes Aᵢ because it allows for more than two possibilities. In the stadium there are two: with a flare and without a flare.

**In Poldrack’s book.** Open [chapter 11](https://statsthinking21.github.io/statsthinking21-core-site/bayesian-statistics.html) and read from §11.3.1 to §11.3.5. Skip the code and the formulas. The book uses “prior” and “posterior,” as we do here. An airport runs a bag through the same device three times and it gives an alert all three times. The author assumes that 1 in every 1,000,000 passengers carries an explosive, and that the device gives an alert for 99 out of every 100 bags with an explosive and for 1 out of every 100 without one.

4. Write down what you expect the probability to be after the three alerts.
5. Fill in the table for 1,000,000 bags. Multiply by 0.99 in one column and by 0.01 in the other. Don’t round along the way. The decimals are averages, not pieces of a bag.

| | With an explosive | Without an explosive | With an explosive, out of every 100 flagged |
|---|---|---|---|
| Before | 1 | 999,999 | 0.0001 |
| One alert | | | |
| Two alerts | | | |
| Three alerts | | | |

6. Compare the last row with the result in §11.3.5.
7. Copy the sentence from §11.3.3 where the author decides to treat each pass as a separate trial. What would have to happen with a bag without an explosive for that decision not to hold?
8. Assume the extreme case: the device always responds the same way to the same bag. What probability is left after three alerts?

If a page doesn’t open, carry on with the data above, which is enough for items 3, 4, 5, 7 and 8. In item 7, answer only the question. Write down which items you couldn’t compare.

**For next time**, save the table. When you return, explain without looking why the second row starts where the first one ends.

## Purchases with a stolen card (50 min)

An online store received 20,000 purchases. It estimates that 2 out of every 100 were made with a stolen card. Check A gives an alert when the purchase is made far from the cardholder’s home: it flags 80 out of every 100 stolen-card purchases and 10 out of every 100 legitimate ones, almost always from people who are traveling. The first table is already done.

| | A alerts | A doesn’t alert | Total |
|---|---|---|---|
| Stolen | 320 | 80 | 400 |
| Legitimate | 1,960 | 17,640 | 19,600 |
| Total | 2,280 | 17,720 | 20,000 |

1. What is the prior probability that a purchase was made with a stolen card, and what is the posterior probability after A’s alert?
2. Check B gives an alert when the order comes from a phone or computer that the account has never used. It flags 75 out of every 100 stolen-card purchases and 5 out of every 100 legitimate ones. Update the table with the 2,280 purchases flagged by A. What probability do you get if both give an alert? Write down what you assumed and one reason why it might not hold.
3. Using the same table, what probability do you get if A gives an alert and B doesn’t? Is it above or below the initial 2%?
4. Instead of B, the store runs check A again on the same purchases, with the same data. Update the table.
5. Someone does item 4 by multiplying by 80% and by 10% again. What percentage do they get? Explain in two sentences why that number isn’t valid.
6. The base rate wasn’t measured. It could be anywhere between 1% and 4%. Redo the calculations from item 1 and item 2 at each end. Write the two ranges, one for each item, with the clarification you’d give the store.

To check your tables, make sure each row adds up to what it had before the new check. If it doesn’t, redo that row before moving on.

**For next time**, save the tables from items 2 and 4 side by side. When you return, cover the titles and say which is which.

## The sensor installer’s letter (40 min)

A publisher stores books in warehouses. Each warehouse has two water sensors on the floor, from different brands. The person who installed them sent this letter.

> Each sensor goes off on 95 out of every 100 days with a water leak and on 10 out of every 100 days without one. They’re from two brands, so they check each other. There’s a leak on 1 out of every 100 days. If both go off on the same day, the probability that there’s a leak is 47.7%.

The warehouse manager gives you the log. It covers 10,000 warehouse days, and someone checked the floor every day.

| | Both go off | Only 1 | Only 2 | Neither | Total |
|---|---|---|---|---|---|
| With a leak | 90 | 5 | 5 | 0 | 100 |
| Without a leak | 792 | 198 | 198 | 8,712 | 9,900 |

On very humid days, water collects on the cold floor even when there’s no leak.

Write the manager an opinion of up to ten lines. They have to be able to redo every number you give them. They’ll use it to decide whether to put a second sensor like this one in other warehouses, which now have only sensor 1. Say what it would be used for.

**For next time**, copy your three parts into the practice submission. After comparing with the worked solution, mark the first difference and redo that calculation. If everything matches, change the “Without a leak” row so that the two alerts together are worth more. Keep the total at 9,900 and the days each sensor goes off at 990. Say what you changed and why.

> **Sources.** First part: [Bayes’ theorem](https://en.wikipedia.org/w/index.php?title=Bayes%27_theorem&oldid=1381079899), by Wikipedia contributors, version of October 19, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and [Statistical Thinking for the 21st Century, §11.3](https://statsthinking21.github.io/statsthinking21-core-site/bayesian-statistics.html), by Russell A. Poldrack, CC BY-NC 2.0, link and paraphrase only. The extreme case, the store and the warehouses are our own and fictional.
