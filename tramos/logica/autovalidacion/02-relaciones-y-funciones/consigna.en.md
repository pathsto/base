---
original: 202ff6bfe65f
---

# Challenge 2 · Decide whether a relation between sets is a function

It covers classes 4 to 6 and can be solved with what you have seen up to there.

**The whole challenge uses classes to go deeper:** 4, 5 and 6. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You get two lists that do not fully agree. You decide whether together they form a function, you build one that does and you correct a general rule that someone took for granted. You validate your work with an agent or with the solutions for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** The class readings are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. There is nothing to install and no account to create.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 7 or to another stage even if you have not finished it.

## The case

Fictional case. A village museum has six pieces and four numbered display cases:

- A = {amphora, bell, compass, dagger, lantern, mirror}
- B = {1, 2, 3, 4}

Two people went around the museum separately and wrote down in which display case they saw each piece.

- **Abril’s list:** the amphora in 2, the compass in 1, the bell in 2 and the dagger in 4.
- **Tomás’s list:** the bell in 2, the dagger in 3 and the mirror in 1.

Nobody wrote down the lantern. Call **D** the set of pieces that Abril wrote down and **f** the set of the pairs (piece, display case) on that list. Call **E** the set of pieces that Tomás wrote down and **g** the set of the pairs on that one. The museum’s list is **R = f ∪ g**.

Tomás left this note, for any museum: “If f is a function from D to B and g is a function from E to B, then f ∪ g is a function from D ∪ E to B”.

## What you have to do

1. **The museum’s list.** Write D, E and R by listing their elements, and say how many pairs R has. Decide whether f is a function from D to B, whether g is a function from E to B and whether R is a function from A to B. When one is not, name all the pieces that prevent it and which condition fails for each.
2. **The part that works.** Find the largest set H of pieces such that the pairs of R that start in H form a function from H to B. Explain why no other piece can be added to it. Decide whether that function is injective and whether it is surjective, with the preimages that decide it.
3. **The repair.** One change is taking a pair out of R or adding one to it. Turn R into a function from A to B that is also surjective, with the fewest changes. Explain why fewer are not enough. Say too whether any function from A to B can be injective.
4. **The note.** Show that Tomás’s note is false. Correct it by adding a condition about D and E, or about the pieces that are in both, and prove the corrected note for any sets and functions, not only for this museum. The condition cannot repeat the conclusion or force f and g to be the same function.

## What you have to achieve

1. **The relation is decided.** The sets and the pairs are those of the case, and all the pieces that prevent R from being a function are there, each with the condition that fails (point 1).
2. **The function is well built.** H is the largest possible, the repair does what is asked with the fewest changes, and each claim names the piece, the display case or the preimage that decides it (points 2 and 3).
3. **The corrected note is proved.** There is a counterexample to the original, a condition that repairs it and a general proof of existence and uniqueness (point 4).

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your answers to the four points, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with the part of your work that shows it. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste the whole work again.

If you wrote on paper, type it out as text. You do not need the symbols: you can write “is in”, “union”, “intersection”, and the pairs like this: (dagger, 4).

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, misread what you wrote or approve too much. Do not believe it without looking:

- **A pair or a piece:** look for it in the lists of the case. If the pair is not there, the agent made it up.
- **A condition:** apply the definition to the piece it names. Is it in some pair? Is it in two with different display cases?
- **An “achieved” for the proof:** ask it which of your lines uses the condition you added. If it cannot find one, the proof is not complete yet.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it changes the case, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the pairs, the decisions, a proof and the most common mistakes. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and, for each one, you have checked the evidence that shows it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know whether a piece written down twice breaks the function.** Write the pairs as a set and see whether there is one left or two. Go back to [reading 1 of class 4](../../clases/04-conjuntos/lectura-1.en.md).
- **You hesitate between the two conditions.** Draw the table with one row per piece and go through the rows. Go back to [reading 1 of class 6](../../clases/06-funciones/lectura-1.en.md).
- **You mix up injective and function.** One looks at the columns and the other at the rows. Go back to [reading 2 of class 6](../../clases/06-funciones/lectura-2.en.md).
- **You do not know how to start the proof.** Take any element of D ∪ E and ask yourself where its pair comes from. Then suppose it has two pairs and split into cases according to which list each one comes from.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only part 1.

> **Source:** the case and the questions are our own. It uses the definitions of classes 4 to 6.
