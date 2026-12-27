---
original: c2887eb15b7b
---

You get two congruences that hold for every n. You prove one by induction and the other by strong induction, and you check what each part of your proof holds up.

- **Allowed help: documentation.** The class readings are fine. The assistant only comes in once you have finished, if you want hints.
- **Where to do it.** On paper or in a text file. There is nothing to install and no account to create.

## The case

Our own cases. There are two claims, and both are true. Your job is to prove them.

**Claim 1.** For every integer n ≥ 0,

$$
2 \cdot 5^{2n} + 3^{n+2} \equiv 0 \pmod{11}
$$

**Claim 2.** Let t be the sequence with t(0) = 5, t(1) = 11 and t(n) = 4 · t(n − 1) + 3 · t(n − 2) for every n ≥ 2. For every integer n ≥ 0,

$$
t(n) \equiv 5 \pmod{6}
$$

## What you have to do

1. **The first proof.** Prove claim 1 by induction.
2. **The second proof.** Prove claim 2 by strong induction.
3. **The test with numbers.** In each proof, do the first step with numbers: the first k + 1 that the step reaches, with the calculation in view.
4. **One case fewer.** Someone hands in the second proof with the same step, but only checks t(0). Say for which values of n claim 2 is proved by that work, and why.

In each proof write P(n), the base case or base cases, the hypothesis with the values it covers, the step and the conclusion. **Mark the line where you use the hypothesis.** The exercise asks you to use it: a proof that gets there without it may be correct, but it is not the one asked for here.

## Check your work

Use “Compare your solution”. It is enough on its own: it has two proofs of the first claim, one of the second and the most common mistakes.

1. **Open it once you have written all four points:** it contains the solution.
2. **Start with part 1,** which has checks. If something does not match, fix it before going on.
3. **Go objective by objective.** It says what each one needs to be **“achieved”**. Find the part of your work that shows it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all three objectives are “achieved”** and, for each one, you have checked the evidence that shows it. You decide.

### If you want a review from your assistant

It is optional. It gives you hints and does not decide whether you did it. The text to copy is under “Ask your assistant for a review”. Use it before you open the solution.

- **When it asks for your work,** paste your answers to the four points in a single message. If you wrote on paper, type it out as text. You do not need the symbols: you can write 5^(2k), 3^(k+2) and “congruent to 5 modulo 6”.
- **For each objective it answers “achieved” or “not yet”,** with the part of your work that shows it. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste the whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, misread what you wrote or call something achieved when it is not. Do not believe it without looking:

- **A calculation:** do it again on paper. For a congruence, subtract the two sides and see whether the modulus divides the difference.
- **A line of the step:** try it with a small k, such as 0, 1 or 2. If it fails for one, the line is wrong. If it does not fail, it still has to be justified for any k.
- **An “achieved” for the step:** ask it which line uses the hypothesis. Cover it. If the proof still reaches P(k + 1), it was not being used there.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it changes the case, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You cannot find P(k) inside P(k + 1).** Write both, one under the other, and split a power: 3^(k+3) is 3 · 3^(k+2). Go back to [reading 2 of class 7](../../clases/07-induccion/lectura-2.en.md).
- **You are left with a large number in front of a power.** You can replace it with another congruent one. Go back to [reading 1 of class 10](../../clases/10-calculo-modular/lectura-1.en.md).
- **You do not know how many base cases you need.** Write down which earlier cases the step uses and find the first k + 1 for which they all exist. Go back to [reading 2 of class 8](../../clases/08-induccion-fuerte/lectura-2.en.md).
- **You got it in one line, without a hypothesis.** That is useful to check that the claim is true. Keep it and also write the one that uses P(k).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the claims and the questions are our own. It uses the definitions and rules of classes 7 to 10.
