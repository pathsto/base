---
original: 4939c02d2230
---

# Writing and technical communication assessment

Six pieces to check what you learned in the stage, without a teacher. None of them requires a paid service. They follow the validation kit in the guide: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who grades |
|---|---|---|
| This README | The rule: what is measured, in what order and when it's enough. | – |
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 54 true-or-false statements, with “I don't know” as an option. Each attempt draws 20. It measures whether you recognize an idea, not whether you can write. | The site, on its own |
| [`casos.en.md`](casos.en.md) | Two new cases, each with a variant for another day. Each case brings evidence you haven't seen and five tasks, one per criterion: read the source, write the report, summarize it, describe the risk and present. At the end there's a piece of data to check your prediction. | You, with the checklist |
| [`lista.en.md`](lista.en.md) | The rubric as boxes you can observe. You tick a box only if you copy next to it your own sentence or count that shows it, and if it's correct. | You |
| [`examinador.en.md`](examinador.en.md) | **Optional.** A text to paste into the chat of your own AI assistant (it is written so that a free one is enough). We haven't tested it in any assistant yet: it may skip a rule or get something wrong. It gives you an oral exam with a new case, asks follow-up questions and gives you feedback with quotes of yours. It doesn't decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A prompt for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The weight is on the cases and the checklist.** Writing isn't measured well with true or false: recognizing a good summary isn't the same as writing one. The exam helps you find what to review before you start writing.

All of them except the last one use the same five criteria. They come from [`tramo.json`](../tramo.json): from the goal (2 and 3), the contents (1 and 4) and the unassisted assessment (5). All five are **essential**:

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
5. **If something was left at “not yet”.** Review the classes the checklist names and try the other case, the examiner or a new case you ask your assistant for.

Let a day go by before you tick the boxes for your own texts. Whoever wrote a report tends to fill in from memory what's missing.

## When the stage counts as passed for you

Both things have to be true:

- **All five criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true-or-false exam passed**, separately: 16 points or more out of 20, with 2 or more in each criterion.

There is no average: a criterion at “not yet” isn't made up for by another at “outstanding” or by a good score in the exam. The examiner's feedback doesn't count for this rule, either for or against.

The 16 points, the minimum of 2 per criterion and the day's wait are design decisions by Paths To, not research results. They will be adjusted when there is data from the people who take the stage.

## What it covers and what you validate separately

It covers what you can show on your own: reading a short source, writing a report and a summary from new evidence, correcting sentences about risk and presenting a result.

**Nobody else has to pass you.** The rule above says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** the report of a finding of your own in two versions, technical and executive, published with its verification report. Validate it with the prompt in [`validar-proyecto.en.md`](validar-proyecto.en.md), which you paste into your assistant, or with the short checklist on that same page. Then you decide whether it's done. It isn't part of the rule above.
- **The final assessment, without help:** write a report from evidence you haven't seen, explain a decision, predict the effect of a change and check it. Those are the cases in this kit. You do them out loud or in writing and grade yourself with the [checklist](lista.en.md).
- **The challenges:** problems with no steps or hints, for practice. You validate them yourself too. They don't hold back “passed for you” or anything that comes next.

This kit doesn't show whether another person can repeat your steps. The closest you can get on your own is to let a few days go by and follow them to the letter, or to ask your assistant to follow them and say where it had to guess. Charts appear only in the exam; making one and presenting it is practiced in class 7.

## The true-or-false exam

**What it measures.** Whether you recognize a condition, an ambiguous step, a missing fact or a sentence that exaggerates when you see them in a short case. It doesn't measure whether you can write. So it isn't enough on its own to pass.

**What an attempt looks like.**

- 20 statements are drawn from the bank: 4 per criterion, in shuffled order. The criterion comes from the id (`vf-lec-…`, `vf-rep-…`, `vf-res-…`, `vf-rie-…`, `vf-exp-…`).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **16 points or more out of 20 and at least 2 points in each criterion**. For example, with all 4 statements right in four criteria and, in the fifth, 1 right and 3 at “I don't know”, you score 17. You reach the total, but that criterion is left at 1 and the attempt does not pass.
- When the attempt is closed, the site shows the score per criterion, the classes to review and the explanation of each statement you got wrong or left as “I don't know”.
- If you don't pass, review and try again with a new draw, ideally on another day. The bank has between 10 and 14 statements per criterion, so in a back-to-back attempt you'll see several of them again. If you're doing only the essential classes, the test asks only about classes 1, 2 and 3, and there are between 6 and 10 statements per criterion: on the second attempt you have already seen, on average, between 40% and 67% of the ones you get, and on the third, between 64% and 89%. That is why it is better to wait more than a day.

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

- 28 true and 26 false statements: 5 and 5 per criterion, except in the last one, which has 8 and 6.
- Each one rests on a short case or a quoted sentence. None depends on a word such as “always” or “never”, and the true and false ones are similar in length, so they can't be answered by their form.
- The explanations say why and which class to review.

## Sources

- Assessing writing with texts that have a situation and a reader, and with more than one measure: Conference on College Composition and Communication (2022), [Writing Assessment: A Position Statement](https://cccc.ncte.org/cccc/resources/positions/writingassessment). It's the position of an association of writing teachers in the United States.
- Negative marking and the option not to answer: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x). Frary's abstract notes that this scoring isn't recommended for most classroom tests, and that people who know something and don't answer tend to score lower. Here it's used to tell “I don't know” from a mistake, and that's our own decision.
- Rubric, levels and feedback per criterion: see “Where it comes from” in the [checklist](lista.en.md).
- Recalling from memory and spacing the attempts (that's why the variant is done on another day): Carpenter, Pan and Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). It supports spacing the practice; it doesn't establish that it has to be one day.
- Grading yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), found that peer assessment helps, on average, compared with no assessment, and found no significant difference compared with self-assessment. A checklist of your own can give false confidence: that is why every box asks for its evidence.
- Moving forward by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). It finds positive effects on average, and also that self-paced programs often reduce how many people finish in college classes. It doesn't prove this threshold.
- A general assistant can improve practice and make later work without help worse; one with limits reduced that effect in the study, done in math classes: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). That's why the examiner is optional and doesn't decide.
- Checking without help what was practiced with help: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 6.
