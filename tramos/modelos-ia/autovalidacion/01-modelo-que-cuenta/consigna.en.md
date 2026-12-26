---
original: d355af62e1ac
---

# Challenge 1 · Build a model that counts and predict what it will write

It covers classes 1 to 4 and can be solved with what you have seen up to class 4.

**The whole challenge uses classes to go deeper:** 1, 2, 3 and 4. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You will build by hand a model that makes up robot names: you split seven names into tokens, count the pairs and predict which names it writes. Then you add a single name to change what it writes. You validate it with an agent or with the page for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** Classes 1 to 4 and a calculator are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. You do not need to program, install anything or have an account.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop between one step and the next, and there is no limit on attempts.
- **It does not block anything.** You can go on to class 5 or to another stage even if you have not finished it.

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

## What you have to achieve

1. **The tokens are right.** The three merges, in order, the seven names split and `lukamikat`.
2. **The table is right.** All the rows, with their counts and proportions, and each row adds up to 1.
3. **The five predictions come from the table.** Each step shows the row, the running totals if there is a draw, and what comes out.
4. **Your name changes what the model writes.** With the new rows in view, `tumika` and `<end>` come out from `t`.

## What you hand in

A single text with four parts, one per step. Write the calculations and not only the results. Proportions go as a fraction or with 3 decimals. For example, this is how to write a made-up row and one step of the draw:

```text
pa: ro 2, <end> 1 → 2/3 and 1/3
I am at pa, number 0.70 → totals 0.667 and 1 → <end> comes out
```

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste yours, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific fact from your work. If something is missing, it gives you a hint and not the solution. Fix it and paste everything again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it ran something it did not run, or approve too much. Do not believe it without looking:

- Ask it for the row and the calculation it relies on. Do that when it says “achieved” too.
- You check **the merges and the counts** by marking each pair on the list of names.
- You check **what comes out at each step** with the running totals of that row.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results of the first three steps and the way to check your name. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

## When it is complete

You decide. It is complete when **all the objectives are “achieved”** and you have checked one fact for each. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know which pair to merge.** Make a list of all the pairs, with one tally mark for each time they appear. Go back to [reading 1 of class 2](../../clases/02-texto-a-tokens/lectura-1.en.md).
- **The table does not add up.** The total of all the counts has to equal the number of tokens left in the seven names. Go back to [reading 1 of class 3](../../clases/03-contar-para-predecir/lectura-1.en.md).
- **The number falls right on a boundary.** “Greater than” is not “greater than or equal to”. Go back to [reading 2 of class 4](../../clases/04-elegir-el-proximo-token/lectura-2.en.md).
- **The proportions with temperature 1/2 do not add up to 1.** You still have to divide again. Go back to [reading 3 of class 4](../../clases/04-elegir-el-proximo-token/lectura-3.en.md).
- **You cannot find the name for step 4.** Look at which row decides the third token and how far behind the option you want is. Split every name you try into tokens before counting.
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the names and the numbers are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
