---
original: 02698d8a200d
---

# Critical Thinking assessment

Six pieces to check what you learned in the stage, without a teacher. None of them requires a paid service. They follow the validation kit in the guide: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who grades |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 53 true-or-false statements, with “I don't know” as an option. Each attempt draws 20. It measures whether you recognise an idea, not whether you can use it. | The site, on its own |
| [`casos.en.md`](casos.en.md) | Two new cases, each with a variant for another day. Each case has five questions, one per criterion, and at the end a piece of data to check your prediction. | You, with the checklist |
| [`lista.en.md`](lista.en.md) | The rubric as observable boxes. You tick a box only if you copy next to it the sentence of yours that shows it. | You |
| [`examinador.en.md`](examinador.en.md) | **Optional.** A text to paste into the chat of your own AI assistant (it is written so that a free one is enough). We haven't tested it in any assistant yet: it may skip a rule or get something wrong. It gives you an oral exam with new cases, asks follow-up questions and gives you feedback with quotes of yours. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A prompt for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

All of them except the last one use the same five criteria. Criteria 1, 2 and 5 come from the final assessment in [`tramo.json`](../tramo.json), and criteria 3 and 4 from its contents (primary and secondary sources, confirmation and anchoring biases, plausible but false model answers, how to express uncertainty). All five are **essential**:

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
5. **If something was left at “not yet”.** Review the classes the checklist names and try the other case, the examiner or a new case you ask your assistant for.

The examiner is useful for more practice and for having someone ask you follow-up questions, but it does not replace the checklist and does not decide anything.

## When the stage counts as passed for you

The stage counts as passed for you when both things are true:

- **All five criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true-or-false exam passed**, separately: 16 points or more out of 20 and at least 2 points in each criterion.

There is no average: a criterion at “not yet” is not made up for by another at “outstanding” or by a good score in the exam. The examiner's feedback does not count for this rule, either for or against.

The 16 points out of 20 and the minimum of 2 per criterion are design decisions by Paths To, not thresholds set by research. They will be adjusted when there is data from the people who take the stage.

**Nobody else has to pass you.** The rule above says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** a dossier that checks three claims (or just one, in the short version) about a public incident against their primary sources, with its report. Validate it with the prompt in [`validar-proyecto.en.md`](validar-proyecto.en.md), which you paste into your assistant, or with the short checklist on that same page. Then you decide whether it's done. It isn't part of the rule above.
- **The final assessment, without help:** take apart an argument you haven't seen, explain a decision, predict the effect of a change and check it. Those are the cases in this kit. You do them out loud or in writing and grade yourself with the [checklist](lista.en.md).
- **The challenges:** problems with no steps or hints, for practice. You validate them yourself too. They don't hold back “passed for you” or anything that comes next.

## The true-or-false exam

**What it measures.** Whether you recognise an intermediate conclusion, a flaw, a primary source or a bias when you see it in a short case. It does not measure whether you can build an argument or defend a decision: that is what the cases and the checklist are for. So it is not enough on its own to pass.

**What an attempt looks like.**

- 20 statements are drawn from the bank: 4 per criterion, in shuffled order. The criterion comes from the id (`vf-rec-…`, `vf-jus-…`, `vf-evi-…`, `vf-ses-…`, `vf-dec-…`).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **16 points or more out of 20 and at least 2 points in each criterion**. For example, with all 4 statements right in four criteria and, in the fifth, 1 right and 3 at “I don't know”, you score 17. You reach the total, but that criterion is left at 1 and the attempt does not pass.
- When the attempt is closed, the site shows the score per criterion and the answer and explanation of each statement you got wrong or answered with “I don't know”. The explanations name the class to review. A criterion with fewer than 2 points is flagged for review, and one is enough for the attempt not to pass.
- If you do not pass, review and try again with a new draw. If you're doing only the essential classes, the test asks only about classes 1, 2, 3 and 10, and there are between 6 and 10 statements per criterion: on the second attempt you have already seen, on average, between 40% and 67% of the ones you get, and on the third, between 64% and 89%. That is why it is better to wait more than a day.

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

- 26 true and 27 false statements: half and half in each criterion, except in the third one, which has one more false statement.
- Each one rests on a short case. None depends on a word such as “always” or “never” to be false, and some true ones say “is enough” or “shows”, so they cannot be answered by their form.
- The explanations say why and which class to review, without giving away the answer to another statement.

## Sources

- Negative marking and the option not to answer in true-or-false tests: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Lesage, Valcke and Sabbe (2013), [Scoring methods for multiple choice assessment in higher education](https://doi.org/10.1016/j.stueduc.2013.07.001); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x).
- Analytic rubric, levels and feedback per criterion: see “Where it comes from” in the [checklist](lista.en.md). Rubrics help to assess more consistently if they have examples and clear criteria: Jonsson and Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002).
- Recalling from memory and spacing the attempts (that is why the variant is done on another day): Carpenter, Pan and Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). It is a good basis for practice, not proof that it transfers to distant cases.
- Grading yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), found that peer assessment helps, on average, compared with no assessment, and found no significant difference compared with self-assessment. A checklist of your own can give false confidence: that is why every box asks for its evidence.
- Moving forward by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). It summarises programmes with support; it does not prove the specific threshold or self-study alone.
- A general assistant can improve practice and make later work without help worse; one with limits reduced that effect in the study: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). That is why the examiner is optional and does not decide.
- Checking without help what was practised with help: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 6.
