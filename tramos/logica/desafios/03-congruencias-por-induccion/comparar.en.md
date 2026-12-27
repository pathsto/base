---
original: 5adf61af5afd
---

Part 1 has checks. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

## 1. Checks

| n | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 2 · 5²ⁿ + 3ⁿ⁺² | 11 | 77 | 1331 | 31,493 | 781,979 |
| divided by 11 | 1 | 7 | 121 | 2863 | 71,089 |
| t(n) | 5 | 11 | 59 | 269 | 1253 |
| remainder of t(n) divided by 6 | 5 | 5 | 5 | 5 | 5 |

Go through each proof with these questions:

- Is P(n) about a single n?
- How many base cases did you check? The first proof needs one. The second, if the step uses the two previous cases, two.
- Does the hypothesis say “for some arbitrary k”, and from which value?
- Cover the line where you use it. Does the proof break? It has to break.
- Does the conclusion say from which n it holds?

## 2. Claim 1

**P(n)** is “2 · 5²ⁿ + 3ⁿ⁺² ≡ 0 (mod 11)”.

**Base case.** P(0): 2 · 5⁰ + 3² = 2 + 9 = 11 ≡ 0 (mod 11).

**Step.** Let k ≥ 0 be arbitrary and suppose P(k): 2 · 5²ᵏ + 3ᵏ⁺² ≡ 0 (mod 11). We have to reach 2 · 5²ᵏ⁺² + 3ᵏ⁺³ ≡ 0 (mod 11).

$$
\begin{aligned}
2 \cdot 5^{2k+2} + 3^{k+3} &= 25 \cdot (2 \cdot 5^{2k}) + 3 \cdot 3^{k+2} \\
&\equiv 3 \cdot (2 \cdot 5^{2k}) + 3 \cdot 3^{k+2} && \text{because } 25 \equiv 3 \pmod{11} \\
&= 3 \cdot (2 \cdot 5^{2k} + 3^{k+2}) \\
&\equiv 3 \cdot 0 = 0 \pmod{11} && \text{by the hypothesis}
\end{aligned}
$$

**Conclusion.** P(0) holds, and so does the step for every k ≥ 0. By induction, P(n) holds for every n ≥ 0.

**With multiples.** If 2 · 5²ᵏ + 3ᵏ⁺² = 11m, then 2 · 5²ᵏ = 11m − 3ᵏ⁺², and

$$
2 \cdot 5^{2k+2} + 3^{k+3} = 25\,(11m - 3^{k+2}) + 3 \cdot 3^{k+2} = 275m - 22 \cdot 3^{k+2} = 11\,(25m - 2 \cdot 3^{k+2})
$$

The hypothesis is used when 2 · 5²ᵏ is replaced.

**The first step, with numbers.** From P(0) to P(1): 25 · 2 + 3 · 9 = 50 + 27 = 77 = 11 · 7.

**A correct proof that is not enough here.** Since 5² = 25 ≡ 3 (mod 11), 2 · 5²ⁿ + 3ⁿ⁺² ≡ 2 · 3ⁿ + 9 · 3ⁿ = 11 · 3ⁿ ≡ 0. It is true and short, and it is useful as a check. It does not use P(k): the induction stayed inside the power rule.

## 3. Claim 2

**P(n)** is “t(n) ≡ 5 (mod 6)”.

**Base cases.** t(0) = 5 ≡ 5, and t(1) = 11 = 6 + 5 ≡ 5 (mod 6).

**Step.** Let k ≥ 1 be arbitrary and suppose P(j) for every j with 0 ≤ j ≤ k. Since k + 1 ≥ 2, the rule of the sequence applies, and k and k − 1 are between 0 and k:

$$
\begin{aligned}
t(k+1) &= 4 \cdot t(k) + 3 \cdot t(k-1) \\
&\equiv 4 \cdot 5 + 3 \cdot 5 && \text{by the hypothesis, for } k \text{ and for } k-1 \\
&= 35 = 6 \cdot 5 + 5 \equiv 5 \pmod{6}
\end{aligned}
$$

**Conclusion.** P(0) and P(1) are checked, and the step holds for every k ≥ 1. By strong induction, P(n) holds for every n ≥ 0.

**The first step, with numbers.** The first k + 1 is 2: t(2) = 4 · 11 + 3 · 5 = 59 = 6 · 9 + 5.

**One case fewer.** If only t(0) is checked, the claim is proved for **n = 0 and nothing else**. The step does not reach 1, because the rule starts at n = 2. Reaching 2 needs P(1), which nobody checked, and so do the following ones. The claim is still true: what is missing is the proof.

**Another way.** Call Q(n) “t(n) ≡ 5 and t(n + 1) ≡ 5 (mod 6)”. With Q, simple induction is enough: the base case Q(0) checks t(0) and t(1), and Q(k + 1) follows from Q(k) with the same calculation.

## 4. When it is “achieved”

- **Objective 1:** P(n) with no “for every” inside, case 0 in the first proof and cases 0 and 1 in the second, with their numbers.
- **Objective 2:** in both, an arbitrary k, a hypothesis that covers what you use, a line that cannot be covered up and correct calculations all the way to P(k + 1).
- **Objective 3:** in both, from which n it holds and why; 77 and 59, with the calculation (if you checked more base cases, the first one your step reaches, which is in the table in part 1); and “only n = 0” in point 4, with the reason.

**If your step is written in another way,** check it line by line. Try each line with a small k: if it fails, the line is wrong. If it does not fail, you still have to say which rule justifies it for any k.

| Common mistake | What is missing |
|---|---|
| Calculating several n and seeing that they work | There are infinitely many left |
| Assuming the claim holds for every n | That is what has to be proved. It is assumed for one k |
| Starting from P(k + 1) and reaching P(k) | It is the conditional the other way round |
| Writing “by the hypothesis” in a line that does not need it | The hypothesis has to replace something |
| In the second proof, assuming only P(k) | The step uses P(k − 1) too |
| Replacing an exponent with its remainder modulo 11 | The exponent cannot be replaced like that |

## 5. What to do next

- **All three objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If you use an assistant and it tells you something else,** ask it for the line and a small k that shows the mistake, and do the calculation. If both sides are congruent for that k, the example shows nothing: ask for another one, or see whether your line follows from the previous ones.

> **Source:** the claims and the proofs are our own.
