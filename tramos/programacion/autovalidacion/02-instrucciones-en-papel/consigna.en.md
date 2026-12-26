---
original: fe5abb9d73c9
---

# Challenge 2 · Write and justify instructions on paper

It covers classes 5 to 7 and can be solved with what you have seen up to class 7.

**The whole challenge uses classes to go deeper:** 5, 6 and 7. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You write a sheet of instructions for a new request, you follow it as if you were the machine and you explain why it always works. Then you validate your work with an agent or with the solution for comparison. You do not have to wait for anyone.

- **Allowed help: your classes.** You can reread classes 1 to 7. The assistant only comes in to validate.
- **Where to do it.** On paper. It helps to cut out 16 slips and write a number on them. To validate with an agent you will have to type up your work.
- **How long it takes.** Around an hour and a half. This is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It does not block anything.** You can go on to class 8 or to another stage even if you have not finished it.

## The request

Fictional case. Someone has two piles of photos, the **blue** one and the **red** one. Each photo has a whole number on it. In each pile the photos are already in order: **the one with the smallest number is on top**. There can be repeated numbers, within one pile or between the two. One pile can be empty, or both.

The request: move all the photos to **a single row**, in order from smallest to largest, with equal ones together. The row starts empty.

## What your sheet can say

Whoever follows it does only what is written. They can only see the top photo of each pile.

**Orders.** There are two and they always add at the end of the row:

- “Move the top blue photo”.
- “Move the top red photo”.

If that pile is empty, the order is **impossible** and the test is cut short.

**Questions.** You can use these, and also with “no” or “not”:

- “Are there photos left in blue?” and “Are there photos left in red?”.
- “Is the top blue photo less than the top red photo?”. Also with “greater than”, “equal to”, “less than or equal to” and “greater than or equal to”. **If one of the two piles is empty, the question is impossible** and the test is cut short.

**Forms.** “If… Otherwise…”, “While” and “End”, with the lines that depend on another one indented to the right. Two questions can be joined with “and” or with “or”. They are answered from left to right, and the second is skipped if the first already decides: with “and”, when the first gives no; with “or”, when it gives yes.

**You cannot** look at a photo that is not on top, or look at the row, or put a photo back in a pile, or write numbers down.

**Comparisons.** Each time a question that compares the two top photos is answered, count **one**. Asking whether there are photos left does not count.

This example uses the right forms, but **does not meet the request**:

```
1  While there are photos left in blue:
2      Move the top blue photo
3  End
```

## What to do

**1. Your sheet.** Write it with the lines numbered. Then follow it to the letter in two tests: one with three photos or more in each pile and another in which one pile starts empty. Write one line each time you are about to read a “While”: what is left in each pile, what the row looks like and how many comparisons so far.

**2. Why it ends.** Say which quantity goes down in each round and why it cannot go down forever. If your sheet has more than one “While”, answer for each one.

**3. What is preserved.** Write an invariant: a sentence that is true each time your first “While” is about to be read. It has to help you make sure that the row ends up in order and that no photo is lost. Explain why it is true at the start, why each round preserves it and what happens from the moment that “While” finishes until End.

**4. How much work it takes.** With **3 photos in blue and 5 in red**, how many comparisons does your sheet make at least and at most? Show a pair of piles that reaches each number and explain why there cannot be fewer or more.

## What you have to achieve

1. **Your sheet works with any pair of piles allowed.** It reaches End with nothing impossible, with all the photos in the row and in order. Your two tests show what the sheet says, not what you wanted it to do.
2. **You explain why it ends,** with a quantity that goes down in each round.
3. **You explain what is preserved,** and it follows from there that the final row is in order and complete.
4. **You count the work.** The minimum and the maximum are those of your sheet, with a pair of piles for each one and the reason why there are no fewer and no more.

## What you hand in

A single text with the four parts numbered. Write the piles from top to bottom and the row from left to right. In the sheet, use spaces to mark the indented lines.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific detail from your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it checked something it did not check, or approve too much. Do not believe it without looking:

- **If it says your sheet fails,** ask it for the two piles where it fails. Follow your sheet with those piles, line by line, with the slips.
- **If it says it works,** ask it for a test with an empty pile and another with repeated numbers, and follow at least one.
- **If it disputes your count of comparisons,** count them yourself with the pair of piles it shows you.
- **If it says a reason is not enough,** ask it what it leaves unexplained.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has pairs of piles to test your sheet, two sheets that work and how to decide whether your reasons are enough. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the specific detail that shows it and you have checked it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know what to write first.** Do it with slips, looking only at the two on top. Which one do you move and what did you look at to decide? Write that, and only then think about when it repeats.
- **Your sheet works in one test and is cut short in another.** Mark the impossible line and look for the question that should have come before it. Go back to [reading 3 of class 6](../../clases/06-elegir-y-repetir/lectura-3.en.md).
- **There are photos left unmoved.** Follow the sheet until End and see what is in each pile at that moment.
- **You cannot find the invariant.** Look at your table and ask yourself what is true in every line. That the row is in order is not enough: how does the row relate to what is still in the piles? Go back to [reading 2 of class 7](../../clases/07-buscar-y-ordenar/lectura-2.en.md).
- **You cannot find the minimum or the maximum.** Try piles where one runs out very soon and piles where both last until the end.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the rules and the sheets are our own. Where the method comes from is stated in `comparar.en.md`, because it shows the solution. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
