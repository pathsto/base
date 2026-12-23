---
original: f298449051dd
---

# Writing and technical communication assessment

Five pieces to check what you learned in the stage, without a teacher. None of them requires a paid service. They follow the validation kit in the guide: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who grades |
|---|---|---|
| This README | The rule: what is measured, in what order and when it's enough. | – |
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 50 true-or-false statements, with “I don't know” as an option. Each attempt draws 20. It measures whether you recognize an idea, not whether you can write. | The site, on its own |
| [`casos.en.md`](casos.en.md) | Two new cases, each with a variant for another day. Each case brings evidence you haven't seen and five tasks, one per criterion: read the source, write the report, summarize it, describe the risk and present. At the end there's a piece of data to check your prediction. | You, with the checklist |
| [`lista.en.md`](lista.en.md) | The rubric as boxes you can observe. You tick a box only if you copy next to it your own sentence or count that shows it, and if it's correct. | You or someone else |
| [`examinador.en.md`](examinador.en.md) | **Optional.** A text to paste into the chat of your own AI assistant (a free one works too). It gives you an oral exam with a new case, asks follow-up questions and gives you feedback with quotes of yours. It doesn't decide whether you passed. | Your assistant, as a suggestion |

**The weight is on the cases and the checklist.** Writing isn't measured well with true or false: recognizing a good summary isn't the same as writing one. The exam helps you find what to review before you start writing.

All of them use the same five criteria. They come from [`tramo.json`](../tramo.json): from the goal (2 and 3), the contents (1 and 4) and the unassisted assessment (5). All five are **essential**:

1. Read the source with its conditions.
2. Write a finding that can be reproduced.
3. Summarize for whoever decides.
4. Describe the risk without exaggerating or falsely reassuring.
5. Present, predict and check.

## In what order

