---
original: eb14aca8fc2e
---

Part 1 has checks. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

## 1. Checks

- |D| = 4, |E| = 3 and |R| = 6. If you counted 7 pairs, one is repeated.
- There are two pieces that prevent R from being a function, and each one breaks a different condition.
- H has 4 pieces.
- The repair takes 2 changes.

If something does not match, go back to the lists before going on.

## 2. The museum’s list

- D = {amphora, bell, compass, dagger} and E = {bell, dagger, mirror}
- R = {(amphora, 2), (compass, 1), (bell, 2), (dagger, 4), (dagger, 3), (mirror, 1)}

R has 4 + 3 − 1 = 6 pairs: (bell, 2) is in both lists and counts once.

**f is a function from D to B and g is a function from E to B.** Each piece of D appears only once in Abril’s list, and each piece of E only once in Tomás’s.

**R is not a function from A to B.** Two pieces prevent it:

- **dagger:** uniqueness fails, because it is in (dagger, 4) and in (dagger, 3).
- **lantern:** existence fails, because it is not in any pair.

The bell does not prevent it: both lists say the same. Nor does the fact that the amphora and the bell share display case 2.

**Objective 1 is “achieved”** if your sets and pairs are these, you decided that f and g are functions, and you named the dagger and the lantern, each with its condition, and no other.

## 3. The part that works and the repair

**H = {amphora, bell, compass, mirror}.** Each one has a single display case. If the dagger is added, uniqueness fails. If the lantern is added, existence fails. No others can be added, because A has no more.

| Display case | Preimage |
|---|---|
| 1 | {compass, mirror} |
| 2 | {amphora, bell} |
| 3 | ∅ |
| 4 | ∅ |

It is not injective: the compass and the mirror share 1 (or the amphora and the bell, 2). It is not surjective: no piece goes to 3, and none to 4.

**The repair takes two changes.** There are two ways:

- take out (dagger, 3) and add (lantern, 3);
- take out (dagger, 4) and add (lantern, 4).

In both, the dagger and the lantern end up in display cases 3 and 4, one in each, and the other four pieces cover 1 and 2.

**One is not enough.** A dagger pair has to come out for uniqueness and a lantern pair has to go in for existence. They are two different pieces, and one change touches only one.

**No function from A to B is injective.** There are 6 pieces and 4 display cases: some display case gets two or more.

**Objective 2 is “achieved”** if your H is this one, your repair is one of the two, you explained why a single change is not enough and each answer names the piece or the display case that decides it. Taking out a dagger pair and putting the lantern in display case 1 or 2 gives a function, but not a surjective one.

## 4. The note

**It is false.** This museum refutes it: f and g are functions, and f ∪ g is not a function from D ∪ E to B, because the dagger has two display cases. The lantern does not work as a counterexample, because it is not in D ∪ E.

**A corrected note:** “If f is a function from D to B, g is a function from E to B and **f(x) = g(x) for all x in D ∩ E**, then f ∪ g is a function from D ∪ E to B”.

**Proof.** Let x be any element of D ∪ E.

- **Existence.** If x is in D, the pair (x, f(x)) is in f, because f is a function from D to B. If not, x is in E and the pair (x, g(x)) is in g. In both cases, x is in a pair of f ∪ g.
- **Uniqueness.** Suppose (x, y) and (x, z) are in f ∪ g. We have to see that y = z.
  - If both are in f, y = z because f is a function.
  - If both are in g, y = z because g is a function.
  - If one is in f and the other in g, x is in D and in E. Then one display case is f(x) and the other is g(x). By the condition, f(x) = g(x), so y = z.

**Another condition that works:** D ∩ E = ∅. The proof is the same, and the last case cannot happen: x would have to be in both sets. It is more demanding than the previous one, because it forbids both people from writing down the same piece.

**If yours is another one,** it has to be enough and keep within the two limits in point 4:

- **It does not repeat the conclusion.** “That f ∪ g meets uniqueness” is not valid.
- **It does not force f and g to be the same function.** “That D = E and f(x) = g(x) for all x in D” is not valid.

To see whether it is enough, use it in the case of one pair in f and the other in g: your condition has to give you that y = z, or that this case cannot happen.

**Objective 3 is “achieved”** if you have all three things: a counterexample, a condition that repairs the note and keeps within the two limits, and a proof for any x, with both parts and with the line where you use the condition.

| Common mistake | What is missing |
|---|---|
| Checking the corrected note only in this museum | An example does not prove something that holds for all of them |
| Proving uniqueness and not existence | You still have to say where the pair of each x comes from |
| Saying “f and g are functions, so each x has a single image” | The case of one pair in f and another in g is missing, which is where the note failed |
| Asking for no display case to be repeated | That is about being injective. The dagger would still have two display cases |

## 5. What to do next

- **All three objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If you use an assistant and it tells you something else,** ask it for the piece and its pairs and look for them in the lists. If it is about the proof, ask it for the line and the missing case, and compare it with part 4.

**To go further, if you like:** the first condition is the weakest possible. If f ∪ g is a function and x is in D ∩ E, then (x, f(x)) and (x, g(x)) are in f ∪ g, and uniqueness forces f(x) = g(x).

> **Source:** the case, the tables and the proof are our own.
