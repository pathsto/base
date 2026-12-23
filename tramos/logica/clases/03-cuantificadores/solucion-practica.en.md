---
original: b62cd0f7857f
---
# Go back to your first prediction

## Animals at the zoo

| Sentence | Formula |
|---|---|
| 3 | ∃x (R(x) ∧ Z(x)) |
| 4 | ∀x (A(x) → R(x)) |
| 5 | ∀x (Z(x) → (M(x) ∨ A(x))) |
| 6 | ∃x (R(x) ∧ ¬A(x)) |
| 7 | ∃x R(x) → R(a) |
| 8 | ∀x (A(x) → R(x)) |

The negations:

- Of 4: ∃x (A(x) ∧ ¬R(x)), “some alligator is not a reptile.”
- Of 5: ∃x (Z(x) ∧ ¬M(x) ∧ ¬A(x)), “some animal at the zoo is neither a monkey nor an alligator.” What’s negated is a disjunction, so both parts fail.
- Of 6: ∀x (R(x) → A(x)), “every reptile is an alligator.” The negation of R(x) ∧ ¬A(x) is the arrow whose only failure it describes.

In 7, the conclusion is about Amos, who has a name, so “any” can be read as “at least one,” and the existential is only the antecedent. In 8, “any animal” is about every animal, and “it” refers back to that animal. The variable has to reach the consequent, and the quantifier covers the arrow. Read that way, 8 says the same as 4.

## Three people, six sentences

| Person | G(x) | H(x) | M(x) |
|---|---|---|---|
| Lemmy | T | F | T |
| Courtney | T | T | F |
| Eddy | T | F | T |

| Sentence | Value | What decides it |
|---|---|---|
| 6 | T | Courtney is a witness |
| 7 | F | Lemmy is a counterexample |
| 8 | T | Courtney is a witness |
| 9 | T | Courtney is a witness |
| 11 | T | I checked all three: each has H or M |
| 14 | F | All three have G, so ∃x ¬G(x) is false |

The negations:

- Of 7: ∃x ¬H(x). It gives T, with Lemmy as a witness.
- Of 11: ∃x (¬H(x) ∧ ¬M(x)). It gives F: I checked all three and none lacks both.
- Of 14: ∀x ¬G(x) ∨ ∀x G(x). What’s negated is a conjunction, so it’s enough for one part to fail. It gives T because ∀x G(x) is true.

The fourth person has to lack both H and M. They’re the counterexample to 11 and the witness for its negation. Sentence 14 depends on G. If the fourth person doesn’t have G, 14 becomes T. If they do, it stays F. Sentences 6, 7, 8 and 9 keep their value.

## A small domain that tells them apart

| Pair | Domain | Predicates | Values |
|---|---|---|---|
| 1 | {0} | P and Q are true of nothing | The first T, the second F |
| 2 | {0} | P is true of nothing | The first F, the second T |
| 3 | {0} | P and Q are true of nothing | The first T, the second F |
| D.1 | {0} | A and B are true of nothing | The premise T, the conclusion F |

In pair 2 it doesn’t matter what you do with Q. The book makes Q true of 0 in pairs 2 and 3, and that works too. In all four interpretations the antecedent’s predicate is empty. That way the universal with an arrow holds without any object having to satisfy anything, and the existential with an arrow holds thanks to an object left outside the antecedent. In these four cases a single object is enough.

## A verdict on the account policy

I accept only draft (iv). The policy is ∀x ((A(x) ∧ ¬B(x)) → S(x)). For each account, that arrow fails only with an admin account that is active and without two-factor authentication. The arrow in (iv) fails in the same case: without two-factor authentication, admin and not deactivated. Both rule out the same possibility, like the two hypotheses about ravens in the video.

| Account | A(x) ∧ ¬B(x) | Policy | (i) | (iv) |
|---|---|---|---|---|
| ana | T | T | T | T |
| bruno | F | T | F | T |
| ceci | F | T | T | T |
| dario | F | T | T | T |
| eli | T | T | T | T |
| gael | F | T | T | T |

- **(i)** leaves out deactivation. It’s false because of bruno, an admin account without two-factor authentication that has been deactivated. The policy is met, so (i) doesn’t express it.
- **(ii)** says that every account is an active admin account with two-factor authentication. ceci already disproves it, and ceci has nothing to do with the policy.
- **(iii)** is true thanks to ceci, which is left outside the antecedent. It would still be true even if ana and eli lost two-factor authentication.

The policy is met. I checked all six accounts: only ana and eli are active admin accounts, and both use two-factor authentication. To maintain that it isn’t met, you’d have to prove its negation, ∃x (A(x) ∧ ¬B(x) ∧ ¬S(x)), “there is an active admin account without two-factor authentication.” That claim is false in the table.

If every admin account is deactivated, the antecedent becomes empty and the policy is met without anyone using two-factor authentication. That shows that meeting it doesn’t guarantee that anyone administers with two-factor authentication. If that’s what you want, you have to add an existential, for example ∃x (A(x) ∧ ¬B(x) ∧ S(x)).

For it to stop being met, changing one cell is enough. You can reactivate bruno, leave ana or eli without two-factor authentication, or make ceci an admin account.

> **Source of the worked solution.** Our own solution to the adaptations of P. D. Magnus, Tim Button, Robert Trueman and Richard Zach, [forall x: Calgary, Chapter 24](https://forallx.openlogicproject.org/html/Ch24.html), [Chapter 31](https://forallx.openlogicproject.org/html/Ch31.html) and [Chapter 33](https://forallx.openlogicproject.org/html/Ch33.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It was checked against the book’s solutions, except for the D.1 interpretation, which the book doesn’t solve. Tables by object, negations and the verdict on the fictional case were added.
