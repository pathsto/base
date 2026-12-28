---
original: 0d6c71223d94
---

You build by hand a model that makes up robot names: you split seven names into tokens, count the pairs and predict which names it writes. Then you add a single name to change what it writes.

<!-- con-niveles
**The whole challenge uses classes to go deeper:** 1, 2, 3 and 4. If you did only the essential classes, leave it until you do those.
-->

- **Allowed help: documentation.** Classes 1 to 4 and a calculator are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. You do not need to program, install anything or have an account.
- **At your own pace.** You can stop between one step and the next, and there is no limit on attempts.

## The case

Fictional case. A game makes up robot names with a model that learned from this list, in this order:

```text
kamika
lulu
tul
mikami
mika
tumika
luk
```

**The tokens.** They are neither words nor single letters: they come from merging pairs, as in class 2.

1. Each name starts out split into letters.
2. Pairs of neighbors are counted **inside each name**. The last letter of one is not a neighbor of the first letter of the next.
3. The pair with the highest count is merged, in all the names. If there is a tie, the winner is the one that appears first when you read the list in order.
4. You count again and repeat. There are **three merges** in all.

**The table.** It counts which token follows each one, as in class 3, with two details:

- Each name ends with its own `<end>`. Nothing is counted after `<end>`.
- In each row, the options go in the order in which they first appeared when reading the list.

**The writing.** The model receives the first token and goes on until `<end>` comes out or until it has **6 tokens**, counting the first one. `<end>` is not counted. The two rules are those of class 4:

- **The most likely.** In a tie, the first one in the row goes.
- **The draw.** Each choice uses up one number, even if the row has a single option. The first option whose running total is **greater** than the number comes out.

## What you have to do

1. **Split into tokens.** Do the three merges and write down what each name looks like. Then, with those same merges and without counting again, split a name that is not in the list: `lukamikat`.
2. **Build the table.** One row per token, with the counts and the proportions. If a row does not exist, do not make it up.
3. **Predict.** Write the names that come out, with the path token by token:

   | Starts with | Rule | Numbers |
   | --- | --- | --- |
   | `t` | the most likely | |
   | `t` | draw, temperature 1 | 0.95 · 0.65 · 0.75 · 0.10 |
   | `t` | draw, temperature 1/2 | 0.95 · 0.65 · 0.75 · 0.10 |
   | `l` | draw, temperature 1 | 0.74 · 0.39 · 0.75 · 0.90 · 0.50 |
   | `l` | draw, temperature 1/2 | 0.74 · 0.39 · 0.75 · 0.90 · 0.50 |

   If the name ends earlier, the numbers left over are not used.
4. **Change what it writes.** Add **a single name** at the end of the list so that, starting with `t` and always choosing the most likely, the model writes `tumika` and ends there. The name has up to 12 letters and may repeat one from the list. The three merges **stay as they are**: they are not learned again.

## What you hand in

A single text with four parts, one per step. Write the calculations and not only the results. Proportions go as a fraction or with 3 decimals. For example, this is how to write a made-up row and one step of the draw:

```text
pa: ro 2, <end> 1 → 2/3 and 1/3
I am at pa, number 0.70 → totals 0.667 and 1 → <end> comes out
```

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the results of the first three steps, the way to check your name and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** A mistake in the tokens changes everything after it: fix it before going on to the next one.
3. **Find the detail of your work that shows each objective** and check it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one detail of each. You decide.

**To check a detail:**

- **The merges and the counts:** mark each pair on the list of names.
- **What comes out at each step:** work out the running totals of that row.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste your four parts in a single message. If you wrote on paper, type them out.
- **For each objective it answers** “achieved” or “not yet”, with a specific detail of your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it ran something it did not run, or call something achieved when it is not. Do not believe it without looking:

- Ask it for the row and the calculation it relies on. Do that when it says “achieved” too.
- Check what it says with the list above. If it does not match, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know which pair to merge.** Make a list of all the pairs, with one tally mark for each time they appear. Go back to [reading 1 of class 2](../../clases/02-texto-a-tokens/lectura-1.en.md).
- **The table does not add up.** The total of all the counts has to equal the number of tokens left in the seven names. Go back to [reading 1 of class 3](../../clases/03-contar-para-predecir/lectura-1.en.md).
- **The number falls right on a boundary.** “Greater than” is not “greater than or equal to”. Go back to [reading 2 of class 4](../../clases/04-elegir-el-proximo-token/lectura-2.en.md).
- **The proportions with temperature 1/2 do not add up to 1.** You still have to divide again. Go back to [reading 3 of class 4](../../clases/04-elegir-el-proximo-token/lectura-3.en.md).
- **You cannot find the name for step 4.** Look at which row decides the third token and how far behind the option you want is. Split every name you try into tokens before counting.
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the case, the names and the numbers are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
