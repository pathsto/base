---
original: 7f742f7a7040
---
# Powers, induction and the sum of the digits

In the previous block, the table of powers was built by multiplying one step at a time. This block turns that into a rule for every exponent, with an induction for you to complete, and uses it to explain why a number leaves the same remainder as the sum of its digits.

## A rule for every power

If a ≡ b (mod n), then aᵐ ≡ bᵐ (mod n) for every m ≥ 0. It's proved by induction on m, with this statement:

$$
P(m): \quad a^m \equiv b^m \pmod{n}
$$

**Base case.** With m = 0, a⁰ = 1 and b⁰ = 1, and 1 ≡ 1.

**Step, for you to complete.** Suppose P(k) holds, that is, aᵏ ≡ bᵏ (mod n), for an arbitrary k ≥ 0. You have to reach P(k + 1). Write the two powers as products:

$$
a^{k+1} = a^k \cdot a \qquad\qquad b^{k+1} = b^k \cdot b
$$

Your turn. On your sheet, explain why aᵏ⁺¹ ≡ bᵏ⁺¹ (mod n) follows from that. Which rule from the previous block do you use? In which line do you use the hypothesis P(k), and in which one that a ≡ b?

## A proof in one line

In the review you proved by induction that 10ⁿ − 1 is a multiple of 9. With the rule for powers it takes one line, because 10 = 9 + 1 leaves remainder 1:

$$
10 \equiv 1 \pmod{9} \quad\Longrightarrow\quad 10^n \equiv 1^n = 1 \pmod{9}
$$

and that says that 9 divides 10ⁿ − 1. It isn't a proof without induction: the induction is done once, in the rule for powers, and it works for any base and any modulus.

## The sum of the digits

Each digit of a number is multiplied by a power of 10. Since every power of 10 leaves remainder 1 modulo 9, it can be replaced with 1:

$$
5284 = 5 \cdot 10^3 + 2 \cdot 10^2 + 8 \cdot 10 + 4 \equiv 5 + 2 + 8 + 4 = 19 \equiv 1 \pmod{9}
$$

To check it: 5284 = 9 · 587 + 1. Every number is congruent modulo 9 to the sum of its digits, and that's why it's a multiple of 9 if and only if the sum of its digits is. Since 10 ≡ 1 modulo 3 as well, the rule works the same way for 3.

## Casting out nines

If a · b = c, the remainders modulo 9 also satisfy the calculation: the remainder of a times that of b leaves the same remainder as c. With 5284 · 7 = 36 988, the remainders of the factors are 1 and 7, and 1 · 7 = 7; the digits of 36 988 add up to 34, and 34 ≡ 7. They match.

Notice the form of the rule: "if the calculation is right, the remainders match." What you can safely conclude is its contrapositive, which fails in the same cases as the rule: if the remainders don't match, the calculation is wrong. That they match doesn't prove it's right.

Save your answers before the check.

> **Sources.** Adapted from Wikipedia contributors, [Aritmética modular](https://es.wikipedia.org/w/index.php?title=Aritm%C3%A9tica_modular&oldid=174699291) (in Spanish), section "Proposiciones básicas," Proposition 3 (powers, by induction), and subsection "Teorema (Criterios de divisibilidad)" (the sum of the digits modulo 3 and modulo 9), and from [Prueba del nueve](https://es.wikipedia.org/w/index.php?title=Prueba_del_nueve&oldid=176134120) (in Spanish), introduction and section "Prueba del nueve en la multiplicación" (what it guarantees when it fails and what it doesn't when it passes), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: the induction starts at m = 0 and leaves the step for you to complete; the examples and the comparison with the review are our own. The sum of the digits is also in Oscar Levin, [Discrete Mathematics: An Open Introduction, §6.2](https://discrete.openmathbooks.org/dmoi4/sec_addtops-numbth.html), Example 6.2.3, which is only linked.
