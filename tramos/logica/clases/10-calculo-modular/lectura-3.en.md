---
original: acebfcfc13c4
---
# Can you solve for it?

A congruence can also have an unknown, like 4z ≡ 2 (mod 6): you look for the integers z that satisfy it. By block 1, if some z satisfies it, any number congruent to z satisfies it too, because in 4 · z you can replace z with another number from its class. That's why it's enough to try the n candidates 0, 1, …, n − 1, and the answer is whole classes. There can be one, several or none.

Before accepting a modular calculation, run it through these four checks.

1. **What gets replaced.** The numbers being added, subtracted or multiplied can be replaced with another congruent one, a negative one included. The exponent can't: to shorten it, look in the table of powers for one that gives 1.
2. **The candidates.** If there's an unknown modulo n, write down the table of the n candidates before solving.
3. **Each step.** Check each step you take to solve for the unknown against that table: it must leave exactly the same solutions.
4. **For every.** A claim that holds for every integer isn't proved with examples. It's proved with the rules, by trying the n candidates or by induction.

## Try it without a model

Our own cases.

**Case A.** A classmate solves 4z ≡ 2 (mod 6) like this: "I divide both sides by 2 and get 2z ≡ 1 (mod 6). But 2z is even and every number congruent to 1 modulo 6 is odd, so there's no solution." Is he right? Run his reasoning through the checks.

**Case B.** A classmate computes 2ⁿ + 1 for n = 1, 3, 5 and 7, gets 3, 9, 33 and 129, and concludes: "2ⁿ + 1 is a multiple of 3 for every odd n." Is what she did enough? Is the claim true? If it is, prove it; if not, give a counterexample. What happens with even n?

On paper, run each case through the checks. Save your answers before the quiz.

## Takeaways

- If a ≡ b and c ≡ d (mod n), then a + c ≡ b + d, a − c ≡ b − d and ac ≡ bd: in a calculation each number can be replaced with another from its class, at any step.
- The rule for powers, aᵐ ≡ bᵐ, follows from the product rule by induction. The exponent isn't replaced with its remainder modulo n: it's shortened with the cycle in the table.
- Since 10 ≡ 1 (mod 9), every number leaves the same remainder as the sum of its digits. Casting out nines guarantees an error when it fails, not a correct result when it passes.
- A congruence with an unknown modulo n is solved by trying n candidates, and each step taken to solve it is checked against them.

> **Sources.** The checks and the two cases are our own application of Wikipedia contributors, [Aritmética modular](https://es.wikipedia.org/w/index.php?title=Aritm%C3%A9tica_modular&oldid=174699291) (in Spanish), section "Proposiciones básicas," Propositions 2 and 3, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That with a small modulus you can try every value is also in Oscar Levin, [Discrete Mathematics: An Open Introduction, §6.2](https://discrete.openmathbooks.org/dmoi4/sec_addtops-numbth.html), *Solving Congruences*, which is only linked.