1. **Recall.** Take the true-or-false exam until you pass it. If a criterion is flagged for review, review those classes before going on.
2. **New case.** Solve a case from [`casos.en.md`](casos.en.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** First read only the new data and explain your prediction. Then read the rest of “To compare” and tick the [checklist](lista.en.md). A box counts only with your own sentence or count copied next to it. Then compare what you ticked with the confidence you wrote down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a new checklist.
5. **If something was left at “not yet”.** Review the classes the checklist names and try the other case, the examiner or a case someone else writes for you.

If you can, ask someone else to read your texts and tick the checklist. Whoever wrote a report tends to fill in from memory what's missing.

## When the stage counts as passed for you

All three things have to be true at the same time:

- **All five criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true-or-false exam passed**, separately: 16 points or more out of 20, with 2 or more in each criterion.
- **The challenge tests**, if the stage has challenges with automated tests. A challenge is a problem with no steps or hints, which shows whether you've mastered a unit. The plan for this stage has two and none have been published yet, so for now this condition asks nothing of you.

There is no average: a criterion at “not yet” isn't made up for by another at “outstanding” or by a good score in the exam. The examiner's feedback doesn't count for this rule, either for or against.

The 16 points, the minimum of 2 per criterion and the day's wait are design decisions by Paths To, not research results. They will be adjusted when there is data from the people who take the stage.

## What it covers and what it doesn't replace

It covers what you can show on your own: reading a short source, writing a report and a summary from new evidence, correcting sentences about risk and presenting a result.

**“Passed for you” and passing the stage in the path are two different things.** The first is the rule above: it tells you whether you're ready to move on, and you can meet it today. The second is the one described in the [challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md) (in Spanish), section 1. This kit doesn't replace it. Since none of the challenges have been published yet, nobody can pass the stage in the path yet.

Passing it in the path takes:

- **The two challenges** planned in [`tramo.json`](../tramo.json), passed.
- **The project:** the report of a finding of your own in two versions, technical and executive, published with its verification report. Two peers who have passed the stage and the person who maintains the path have to review it.
- **The live report**, without help, from evidence handed to you on the spot.
- **The oral exam**, without help, with questions from two previous stages.

Nor does it show whether another person can repeat your steps: to know that, someone has to try. Charts appear only in the exam; making one and presenting it is practiced in class 7.

## The true-or-false exam

**What it measures.** Whether you recognize a condition, an ambiguous step, a missing fact or a sentence that exaggerates when you see them in a short case. It doesn't measure whether you can write. So it isn't enough on its own to pass.

**What an attempt looks like.**

- 20 statements are drawn from the bank: 4 per criterion, in shuffled order. The criterion comes from the id (`vf-lec-…`, `vf-rep-…`, `vf-res-…`, `vf-rie-…`, `vf-exp-…`).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **16 points or more out of 20 and at least 2 points in each criterion**. For example, with all 4 statements right in four criteria and, in the fifth, 1 right and 3 at “I don't know”, you score 17. You reach the total, but that criterion is left at 1 and the attempt does not pass.
- When the attempt is closed, the site shows the score per criterion, the classes to review and the explanation of each statement you got wrong or left as “I don't know”.
- If you don't pass, review and try again with a new draw, ideally on another day. The bank has 10 statements per criterion, so in a back-to-back attempt you'll see several of them again.

**Should you guess or say “I don't know”?** A right answer adds 1, a wrong one takes away 1 and “I don't know” adds 0. Guessing adds 0 on average.

- **If you know 16 or more and at least 2 in each criterion, it pays to say “I don't know” for the rest:** you are sure to pass. Guessing can make you fail: with 18, if the 2 you are missing belong to the same criterion and you get both wrong, you score 16 but that criterion is left at 0.
- **If you are short of either of the two, you do not pass with “I don't know”.** By guessing you can pass by luck, at most half of the time. That result does not say you know the topic. “I don't know” shows you what to review before another attempt.

This is the probability of passing if you guess every statement you do not know:

| You know | Probability of passing by guessing the rest |
|---|---|
| 0 | 2 in 10,000 |
| 10 | between 4% and 5% |
| 12 | between 10% and 13% |
| 14 | between 23% and 33% |
| 16 | between 31% and 69% |
| 17 | between 50% and 88% |
| 18 | between 75% and 100% |

The lower number applies when the statements you do not know fall in as few criteria as possible. The higher one, when they are spread as evenly as possible across the five. The figures assume that each guess is right half of the time and that you make no mistakes in the ones you know. Values are rounded.

**How the bank is written.**

- 25 true and 25 false statements, 5 and 5 per criterion.
- Each one rests on a short case or a quoted sentence. None depends on a word such as “always” or “never”, and the true and false ones are similar in length, so they can't be answered by their form.
- The explanations say why and which class to review.

## Sources

- Assessing writing with texts that have a situation and a reader, and with more than one measure: Conference on College Composition and Communication (2022), [Writing Assessment: A Position Statement](https://cccc.ncte.org/cccc/resources/positions/writingassessment). It's the position of an association of writing teachers in the United States.
- Negative marking and the option not to answer: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x). Frary's abstract notes that this scoring isn't recommended for most classroom tests, and that people who know something and don't answer tend to score lower. Here it's used to tell “I don't know” from a mistake, and that's our own decision.
- Rubric, levels and feedback per criterion: see “Where it comes from” in the [checklist](lista.en.md).
- Recalling from memory and spacing the attempts (that's why the variant is done on another day): Carpenter, Pan and Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). It supports spacing the practice; it doesn't establish that it has to be one day.
- Checking with someone else: Double, McGrane and Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), with positive effects on average.
- Moving forward by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). It finds positive effects on average, and also that self-paced programs often reduce how many people finish in college classes. It doesn't prove this threshold.
- A general assistant can improve practice and make later work without help worse; one with limits reduced that effect in the study, done in math classes: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). That's why the examiner is optional and doesn't decide.
- Checking without help what was practiced with help: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 6.
