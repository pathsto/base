---
original: d04a4abf879d
---

Part 1 has checks. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

## 1. Checks

- **The rule.** With S = F, your formula for the rule has to give T in all four rows: if the boat does not sail, nothing was broken. With S = T, it has to give T in only one row.
- **The negation.** Calculate the report and your negation in these three logs. In each one they have to give opposite values.

| Log | Trips | The report is |
|---|---|---|
| I | one: N = T, C = T, J = F | F |
| II | three: the first with N = T, C = T, J = T; the second with N = F, C = T, J = F; the third with N = F, C = F, J = T | F |
| III | one: N = T, C = F, J = F | T |

If one does not match, fix it before going on.

## 2. The notes

- Rule: S → (P ∧ ¬R)
- Note 1: (¬P ∨ R) → ¬S
- Note 2: ¬R → (S → P)

| S | P | R | Rule | Note 1 | Note 2 |
|---|---|---|---|---|---|
| T | T | T | F | F | **T** |
| T | T | F | T | T | T |
| T | F | T | F | F | **T** |
| T | F | F | F | F | F |
| F | T | T | T | T | T |
| F | T | F | T | T | T |
| F | F | T | T | T | T |
| F | F | F | T | T | T |

**Note 1 says the same as the rule.** They match in all eight rows. Without a table: the rule fails only if the boat sails and, besides, the pilot is missing or there is a red flag. Note 1 fails only if the pilot is missing or there is a red flag and, besides, the boat sails. It is the same situation.

**Note 2 does not say the same.** It differs in two rows, TTT and TFT: the boat sails with a red flag. The rule is F and note 2 is T, because the note only asks for something when there is no flag.

**Objective 1 is “achieved”** if your three formulas give these columns, you made the same decisions, you covered all eight rows for note 1 and you named the two rows for note 2. Your formulas may be written in another way: what counts is the columns.

## 3. The negation

- Report: ∃x N(x) → ∀x (C(x) → J(x))
- Negation: ∃x N(x) ∧ ∃x (C(x) ∧ ¬J(x))
- In words: “Some trip was at night and some trip with passengers, that same one or another, did not have life jackets for everyone”.

What is in charge in the report is the arrow. An arrow fails when the antecedent is T and the consequent is F. The antecedent stays as it is. The consequent is a universal, and it fails if there is a trip with passengers and without life jackets for everyone.

**Objective 2 is “achieved”** if yours gives the opposite of the report in any log, has no ¬ in front of a quantifier or a parenthesis, and the words make it clear that the two trips may be different. Using x and y instead of x twice is the same.

**If yours is written in another way,** it has to be T exactly when both things happen: there is a trip at night and there is one with passengers and without life jackets for everyone, that same one or another. Look for a log where that happens and yours is F, or where it does not happen and yours is T. If you find one, the objective is “not yet”.

| Common mistake | Why it is not the negation |
|---|---|
| ∃x N(x) → ∃x (C(x) ∧ ¬J(x)) | With a single trip, by day, this sentence and the report are both T |
| ∃x N(x) ∧ ∀x (C(x) → ¬J(x)) | It asks for all the trips with passengers to fail. With one at night, with passengers and life jackets, and another just like it without life jackets, this sentence and the report are both F |
| ∀x ¬N(x) ∧ … | It negates the antecedent. For an arrow to fail, the antecedent has to be T |

## 4. The logs

**The weekly log.** The report is T. No trip was at night: N is F in all four, so the antecedent is F and the arrow is T. The consequent is F, because of trip 2, but that does not change the result. The negation is F, because there is no night trip.

**One cell.** N has to change to T in one trip, any of the four. That trip makes the antecedent true, and trip 2 makes the consequent false. No change in C or in J works: without a night trip, the report is still T.

**The proposal.** It is ∃x (N(x) ∧ C(x) ∧ ¬J(x)) and it does not say the same as the negation. It asks for a single trip to meet all the conditions. Two trips are enough to see it:

| Trip | N(x) | C(x) | J(x) |
|---|---|---|---|
| a | T | F | T |
| b | F | T | F |

The negation is T: a was at night and b carried passengers without life jackets for everyone. The proposal is F: no trip meets all three conditions. Any two-trip log works if one trip is at night and is not “passengers without life jackets”, and the other is by day and is.

**One trip cannot work.** Both sentences are then about the same trip, and both ask the same of it: at night, with passengers and without life jackets for everyone.

**Objective 3 is “achieved”** if your values are these, you named the trips that decide them and your log in point 5 has two trips, with both values calculated and the reason why a single one is not enough.

## 5. What to do next

- **All three objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If you use an assistant and it tells you something else,** ask it for a specific row or log and calculate it with the formulas on this page. If your calculation does not give what it said, the assistant was wrong.

> **Source:** the case, the tables and the logs are our own.
