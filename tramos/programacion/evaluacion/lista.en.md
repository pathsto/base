---
original: ff1aa105b249
---

# Checklist for Problem solving and programming

It is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.en.md), a practice with a new problem or the [examiner](examinador.en.md), an optional practice oral with your own assistant that does not decide whether you passed:

- **On your own:** from what you wrote.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence, row or calculation of yours that proves it**. Things said in general, without using the case, do not count.
3. **If the calculation, the trace or the fact is wrong, the box is not ticked**, even if the sentence is there. Compare the results with the ones in “To compare”.
4. **Another plan, another counterexample, another function or another reason is valid too.** It doesn't matter if they don't look like the ones in “To compare”. They have to do what the box asks for and have what it says there under “Must be there”.
5. What counts is what you wrote before reading “To compare”. If you fixed it afterwards, it isn't valid for this attempt. There are two exceptions: what you write with the new data, if you did it before reading the rest, and the results of testing your function, unchanged, with the table of tests.
6. After ticking, compare with your confidence: where did you think you knew more than you showed?

Nothing is added for style, for length or for writing a shorter function. A sign forgotten on paper doesn't cost you a box if it is clear what each line does.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it is **not yet**.

**All five criteria are essential.** For the stage to count as passed for you, all five must be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true-or-false exam, is in the [assessment rule](README.en.md). There is no mark and no average: a criterion at “not yet” is not made up for by another at “outstanding”.

<!-- con-niveles
**If you are doing only the essential classes, use case A and its variant, A2.** B and B2 also ask for classes for going deeper: they are for the full version. If something is left at “not yet”, don't go on to B: review, and ask your assistant for a new case and its variant on classes 10 to 13, with the same five criteria. Or wait a few weeks and solve A and A2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.
-->

**The project is separate.** You validate it yourself with [this prompt or its short checklist](validar-proyecto.en.md), and you decide. The challenges are for practice: they don't hold back this rule.

## 1. Understand the problem and plan · essential

Achieved:

- [ ] I worked out by hand the answer for the given input, with the calculation in view, and it is what the rule asks for. <!-- c01 -->
- [ ] I also solved the case's boundary input and said why it gives that. <!-- c02 -->
- [ ] I wrote a plan in steps, without code, that says what is remembered or marked, and following it leads to both results. <!-- c03 -->

Outstanding:

- [ ] I named a fact in the request that isn't needed and said why the answer is the same without it. <!-- c04 -->

## 2. Trace someone else's code and predict the output · essential

Achieved:

- [ ] I wrote at least one row per round, without skipping any, with the value of each variable when it finishes, and all the values are correct. <!-- c05 -->
- [ ] I said what it returns, and it is what comes out of the last row. <!-- c06 -->
- [ ] I worked out separately what the rule asks for and said whether it matches. <!-- c07 -->

Outstanding:

- [ ] I explained what it is about that input that keeps the function's error from showing. <!-- c08 -->

## 3. Find the shortest counterexample · essential

Achieved:

- [ ] I gave an allowed input for which the function fails, with the expected result according to the rule and what it returns. Both calculations are right and they give different results. <!-- c09 -->
- [ ] It has the smallest possible size: the one in “To compare” or, in another problem, one for which no smaller size fails. <!-- c10 -->
- [ ] I explained why it doesn't fail for any shorter input, with a reason that covers all the smaller sizes. <!-- c11 -->

Outstanding:

- [ ] I said what all the failing inputs of that size have in common, not only mine. <!-- c12 -->

## 4. Write or fix a short function · essential

Achieved:

- [ ] I wrote the whole function. Just as I wrote it, it gives the expected result in all the tests in the case's table, and I didn't find an allowed input for which it fails. <!-- c13 -->
- [ ] I traced it by hand with my counterexample, with the calculations in view, and now it gives the expected result. <!-- c14 -->
- [ ] I traced it with two other inputs, one of them a boundary, with the expected result written beforehand, and it matches. <!-- c15 -->

Outstanding:

- [ ] I showed a fix that looks good and fails, with an input that proves it. <!-- c16 -->

## 5. Defend why it works and predict a change · essential

Achieved:

- [ ] I defended the function with a reason that holds for any allowed input: what is true at the start, why each round preserves it and what it says at the end, or another argument that covers all the cases. <!-- c17 -->
- [ ] I wrote the prediction for the change, with a specific result and my reason, **before** seeing the new data. <!-- c18 -->
- [ ] With the data, before reading the rest, I said whether I was right and explained, following the rounds, where that result comes from. <!-- c19 -->

Outstanding:

- [ ] I said what that run doesn't show: which more general claim is still unproved. <!-- c20 -->

A wrong prediction doesn't lower the criterion if the explanation afterwards finds where it parted from what happens.

## What to review if a criterion is “not yet”

| Criterion | Classes in the stage |
|---|---|
| 1. Understand and plan | 10 · Tracing variables; 12 · Loops and counters; 13 · Breaking problems into functions. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 1 · Four steps for an unfamiliar problem; 2 · Breaking a problem down; 3 · Which data matter; 5 · A robot that follows instructions literally; 6 · Choosing and repeating |
| 2. Trace someone else's code | 10 · Tracing variables; 12 · Loops and counters; 13 · Breaking problems into functions. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 8 · A machine made of mailboxes; 9 · Which instruction comes next |
| 3. The shortest counterexample | 11 · Conditions as propositions; 12 · Loops and counters. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 4 · How far the answer holds; 14 · Tests that seek counterexamples |
| 4. Write or fix | 11 · Conditions as propositions; 12 · Loops and counters; 13 · Breaking problems into functions. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15 · Debugging with hypotheses |
| 5. Defend and predict | 12 · Loops and counters. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 4 · How far the answer holds; 7 · Searching and sorting cards; 16 · Integrative review: a new problem |

<!-- con-niveles To go deeper: class--><!-- sin-niveles -->Class<!-- /sin-niveles --> 16 mixes all five: use it to practise again before another case.

## Where it comes from

- Criteria 1, 2 and 4 come from the assessment without help in [the stage plan](../tramo.json): explain the plan, trace someone else's code by hand and write a variant. Criterion 5 comes from what the oral asks for: justify a decision and predict the effect of a change before checking it. Criterion 3 comes from the second “understand” objective: use a prediction and a boundary case to locate a bug and check the fix.
- The three levels and the rule of grading only what was demonstrated are those of the challenge rubrics ([the Paths To challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), in Spanish, section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing answers a risk: a checklist of your own without evidence can give false confidence. It is the rule of the validation kit in that same guide, section 10.
- Having to show the trace and the reason, as well as a function that passes the tests, is our own decision. It fits what a review of tools that grade programs automatically found: their feedback is often limited to whether the tests passed and how the output differs. Messer and colleagues (2024), [Automated Grading and Feedback Tools for Programming Education](https://doi.org/10.1145/3636515).
- Saying what was missing and what to review, instead of giving only a mark, follows Hattie and Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487): the type of feedback and the way it is given change its effect.
