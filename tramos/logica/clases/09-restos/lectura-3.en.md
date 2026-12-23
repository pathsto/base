---
original: 8f2cc2be0713
---
# Which class does it fall in?

Before you accept a calculation with remainders, run it through these four checks.

1. **The remainder.** Is it between 0 and n − 1? With a negative number, write the full division with remainder, a = q · n + r, and check the arithmetic.
2. **The congruence.** To decide whether a ≡ b (mod n), subtract and see whether n divides the difference. If you also compared remainders, both calculations have to say the same thing.
3. **The classes.** Modulo n there are exactly n classes, and each integer is in exactly one.
4. **The chains.** Adding n doesn't change the class modulo n. If the step of an induction adds n, each base case covers only one class.

A fact of the trade: not every programming language computes the remainder this way. Python's % operator gives the remainder of division with remainder. The one in JavaScript and the one in C use **truncated division**: they compute the remainder as if both numbers were positive and give it the sign of the number being divided.

## Try it without a model

Our own fictional cases.

**Case A.** The system from the warm-up question is written in JavaScript. A record's file is computed with d % 7, with 0 for Monday and 6 for Sunday, and d counted from a reference Monday. A record arrives with d = −10. Which file does the program compute? Which day is it really? What change to the code gives the correct file for any d, positive or negative?

**Case B.** With 3- and 5-credit tokens, someone wants to prove that any amount n ≥ 8 can be paid. The step adds a 3-credit token. As base cases they checked 8 = 3 + 5 and 10 = 5 + 5. Which amounts are proved? Is any class missing? How do you complete the proof?

On paper, run each case through the checks. Save your answers before the quiz.

## Takeaways

- The remainder of dividing a by n is the only r with a = q · n + r and 0 ≤ r < n, also when a is negative.
- a ≡ b (mod n) means that a and b leave the same remainder, and that's the same as n dividing a − b.
- Congruence modulo n is an equivalence relation: its classes are the n remainder classes, and they partition the integers.
- A language's % operator may not give the remainder of division with remainder for negative numbers: before you use it, check which one it computes.

> **Sources.** The checks are our own application of Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), §2.3, Example 2.13, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That Python gives the remainder of division with remainder and that JavaScript and C use truncated division comes from Wikipedia contributors, ["Modulo"](https://en.wikipedia.org/w/index.php?title=Modulo&oldid=1391329789), sections "Variants of the definition" and "In programming languages," [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and was checked by running the operations in Python 3 and in Node.js. The same warning about languages is in Mathematics for Computer Science, §8.1.2, which is in the bibliography for going further and is only linked.
