---
original: 87b8debff4cd
---

# Challenge 1 · Reconstruct an argument and detect a fallacy

It covers classes 1 to 3 and can be solved with what you have seen up to class 3.

You get a message that wants to convince a group to throw something away. You take it apart, decide which parts hold up and write it again. Then you validate your work with an agent or with an answer for comparison. You do not have to wait for anyone.

- **Allowed help: the readings of classes 1 to 3.** The assistant only comes in to validate.
- **Where to do it.** On paper or in a file of your own. If you are going to use an agent, a file is better, so that you can paste it.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop between one part and the next, and there is no limit on attempts.
- **It does not block anything.** You can go on to class 4 or to another stage even if you have not finished it.

## The case

Everything is **fictional**: the club, the people, the message and the notebook.

A club makes badges with a hand machine: you put a metal blank in the mold and pull down a lever. The badges are coming out crooked. Noelia writes in the group chat:

> (1) Another wasted afternoon! (2) The badges are still coming out crooked. (3) The new table did not start the problem: we brought it in on June 10 and the badges from June 3 had already come out crooked. (4) Either it was the table or it is the blanks we started using in May. (5) So it is the blanks. (6) Besides, they were chosen by Ramiro, who is never on time. (7) Let's throw them away before we start the big order on the 28th.

The club's notebook is written up every day. Take it as true:

- Until May 19, all the badges came out straight. They were using the old blanks and the old mold.
- On May 20 they started using two things: the new blanks and the new mold. Since that day they have always used the two together, and crooked badges come out every day.
- On June 10 they changed the table.
- They kept the old mold and a box of old blanks. Both still work. Any of the blanks fits in either of the molds.
- The machine is always used by the same person.

## What you have to achieve

1. **The card is faithful.** It has the final conclusion, the intermediate conclusions and all the reasons the message gives, written as statements and joined by arrows. What you added is marked.
2. **You found what is left unsaid.** You wrote an implicit premise of the last step and showed that the argument depends on it.
3. **Each arrow has its verdict.** You said whether it holds up and why. Where it does not, you showed a case that is possible according to the notebook, or the option that is missing.
4. **The repair goes just far enough.** Your message says only what the reasons can support, and your test separates the explanations that are left.

## What you hand in

A single text with four parts:

- **A. The card.** One statement per line, with P for the premises, IC for the intermediate conclusions and C for the final one. Below, the arrows: `P1 + P2 → IC1`. If you leave out a sentence of the message, say why.
- **B. What is left unsaid.** An implicit premise of the arrow that leads to the final conclusion, marked “[implicit]”. Next to it, what happens to that conclusion if the premise is false and everything else stays the same.
- **C. The verdicts.** For each arrow: it holds up or it does not, and why. If it does not, the case that breaks it or the option that is missing. The name of the fallacy is optional.
- **D. The repair.** Noelia's message written again, in 80 words at most, without saying more than what is known. Below, a test the club can do with what it has: what it changes, what it leaves the same and what it would conclude from each possible result.

Do them in that order. Reconstructing is not judging: in part A, write what the message says, even if it seems weak to you.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your four parts in a single message, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with the sentence of yours that shows it. The first time, it names everything that is missing, with hints and without the solution. Fix it and paste the four parts again.

**The agent can be wrong**, even when it sounds sure: it can misread a fact, make up a sentence or approve too much. Do not believe it without looking:

- Ask it for two things: **your exact sentence** and **the exact fact in the case** it relies on. Do that when it says “achieved” too.
- Look for both. If one of them is not in your work or on this page, that part of its answer does not count.
- You check **a verdict** with the test from class 3: accept the reasons and see whether the case that breaks the arrow is possible according to the notebook. If the arrow chooses from a list, see whether an option is missing.
- You check **the test** by counting how many things change compared with what the club uses today.
- You count **the 80 words** of the message yourself: the agent does not do it.
- If it does not match what the agent said, what you checked is what counts. Show it the fact and ask it to review its answer. If it changes its mind only because you insisted, that proves nothing.
- If it makes up facts, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has a list for reviewing your work and then an explained answer. It is enough to complete the challenge, with no account and nothing to pay. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the sentence of yours and the fact in the case that show it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know what is a premise and what is a conclusion.** Read two lines with “therefore” in between, and then the other way round. Go back to [reading 3 of class 2](../../clases/02-premisas-y-conclusion/lectura-3.en.md).
- **You cannot find an implicit premise.** Ask what would have to be true for it to make sense to do what Noelia asks, and not something else. Go back to [reading 2 of class 2](../../clases/02-premisas-y-conclusion/lectura-2.en.md).
- **All the arrows look bad to you, or all of them look good.** Take just one, accept its reasons and look for a case in the notebook. Go back to [reading 2](../../clases/03-una-conclusion-que-no-se-sigue/lectura-2.en.md) and [reading 3 of class 3](../../clases/03-una-conclusion-que-no-se-sigue/lectura-3.en.md).
- **Your repaired message says nothing.** First write down what is known from the notebook. State that plainly.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case and the questions are our own. The steps for reconstructing and judging are those of classes 2 and 3, which name their sources.
