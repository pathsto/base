---
original: 440d546f0f2e
---

# Challenge 3 · Justify a congruence by induction

It covers classes 7 to 10 and can be solved with what you have seen up to there.

**The whole challenge uses classes to go deeper:** 7, 8, 9 and 10. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You get two congruences that hold for every n. You prove one by induction and the other by strong induction, and you check what each part of your proof holds up. You validate your work with an agent or with the solutions for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** The class readings are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. There is nothing to install and no account to create.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 11 or to another stage even if you have not finished it.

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

## What you have to achieve

1. **The start is complete.** In both proofs, P(n) is about a single n, and all the base cases the step needs are checked with numbers.
2. **The step uses the hypothesis.** In both, the hypothesis is assumed for an arbitrary k, with the values it covers. It is used in a marked line, every calculation is correct and the step reaches P(k + 1).
3. **The ending claims exactly what was proved.** In both, the conclusion says from which n it holds and why what was done is enough. The test with numbers is correct, and so is the answer to point 4.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your answers to the four points, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with the part of your work that shows it. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste the whole work again.

If you wrote on paper, type it out as text. You do not need the symbols: you can write 5^(2k), 3^(k+2) and “congruent to 5 modulo 6”.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, misread what you wrote or approve too much. Do not believe it without looking:

- **A calculation:** do it again on paper. For a congruence, subtract the two sides and see whether the modulus divides the difference.
- **A line of the step:** try it with a small k, such as 0, 1 or 2. If it fails for one, the line is wrong. If it does not fail, it still has to be justified for any k.
- **An “achieved” for the step:** ask it which line uses the hypothesis. Cover it. If the proof still reaches P(k + 1), it was not being used there.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it changes the case, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has two proofs of the first claim, one of the second and the most common mistakes. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and, for each one, you have checked the evidence that shows it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You cannot find P(k) inside P(k + 1).** Write both, one under the other, and split a power: 3^(k+3) is 3 · 3^(k+2). Go back to [reading 2 of class 7](../../clases/07-induccion/lectura-2.en.md).
- **You are left with a large number in front of a power.** You can replace it with another congruent one. Go back to [reading 1 of class 10](../../clases/10-calculo-modular/lectura-1.en.md).
- **You do not know how many base cases you need.** Write down which earlier cases the step uses and find the first k + 1 for which they all exist. Go back to [reading 2 of class 8](../../clases/08-induccion-fuerte/lectura-2.en.md).
- **You got it in one line, without a hypothesis.** That is useful to check that the claim is true. Keep it and also write the one that uses P(k).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only part 1.

> **Source:** the claims and the questions are our own. It uses the definitions and rules of classes 7 to 10.
