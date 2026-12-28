---
original: 3a1a88c658f8
---

You write a sheet of instructions for a new request, you follow it as if you were the machine and you explain why it always works.

<!-- con-niveles
**The whole challenge uses classes to go deeper:** 5, 6 and 7. If you did only the essential classes, leave it until you do those.
-->

- **Allowed help: your classes.** You can reread classes 1 to 7. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper. It helps to cut out 16 slips and write a number on them. If you want an assistant to review it, you will have to type up your work.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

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

## What you hand in

A single text with the four parts numbered. Write the piles from top to bottom and the row from left to right. In the sheet, use spaces to mark the indented lines.

## Check your work

When you finish, open “Compare your solution”, further down this page. It has pairs of piles to test your sheet, two sheets that work and how to decide whether your reasons are enough. You do not need an assistant. If you want one to review your work, do that before you open it: see the end of this section.

1. **Compare one part at a time.** Each one says when its objective is “achieved”.
2. **Look in your work for the detail that shows it** and check it. Follow your sheet line by line, with the slips.
3. **Fix whatever is missing** and compare again.

**It is complete when all four objectives are “achieved” and you have checked one detail of each.** You decide. There is no averaging: if one is “not yet”, fix that part.

### If you want help from an assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste your four parts in a single message.
- **For each objective it answers** “achieved” or “not yet”, with a specific detail from your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it checked something it did not check, or accept something that is not right. Do not believe it without looking:

- **If it says your sheet fails,** ask it for the two piles where it fails. Follow your sheet with those piles, line by line, with the slips.
- **If it says it works,** ask it for a test with an empty pile and another with repeated numbers, and follow at least one.
- **If it disputes your count of comparisons,** count them yourself with the pair of piles it shows you.
- **If it says a reason is not enough,** ask it what it leaves unexplained.
- If it does not match what the assistant said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know what to write first.** Do it with slips, looking only at the two on top. Which one do you move and what did you look at to decide? Write that, and only then think about when it repeats.
- **Your sheet works in one test and is cut short in another.** Mark the impossible line and look for the question that should have come before it. Go back to [reading 3 of class 6](../../clases/06-elegir-y-repetir/lectura-3.en.md).
- **There are photos left unmoved.** Follow the sheet until End and see what is in each pile at that moment.
- **You cannot find the invariant.** Look at your table and ask yourself what is true in every line. That the row is in order is not enough: how does the row relate to what is still in the piles? Go back to [reading 2 of class 7](../../clases/07-buscar-y-ordenar/lectura-2.en.md).
- **You cannot find the minimum or the maximum.** Try piles where one runs out very soon and piles where both last until the end.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the first part.

> **Source:** the case, the rules and the sheets are our own. Where the method comes from is stated in “Compare your solution”, because it shows the solution. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
