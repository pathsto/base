---
original: 14b495190664
---
# Shared problem list

Choose one fictional case. Before coding, sketch the plan and write down a typical case, a boundary case and an attempt to refute your plan, with predicted results on paper. Only then run the program. Keep any discrepancies and explain what changed and what your tests do not cover.

1. **The counter.** A display shows a nonnegative integer in base four. Each position is worth four times the one to its right and the last is worth one unit. You receive a nonempty list of digits from 0 to 3, most significant first, with no leading zeros except for zero itself. Return the immediately preceding and following numbers in that format without converting to another base. Return an empty list for the predecessor of zero.
2. **Snack time.** Each group divides its pies equally among its members. All pies are the same size and can be cut into fractions. You receive a nonempty list of integer pairs (pies, people), with zero or more pies and at least one person per group. In which groups does each person get the most? Return all positions tied for the largest share, in input order, counting from 1. Compare exactly, without rounding. In Python, `for pies, people in groups:` takes the two numbers of one pair in each round.
3. **The sign.** You receive a nonempty list of digits from 0 to 9 and an integer k from 0 to one less than the digit count. Erase exactly k digits without changing the order of the rest. Return the list representing the largest possible number. Keep any remaining leading zeros.

In Logic you can represent the conditions, in Critical thinking discuss missing evidence and in Writing give a reproducible explanation. You can start without completing those stages.

> Adapted from Michelle Manes, *Mathematics for Elementary Teachers*, © 2018: [counter, problem 28](https://pressbooks.oer.hawaii.edu/mathforelementaryteachers/chapter/problem-bank-2/), [snack time, problem 6](https://pressbooks.oer.hawaii.edu/mathforelementaryteachers/chapter/problem-bank-4/) and [sign, problem 42](https://pressbooks.oer.hawaii.edu/mathforelementaryteachers/chapter/problem-bank-2/). Changed contexts and generalized inputs and outputs. Originals and adaptations: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
