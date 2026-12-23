---
original: 7daaf781f4a6
---
# Where the number comes from

I wrote the fridge scores myself. That is not the only way. A score can come from two places:

- **From a rule.** A person decides the number, or what gets added to it or taken away, and writes it down.
- **From examples.** Someone gathers cases and does a calculation. The number is the result.

Often both are in the same table.

## A worked case

Fictional case. In a café, a screen completes the orders that start with “A slice of ___”. There are ten earlier orders: five went on with “pizza”, three with “cake” and two with “pie”. The calculation is simple: one point per order. The owner also wrote a rule: **on Mondays, “pie” gets 4 added**.

On a Monday, the table looks like this:

| Continuation | From the examples | From the rule | Score |
| --- | --- | --- | --- |
| pizza | 5 | | 5 |
| cake | 3 | | 3 |
| pie | 2 | +4 | 6 |
| bread | 0 | | 0 |

“Pie” came first **because of the rule**. With the examples alone, the first would be “pizza”.

Nobody wrote the 0 for “bread”: it is what the calculation gives, because it does not appear in those ten orders. It does not mean that nobody will ever order it.

## The test

How do you know whether a number depends on the examples if nobody tells you? **Add examples of that option and repeat the same calculation.** What moves comes from those examples. What stays fixed does not come from them: it may be a rule, or a number copied from an earlier calculation that nobody has done again. To know which of the two it is, you have to ask or look at where it was copied from.

Two more orders for “pie” arrive. The examples column goes from 2 to 4. The +4 from the rule is still +4. The score goes from 6 to 8.

The new examples have to be **of the option you are testing**. If you add two of “bread”, the 3 for “cake” stays the same, and that does not make it a rule. And the program has to have read the new examples: if it did not, nothing moves either.

## Two confusions

- **“A person wrote it, so it is a rule”.** If you counted the orders by hand, you wrote the 5 for “pizza”, but it comes from the examples: another person repeats the count and gets 5. My fridge numbers, on the other hand, are by feel: I did not count anything. Even if I had read a thousand sentences first, there is no calculation another person can repeat. In this class, a number put down by feel counts as decided by a person, whether or not they read examples.
- **“It comes from examples, so nobody decided anything”.** Someone chose which orders to gather and decided that each one adds 1. The number comes from the calculation; a person chose the calculation.

In a large language model nobody writes the score of each sentence by hand. The numbers it calculates with are adjusted using a huge amount of text. There are still decisions made by people: for example, which texts are used.

## Complete the reason

Fictional case. A program completes signs that say “We close at ___”. It uses eight signs and two rules.

| Continuation | From the examples | From the rule | Score |
| --- | --- | --- | --- |
| eight | 4 | | 4 |
| nine | 3 | +2 | 5 |
| ten | 0 | | 0 |
| eleven | 1 | becomes 0 | 0 |

Copy and complete on your sheet:

- “Ten” and “eleven” end up at 0. The one for “ten” comes from ____ and the one for “eleven”, from ____.
- I add a sign that says “ten”. Its score becomes ____.
- I add a sign that says “eleven”. Its examples column becomes ____ and its score stays at ____, because ____.

Keep your answers for the check.

> **Source:** that the numbers of a large model are adjusted using a lot of text comes from Dan Jurafsky and James H. Martin, [Speech and Language Processing, section 1.1](https://web.stanford.edu/~jurafsky/slp3/1.pdf), draft of August 19, 2026. Link and paraphrase only. The cases, the tables and the test are our own.
