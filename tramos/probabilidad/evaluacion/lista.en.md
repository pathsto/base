---
original: c623028de914
---

# Checklist for Probability and statistics

It is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.en.md), a practice with a new case or the [examiner](examinador.en.md), an optional practice oral with your own assistant that does not decide whether you passed:

- **On your own:** from what you wrote.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or calculation of yours that proves it**. Things said in general, without using the case's numbers, do not count.
3. **If the calculation is wrong, the box is not ticked**, even if the sentence sounds good. A different rounding or a one-point difference is not an error.
4. **Another calculation, another assumption or another decision is also valid** if it meets what the box asks for and has what “To compare” marks as **Must be there**.
5. What counts is what you wrote before reading “To compare”. The only exception is what you write about the new data, if you did it before reading the rest.
6. After ticking, compare with your confidence: where did you think you knew more than you showed?

Nothing is added for style, length or using formulas.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it is **not yet**.

**All five criteria are essential.** For the stage to count as passed for you, all five must be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true-or-false exam, is in the [assessment rule](README.en.md). There is no mark and no average: a criterion at “not yet” is not made up for by another at “outstanding”.

**The project is separate.** You validate it yourself with [this prompt or its short checklist](validar-proyecto.en.md), and you decide. The challenges are for practice: they don't hold back this rule.

## 1. Compute a probability and say what it assumes · essential

Achieved:

- [ ] I built the alert table with its four cells, starting from how many cases there are, and each row and each column adds up to its total. <!-- c01 -->
- [ ] I computed the percentage the question asks for by dividing by the right group, and said which group that is. <!-- c02 -->
- [ ] I replied to the sentence in the case with that number and said which part holds and which part is wrong, if any. <!-- c03 -->
- [ ] I wrote down something the calculation assumes about the place or the time where it will be used. <!-- c04 -->

Outstanding:

- [ ] I computed another percentage from the same table and said which other question it answers. <!-- c05 -->

## 2. Choose a threshold and defend it · essential

Achieved:

- [ ] For each threshold, I counted the false alerts and the cases with no alert there would be where it will be used. <!-- c06 -->
- [ ] I worked out the cost of each threshold with both errors and chose the one that costs least. <!-- c07 -->
- [ ] I replied to the sentence in the case with a number from my table. <!-- c08 -->
- [ ] I said which figure would have to change, and in which direction, for me to choose another. <!-- c09 -->

Outstanding:

- [ ] I also compared with not using the alert or with checking everything, with the calculation. <!-- c10 -->

## 3. Read an interval · essential

Achieved:

- [ ] I wrote between which values it lies, with what confidence and what it is about: the whole group or a difference, not just the cases drawn. <!-- c11 -->
- [ ] I said where the number that mattered beforehand falls and, if it is a difference, also where 0 falls. <!-- c12 -->
- [ ] I replied to the sentence in the case: what can be decided with that interval and what can't. <!-- c13 -->

Outstanding:

- [ ] I said something the interval doesn't tell, such as whom or which situation the sample leaves out, or explained that the 95% describes the method. <!-- c14 -->

## 4. Separate what a report supports from what it doesn't · essential

Achieved:

- [ ] I copied one conclusion the data support, with the figure or the calculation that shows it. <!-- c15 -->
- [ ] I copied one that isn't supported and showed why with a figure from the case, not with a suspicion. <!-- c16 -->
- [ ] I rewrote that conclusion in a form the data support. <!-- c17 -->
- [ ] I said which comparison, random draw or count would be needed to find out whether it is true. <!-- c18 -->

Outstanding:

- [ ] I said which result of that test would make me accept the conclusion I rejected. <!-- c19 -->

## 5. Predict a change and check it · essential

Achieved:

- [ ] I wrote the prediction **before** calculating, with the direction, an approximate size and the reason. <!-- c20 -->
- [ ] I then did the calculation, or said between which values I expected the new interval, and compared it with my prediction. <!-- c21 -->
- [ ] With the new data, before reading the rest, I said whether it fits and explained where the difference or the match comes from. <!-- c22 -->

Outstanding:

- [ ] I said what had to stay put with that change, or what the new data doesn't show. <!-- c23 -->

A wrong prediction does not lower the criterion if your explanation finds what you had left out.

## What to review if a criterion is “not yet”

| Criterion | Classes in the stage |
|---|---|
| 1. Compute a probability | 5 · From the base rate to the alarm; 12 · How much an estimate changes; 13 · An interval for a proportion. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 1 · What a 30% means; 2 · Counting every case; 3 · When a fact changes the probability; 4 · At least one; 6 · A second test |
| 2. Choose a threshold | 8 · Where to set the threshold. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 7 · How much you expect to gain or lose |
| 3. Read an interval | 12 · How much an estimate changes; 13 · An interval for a proportion; 15 · How big the difference is |
| 4. What a report supports | 5 · From the base rate to the alarm; 12 · How much an estimate changes; 13 · An interval for a proportion; 15 · How big the difference is. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 11 · Who the sample represents; 14 · Could it have been chance?; 16 · Many comparisons; 17 · They move together: does one cause the other? |
| 5. Predict a change | 5 · From the base rate to the alarm; 12 · How much an estimate changes. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 9 · Look at the data before summarizing; 10 · How much a repeated result varies |

**To start with what was missing:**

- The table: class 5.
- Which group to divide by, in the report too: class 5. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 3.
- What the calculation assumes: class 5. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 1 and 4.
- Carrying the errors from the test over to the place of use: class 8.
- The interval for one group: class 13. For a difference: class 15.
- Two groups that were already different: class 15. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 17, which also has someone picked for being the best, and 16, the best out of many.
- Predicting with another base rate: class 5. With another sample: class 12.

<!-- con-niveles To go deeper: class--><!-- sin-niveles -->Class<!-- /sin-niveles --> 18 · Integrative review mixes all five criteria: use it to practice again before another case.

## Where it comes from

- The criteria come from [the stage plan](../tramo.json). Criteria 1, 2, 3 and 4 are the four things the written exam in the assessment without help asks for: build an alert table, choose a threshold and defend it, read an interval and point out a conclusion the data do not support. Criterion 5 is what the oral exam asks for: predict the effect of another base rate or another sample and check it.
- Saying what the calculation assumes and how much uncertainty remains comes from the stage's objective. Also having to copy a conclusion that is supported is our own decision: rejecting everything is an error too.
- The three levels and the rule of grading only what was demonstrated are those of the challenge rubrics ([the Paths To challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing answers a risk: a checklist of your own without evidence can give false confidence. It is the rule of the validation kit in that same guide, section 10.
- Saying what was missing and what to review is a design decision. Hattie and Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487), show that the effect of feedback depends on its type and on how it is given.
