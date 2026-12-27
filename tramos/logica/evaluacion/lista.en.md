---
original: 17345a9b1eeb
---

# Checklist for Logic and discrete mathematics

It is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.en.md), a practice with a new case or the [examiner](examinador.en.md), an optional practice oral with your own assistant that does not decide whether you passed:

- **On your own:** from what you wrote.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the line or calculation of yours that proves it**. A box without a line does not count. Things said in general, without using the case, do not count either.
3. If your proof is different from the one in “To compare”, look in yours for the step marked **Must be there**, or for the complete argument that replaces it. It is valid if it reaches everything that was asked, each line follows from the previous ones, from a definition or from the data in the case, and none assumes what you wanted to prove.
4. After ticking, compare with your confidence: where did you think you knew more than you showed?

Nothing is added for style, length or number of symbols.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well. In criteria 1 to 4 it has to come from you, without being asked; in criterion 5 the case asks for it and your answer counts. If any “Achieved” box is missing, it is **not yet**.

**All five criteria are essential.** For the stage to count as passed for you, all five must be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true-or-false exam, is in the [assessment rule](README.en.md). There is no mark and no average: a criterion at “not yet” is not made up for by another at “outstanding”.

**The project is separate.** You validate it yourself with [this prompt or its short checklist](validar-proyecto.en.md), and you decide. The challenges are for practice: they don't hold back this rule.

## 1. Prove or disprove a rule · essential

Achieved:

- [ ] I wrote the rule in symbols, or used the formula given, and said what each letter means in the case. <!-- c01 -->
- [ ] I wrote exactly what has to happen for the rule to fail. <!-- c02 -->
- [ ] I decided and backed it up: if it fails, with a row or a concrete example and the value of each part; if it holds, with an argument that covers all the cases. <!-- c03 -->

Outstanding:

- [ ] Without being asked, I decided a nearby claim (the converse, or the same rule without a hypothesis or with another connective) and gave the reason. <!-- c04 -->

## 2. Decide about relations and functions · essential

Achieved:

- [ ] I wrote what the definition of the property I used asks for (for example, transitive, injective or surjective), applied to the case. <!-- c05 -->
- [ ] For what I rejected, I gave the concrete elements or pairs and checked that my example meets all the hypotheses. <!-- c06 -->
- [ ] For what I accepted, I started from arbitrary elements and marked in which line I use each hypothesis. <!-- c07 -->

Outstanding:

- [ ] Without being asked, I said which hypothesis can't be dropped and showed what fails without it. <!-- c08 -->

## 3. Prove it for every n · essential

Achieved:

- [ ] I wrote what the property claims for an arbitrary n and what has to be reached. <!-- c09 -->
- [ ] I checked all the starting cases my proof needs, or all the classes of remainders if I went that way. <!-- c10 -->
- [ ] I did the step for an arbitrary k and marked the line in which I use the hypothesis, or gave another argument that covers every n. <!-- c11 -->

Outstanding:

- [ ] Without being asked, I gave a second proof, or changed a number in the question and showed whether the claim still holds. <!-- c12 -->

## 4. Justify what can be reached in a graph · essential

Achieved:

- [ ] I showed a path with its edges in the right direction and gave its length. <!-- c13 -->
- [ ] I decided the claim with an argument that covers all the walks or all the pairs it talks about, not with a list of attempts. <!-- c14 -->
- [ ] I named the edges I checked to support that argument. <!-- c15 -->

Outstanding:

- [ ] Without being asked, I said which edge, added or removed, would change my answer, and why. <!-- c16 -->

## 5. Defend a search and predict a change · essential

Achieved:

- [ ] I decided whether the program does what is claimed and defended it with a trace that shows where it fails or with an argument that covers any graph. <!-- c17 -->
- [ ] I wrote the prediction for the change, with my reason, **before** seeing the new data. <!-- c18 -->
- [ ] With the data, I said whether I was right and explained the difference or the match. <!-- c19 -->

Outstanding:

- [ ] I said what the data does not show: why one run is not enough to claim it for any graph. <!-- c20 -->

## What to review if a criterion is “not yet”

| Criterion | Classes in the stage |
|---|---|
| 1. Prove or disprove a rule | 1 · Propositions and connectives; 2 · Implications and counterexamples; 3 · Predicates and quantifiers |
| 2. Relations and functions | 4 · Sets of elements; 5 · Relations between pairs; 6 · When a relation is a function |
| 3. For every n | 7 · The inductive step; 8 · Strong induction; 9 · Remainders and congruences; 10 · Modular arithmetic |
| 4. What can be reached in a graph | 11 · From the test domain to the graph; 12 · What counts as a path; 13 · Reachability and cycles |
| 5. Search and prediction | 13 · Reachability and cycles; 14 · How much work the search does; 15 · Why the search works |

Class 16 · Integrative review mixes all five: use it to practise again before another case.

## Where it comes from

- Criteria 1 and 3 come from the first “understand” objective in [the stage plan](../tramo.json) (disproving an implication with a counterexample and what a proof by induction requires). Criterion 4 comes from the second (justifying that a sequence of nodes forms a path). Criterion 5 comes from what is built in the stage and from the assessment without help (explain a decision, predict the effect of a change and check it). Criterion 2 comes from the contents: sets, relations and functions.
- The three levels and the rule of grading only what was demonstrated are those of the challenge rubrics ([the Paths To challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the line that proves each box and writing down your confidence before comparing answers a risk: a checklist of your own without evidence can give false confidence. It is the rule of the validation kit in that same guide, section 10.
- Saying what was missing and what to review is a design decision. Hattie and Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487), show that the effect of feedback depends on its type and on how it is given.
