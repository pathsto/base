---
original: f0a36d24fd4a
---

# Critical Thinking assessment

Five pieces to check what you learned in the stage, without a teacher. None of them requires a paid service. They follow the validation kit in the guide: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who grades |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 50 true-or-false statements, with “I don't know” as an option. Each attempt draws 20. It measures whether you recognise an idea, not whether you can use it. | The site, on its own |
| [`casos.en.md`](casos.en.md) | Two new cases, each with a variant for another day. Each case has five questions, one per criterion, and at the end a piece of data to check your prediction. | You, with the checklist |
| [`lista.en.md`](lista.en.md) | The rubric as observable boxes. You tick a box only if you copy next to it the sentence of yours that shows it. | You or someone else |
| [`examinador.en.md`](examinador.en.md) | **Optional.** A text to paste into the chat of your own AI assistant (a free one works too). It gives you an oral exam with new cases, asks follow-up questions and gives you feedback with quotes of yours. It does not decide whether you passed. | Your assistant, as a suggestion |

All of them use the same five criteria. Criteria 1, 2 and 5 come from the final assessment in [`tramo.json`](../tramo.json), and criteria 3 and 4 from its contents (primary and secondary sources, confirmation and anchoring biases, plausible but false model answers, how to express uncertainty). All five are **essential**:

1. Reconstruct an argument.
2. Judge whether the premises justify the conclusion.
3. Weigh the evidence and the sources.
4. Spot biases and plausible but false answers.
5. Decide, predict and check.

## In what order

1. **Recall.** Take the true-or-false exam until you pass it. If a criterion is flagged for review, that attempt does not pass: review those classes and take another one.
2. **New case.** Solve a case from [`casos.en.md`](casos.en.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.en.md). A box counts only with the sentence of yours copied next to it. Then compare what you ticked with the confidence you wrote down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a new checklist.
5. **If something was left at “not yet”.** Review the classes the checklist names and try the other case, the examiner or a case someone else writes for you.

The examiner is useful for more practice and for having someone ask you follow-up questions, but it does not replace the checklist and does not decide anything.

## When the stage counts as passed for you

The stage counts as passed for you when all three things are true at the same time:

- **All five criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true-or-false exam passed**, separately: 16 points or more out of 20 and at least 2 points in each criterion.
- **The challenge tests**, if the stage has challenges with automated tests. The plan for this stage has three challenges and none have been published yet, so for now this condition asks nothing of you.

There is no average: a criterion at “not yet” is not made up for by another at “outstanding” or by a good score in the exam. The examiner's feedback does not count for this rule, either for or against.

The 16 points out of 20 and the minimum of 2 per criterion are design decisions by Paths To, not thresholds set by research. They will be adjusted when there is data from the people who take the stage.

**“Passed for you” and passing the stage in the path are two different things.** The first is the rule above: it tells you whether you are ready to move on, and you can meet it today. The second is the one described in the [challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md) (in Spanish), section 1, and it asks for three other things: the dossier, reviewed by two peers who have already passed the stage; the three challenges planned in [`tramo.json`](../tramo.json), all passed; and the 20-minute oral exam given by another person. This kit does not replace them. Since no challenge has been published yet, nobody can pass the stage in the path for now.

## The true-or-false exam

**What it measures.** Whether you recognise an intermediate conclusion, a flaw, a primary source or a bias when you see it in a short case. It does not measure whether you can build an argument or defend a decision: that is what the cases and the checklist are for. So it is not enough on its own to pass.

**What an attempt looks like.**

- 20 statements are drawn from the bank: 4 per criterion, in shuffled order. The criterion comes from the id (`vf-rec-…`, `vf-jus-…`, `vf-evi-…`, `vf-ses-…`, `vf-dec-…`).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **16 points or more out of 20 and at least 2 points in each criterion**. For example, with all 4 statements right in four criteria and, in the fifth, 1 right and 3 at “I don't know”, you score 17. You reach the total, but that criterion is left at 1 and the attempt does not pass.
- When the attempt is closed, the site shows the score per criterion and the answer and explanation of each statement you got wrong or answered with “I don't know”. The explanations name the class to review. A criterion with fewer than 2 points is flagged for review, and one is enough for the attempt not to pass.
- If you do not pass, review and try again with a new draw.

**Why guessing everything is not enough.** With +1 and −1, guessing on a true-or-false statement adds 0 on average, and “I don't know” always adds 0. The table gives the probability of passing under the full rule (16 or more in total and 2 or more in each criterion), depending on how many of the 20 statements you really know and whether you guess all the rest or say “I don't know”.

The probability also depends on an assumption: how the statements you know are spread across the criteria. That is why there are two columns for each case. In “even”, what you do not know is spread across the five criteria as evenly as possible. In “together”, it falls in as few criteria as possible: if you know 16, the 4 you do not know belong to the same one.

| You know | Guessing, even | Guessing, together | “I don't know”, even | “I don't know”, together |
|---|---|---|---|---|
| 0 | 1.7 in 10,000 | 1.7 in 10,000 | 0 | 0 |
| 10 | 5.0% | 4.2% | 0 | 0 |
| 12 | 13.3% | 9.8% | 0 | 0 |
| 14 | 32.8% | 23.4% | 0 | 0 |
| 16 | 68.8% | 31.3% | 100% | 0 |
| 17 | 87.5% | 50% | 100% | 0 |
| 18 | 100% | 75% | 100% | 100% |

These are exact figures, with probability 1/2 per guessed statement and no mistakes in the ones you know. Any other spread gives a value between “even” and “together”.

- **If you know 16 or more and at least 2 in each criterion, it pays to say “I don't know” for the rest:** you are sure to pass. Guessing can make you fail: with 18, if the 2 you are missing belong to the same criterion and you get both wrong, you score 16 but that criterion is left at 0.
- **If you are short of either of the two, you do not pass with “I don't know”.** By guessing you can pass by luck, at most half of the time. That result does not say you know the topic. “I don't know” shows you what to review before another attempt.

**How the bank is written.**

- 25 true and 25 false statements, 5 and 5 per criterion.
- Each one rests on a short case. None depends on a word such as “always” or “never” to be false, and some true ones say “is enough” or “shows”, so they cannot be answered by their form.
- The explanations say why and which class to review, without giving away the answer to another statement.

## Sources

- Negative marking and the option not to answer in true-or-false tests: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Lesage, Valcke and Sabbe (2013), [Scoring methods for multiple choice assessment in higher education](https://doi.org/10.1016/j.stueduc.2013.07.001); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x).
- Analytic rubric, levels and feedback per criterion: see “Where it comes from” in the [checklist](lista.en.md). Rubrics help to assess more consistently if they have examples and clear criteria: Jonsson and Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002).
- Recalling from memory and spacing the attempts (that is why the variant is done on another day): Carpenter, Pan and Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). It is a good basis for practice, not proof that it transfers to distant cases.
- Checking with someone else and with a checklist: Double, McGrane and Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), with positive effects on average and a lot of variation between studies. A checklist of your own can give false confidence; that is why evidence is asked for and compared with the confidence you wrote down.
- Moving forward by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). It summarises programmes with support; it does not prove the specific threshold or self-study alone.
- A general assistant can improve practice and make later work without help worse; one with limits reduced that effect in the study: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). That is why the examiner is optional and does not decide.
- Checking without help what was practised with help: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 6.
