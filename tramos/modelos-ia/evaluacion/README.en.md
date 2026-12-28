---
original: c1cbc3f35734
---

# How AI models work assessment

Five pieces to check what you learned in the stage, without a teacher, plus this page, which says how they fit together. None of them requires a paid service. They follow the validation kit in the guide: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who grades |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 62 true-or-false statements, with “I don't know” as an option. Each attempt draws 20. It measures whether you recognise an idea, not whether you can use it. | The site, on its own |
| [`casos.en.md`](casos.en.md) | Two new cases, each with a variant for another day. Each case has the data of a small model and five questions, one per criterion, and at the end a piece of data to check your prediction. | You, with the checklist |
| [`lista.en.md`](lista.en.md) | The rubric as observable boxes. You tick a box only if you copy next to it the sentence or calculation of yours that shows it. | You |
| [`examinador.en.md`](examinador.en.md) | **Optional, and not tested yet.** A text to paste into the chat of your own AI assistant. It asks the assistant to give you an oral exam with new cases, ask follow-up questions and give you feedback with quotes of yours. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A prompt for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

All of them except the last one use the same five criteria. They come from the objectives, the contents, what the project asks for and the assessment without help in [`tramo.json`](../tramo.json); the [checklist](lista.en.md) says where each one comes from. All five are **essential**:

1. Predict the next token (classes 1 to 5 and 14).
2. Measure the error on what it didn't see (classes 5 to 8).
3. Follow what gets in from the context and what the model does with it (classes 9 to 15).
4. Propose a cause and a test that sets it apart (classes 13 to 15).
5. Decide with the measurement and predict a change (classes 5, 15 and 16).

Class 17 reviews all five.

## In what order

1. **Recall.** Take the true-or-false exam until you pass it. If you don't make it, review the classes the result names and let at least one day go by before another attempt.
2. **New case.** Solve a case from [`casos.en.md`](casos.en.md) without notes, with paper, a calculator and the [surprise table](../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.en.md) from class 5, and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** First read only the new data, and write whether you were right and why. Then read the rest of “To compare” and tick the [checklist](lista.en.md). A box counts only with your sentence or your calculation copied next to it. Then compare what you ticked with the confidence you wrote down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a new checklist.
5. **If something was left at “not yet”.** Review the classes the checklist names and try the other case, the examiner or a new case you ask your assistant for. The rule below needs a case and its variant, both with all five criteria: if one failed, solve the other pair. Repeating a case straight after comparing it is good practice but doesn't count. If you've used all four, ask your assistant for a new case and its variant, with the same five criteria, or wait a few weeks and solve a pair again without looking at what you wrote. Either way counts. If you are doing only the essential classes, do not use B and B2: ask your assistant for a new case and its variant on classes 5, 14 and 15, or wait a few weeks and solve A and A2 again.

The examiner is useful for more practice and for having someone ask you follow-up questions, but it does not replace the checklist and does not decide anything. **We have not tested it in any assistant yet.** It may skip a rule, give you a hint or get a calculation wrong: if something doesn't add up, redo the calculation and go by the checklist.

## When the stage counts as passed for you

The stage counts as passed for you when both things are true:

- **All five criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true-or-false exam passed**, separately: 16 points or more out of 20 and at least 2 points in each criterion.

There is no average: a criterion at “not yet” is not made up for by another at “outstanding” or by a good score in the exam. The examiner's feedback does not count for this rule, either for or against.

The 16 points, the minimum of 2 per criterion, the one-day wait and one case plus its variant being enough are design decisions by Paths To, not research results. They will be reviewed when there is data from the people who take the stage.

**Nobody else has to pass you.** The rule above says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** a very small language model, trained on your machine, with its card and its report. Validate it with the prompt in [`validar-proyecto.en.md`](validar-proyecto.en.md), which you paste into your assistant, or with the short checklist on that same page. Then you decide whether it's done. It isn't part of the rule above.
- **The final assessment, without help:** predict with a new table, measure the error, propose a cause with its test and predict a change. Those are the cases in this kit. You do them out loud or in writing and grade yourself with the [checklist](lista.en.md).
- **The challenges:** problems with no steps or hints, for practice. You validate them yourself too. They don't hold back “passed for you” or anything that comes next.

## What it doesn't cover

- **It doesn't ask you to program or train.** Everything is solved on paper. What you build with a program is shown in the project.
- **One case and its variant don't ask about every class.** Cases A and A2 ask about the window; B and B2, about attention and units. If you are doing the full version and can, do both. Splitting a text into tokens or comparing vectors of neighbouring words, for example, appear only in the true-or-false exam. That is why the exam has a minimum per criterion, and even so an attempt draws 20 statements and doesn't touch everything.
- **The models in the cases are toys.** Their tables fit on a sheet of paper and the causes can be told apart with a short test. With a large model you often can't see the numbers or the training text, and there are causes that can't be told apart.
- **Nobody checks your test for you.** You may accept one that gives the same with both causes. The checklist asks you to write both expected results so that it shows. Read it again another day before you accept it.

## The true-or-false exam

**What it measures.** Whether you recognise where a probability comes from, an error measured badly, something that didn't get into the calculation, a test that doesn't separate two causes or a comparison that isn't enough, when you see it in a short example. It does not measure whether you can do the full calculation or propose a cause: that is what the cases and the checklist are for. So it is not enough on its own to pass.

**What an attempt looks like.**

- 20 statements are drawn from the bank: 4 per criterion, in shuffled order. The criterion comes from the id (`vf-pre-…`, `vf-med-…`, `vf-ctx-…`, `vf-cau-…`, `vf-dec-…`).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **16 points or more out of 20 and at least 2 points in each criterion**. For example, with all 4 statements right in four criteria and, in the fifth, 1 right and 3 at “I don't know”, you score 17. You reach the total, but that criterion is left at 1 and the attempt does not pass.
- When the attempt is closed, the site shows the score per criterion and the answer and explanation of each statement you got wrong or answered with “I don't know”. The explanations name the class to review. A criterion with fewer than 2 points is flagged for review, and one is enough for the attempt not to pass.
- If you do not pass, review and try again with a new draw. The bank has between 10 and 20 statements per criterion: if you try again straight away, several are repeated and the result says less. If you're doing only the essential classes, the test asks only about classes 5, 14 and 15, and there are between 6 and 11 statements per criterion: on the second attempt you have already seen, on average, between 39% and 67% of the ones you get, and on the third, between 61% and 89%. That is why it is better to wait more than a day.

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

- 30 true and 32 false statements: half and half in each criterion, except in the third one, which has 9 and 11.
- Each one gives the data needed to decide it and has a single defensible answer.
- The explanations say why, with the calculation or the reason, and which class to review.

## Sources

- Negative marking in true-or-false tests: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904). There is no agreement on using it: Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), explains the method and warns that it is usually seen as unsuitable for most classroom tests, and that people who know something and don't answer tend to score lower. Here it is used so that “I don't know” is an honest answer in a test that can be repeated.
- Recalling from memory and spacing the attempts (that is why the variant is done on another day): Carpenter, Pan and Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). It is a basis for practising this way, not proof that one day is the right wait.
- Grading yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), found that peer assessment helps, on average, compared with no assessment, and found no significant difference compared with self-assessment. A checklist of your own can give false confidence: that is why every box asks for its evidence.
- Moving forward by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). It brings together 108 evaluations in college and school courses, and warns that self-paced programmes often reduce completion rates in college classes. It does not prove this threshold or studying alone.
- A general assistant can improve practice and make later work without help worse; one with limits reduced that effect in the study: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
