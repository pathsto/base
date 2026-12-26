---
original: f0a950b466bf
---

# Challenge 1 · Solve and explain with the four steps

It covers classes 1 to 4 and can be solved with what you have seen up to class 4.

**The whole challenge uses classes to go deeper:** 1, 2, 3 and 4. The calculations are additions, so you can try it even if you did only the essential classes. If you get stuck looking for the general rule, leave it until you do those classes. It is for practice and does not hold anything up.

You solve a new problem with Pólya’s four steps: understand, plan, carry out and look back. You write each answer with its reason and validate your work with an agent or with the solution for comparison. You do not have to wait for anyone.

- **Allowed help: your classes.** You can reread classes 1 to 4. The assistant only comes in to validate.
- **Where to do it.** On paper. To validate with an agent you will have to type up your work.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 5 or to another stage even if you have not finished it.

## The case

Fictional case. A shop builds stacks of cans in its window, with these rules:

1. Each row has **exactly one can more** than the row above it.
2. A stack has **two rows or more**. The top row has one can or more: it does not have to end in a single one.
3. **All** the cans in the order are used. None are left over and none are missing.
4. A stack is written as the number of cans in each row, from top to bottom. `4, 5, 6` is a stack of three rows that uses 15 cans. Two stacks are the same if they are written the same way.

Each can weighs 400 grams. Any stack fits in the window, however tall or wide it is.

## What to do

Before each calculation, write down what you expect. That prediction is for you: it is not validated.

**1. Understand and plan.** Write what has to be found in part 2 and which fact in the case does not change the answer. Then write how you will separate the possibilities so that you do not skip any.

**2. Thirty cans.** Write **all** the stacks that use exactly 30 cans. Explain why none are missing.

**3. Four rows.** The manager says: “With four rows I can use exactly any even number of cans, from 10 up”. Decide whether that is right. Write which numbers of cans can make a stack of four rows and which cannot, and explain why this holds for any number, including the ones you did not try.

**4. Look back: what to write down.** The shop takes the stacks apart at night and wants to build them again exactly the same. There are two possible notebooks:

- **Notebook A:** keeps only the total number of cans.
- **Notebook B:** keeps the total number of cans and how many there were in the bottom row.

For each notebook, decide whether it is enough to rebuild **any** stack, and show why.

## What you have to achieve

1. **You understood and planned.** You say what is being looked for, which fact is not needed and how you separate the possibilities.
2. **The list for 30 is complete and defended.** All the stacks are there, there are no extra ones, and your reason also covers the numbers of rows you ruled out.
3. **The rule for four rows holds for any number.** It says exactly which numbers work, and explains why those can be built and why the others cannot.
4. **The decision about the notebooks has proof.** If a notebook is not enough, you show two stacks that prove it. If it is enough, you give a reason that holds for any stack.

## What you hand in

A single text with the four parts numbered. Write the stacks with numbers and commas, like `4, 5, 6`. A drawing helps you think, but put what it shows into words.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific detail from your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it checked something it did not check, or approve too much. Do not believe it without looking:

- You check **a stack** by adding up its rows and seeing that each one has one can more than the row above.
- **If it says you are missing a stack,** it will not show it to you. Go back to the number of rows it names and do the calculation again.
- **If it says a reason is not enough,** ask it for a case that your reason leaves unexplained, and check it on paper.
- Do this when it says “achieved” too: ask it which detail it relied on.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the list, an explanation of each part and how to decide whether yours is enough. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the specific detail that shows it and you have checked it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know how to start the list.** Solve a small one first: all the stacks of 9 cans. Then ask yourself what you chose first in each one. Go back to [reading 1 of class 2](../../clases/02-partir-el-problema/lectura-1.en.md).
- **You have several stacks and do not know whether any are missing.** Make one line for each possibility in your plan, including the ones that do not work, and write down the reason. Look for the point after which none can work.
- **You tried many numbers with four rows and cannot find the rule.** Put them in order from smallest to largest and see what happens to the total when you add one can to each row. Go back to [reading 1 of class 4](../../clases/04-hasta-donde-vale/lectura-1.en.md).
- **You do not know how to prove that a notebook is not enough.** Look for two different stacks that leave the same thing written down. Go back to [reading 2 of class 3](../../clases/03-que-datos-importan/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the part where you got stuck.

> **Source:** the case, the questions and the solutions are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
