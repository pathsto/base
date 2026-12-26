---
original: fd4e9eed6f12
---

# Challenge 1 · Check a proposition and negate a quantified statement

It covers classes 1 to 3 and can be solved with what you have seen up to there.

**The whole challenge uses classes to go deeper:** 2 and 3. Only the table for comparing comes from class 1, which is essential. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You get a rule with two versions and a report about several boat trips. You check whether the versions say the same, you negate the report and you put it to the test with logs. You validate your work with an agent or with the solutions for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** The class readings are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. There is nothing to install and no account to create.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 4 or to another stage even if you have not finished it.

## The case

Fictional case. A cooperative crosses a river with a boat.

### The rule at the dock

> The boat sails only if both things hold: there is a pilot and there is no red flag.

Two people rewrote it for a sign:

- **Note 1:** “If the pilot is missing or there is a red flag, the boat does not sail”.
- **Note 2:** “When there is no red flag, the boat sails only if there is a pilot”.

Use these letters: **S**, the boat sails; **P**, there is a pilot; **R**, there is a red flag. All three are about the same boat at the same moment.

### The weekly report

> If some trip was at night, then all the trips with passengers had life jackets for everyone.

The domain is the trips of the week. Use **N(x)**, x was at night; **C(x)**, x carried passengers; **J(x)**, x had life jackets for everyone. This is the log:

| Trip | N(x) | C(x) | J(x) |
|---|---|---|---|
| 1 | F | T | T |
| 2 | F | T | F |
| 3 | F | F | F |
| 4 | F | F | T |

A colleague proposes this negation of the report: “Some night trip with passengers did not have life jackets for everyone”.

## What you have to do

1. **The notes.** Write the rule and the two notes with letters. For each note, decide whether it says the same as the rule. If it does, show it in a way that covers every case. If it does not, name every case where they differ, with the value of each one.
2. **The negation.** Write the report with quantifiers. Then write its negation in words and in symbols, with the ¬ right next to the predicates: none in front of a quantifier or a parenthesis.
3. **The log.** Decide whether the report is true or false in the log and which trips show it. Do the same with your negation.
4. **One cell.** Change a single cell of the log so that the report changes its value. Say which one, and which trips decide it now.
5. **The proposal.** Write the colleague’s negation in symbols and decide whether it says the same as yours. If it does, justify it. If it does not, make up the log with the fewest trips where they have different values, and explain why fewer trips cannot work.

## What you have to achieve

1. **The rules are checked.** The three formulas say what the sentences say, and each decision about the notes has evidence that covers every case (point 1).
2. **The negation is exact.** It is true when the report is false, and false when it is true, in any log. It is given in words and in symbols (point 2).
3. **The logs decide.** Each value in points 3, 4 and 5 is correct and names the trips that show it.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your answers to the five points, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with the part of your work that shows it. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste the whole work again.

If you wrote on paper, type it out as text. You do not need the symbols: you can write “not”, “and”, “or”, “if… then…”, “for all x” and “there is an x”, with parentheses.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, misread what you wrote or approve too much. Do not believe it without looking:

- **A row of the table:** put the three values into the formula and calculate from the inside out.
- **A negation:** if the agent says yours is wrong, ask it for a log where your negation and the report have the same value. Calculate both. If they come out different, that log does not show any mistake.
- **An “achieved”:** ask it which row or which trip it looked at, and check it on your sheet.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it changes the case, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the full table, the negation, the logs and the most common mistakes. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and, for each one, you have checked the evidence that shows it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know which way the arrow goes.** “A only if B” asks for B every time A happens. Go back to [reading 2 of class 2](../../clases/02-implicaciones/lectura-2.en.md).
- **A note looks the same and you are not sure.** First find when each one fails and compare those rows. Go back to [reading 3 of class 1](../../clases/01-proposiciones/lectura-3.en.md).
- **Your negation ends up with another arrow.** Look at what is in charge in the report and what has to happen for that to fail. Go back to [reading 2 of class 3](../../clases/03-cuantificadores/lectura-2.en.md).
- **The report gives a value you did not expect.** Calculate separately what comes before and after “then”. Go back to [reading 3 of class 3](../../clases/03-cuantificadores/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only part 1.

> **Source:** the case and the questions are our own. It uses the definitions of classes 1 to 3.
