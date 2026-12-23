---
original: 965a75b7d70c
---
# Saying it without help and closing the stage

## The oral

It is without assistance and you give it to yourself, out loud or in writing. You can use paper, a calculator and the [surprise table](../05-cuanto-se-equivoca/tabla-de-sorpresas.en.md) from class 5. The stage plan asks you to:

- Predict the next token with a table you have not seen and work out how wrong it is on a new case.
- Propose a cause for a false answer, with the data in front of you, and say which test would tell it apart from another one.
- Explain a decision.
- Predict the effect of a change and then check it.

The cases are in the [stage assessment](https://github.com/pathsto/base/blob/main/tramos/modelos-ia/evaluacion/casos.en.md), and you grade yourself with its checklist.

## Three sentences worth changing

| Sentence | What it lacks | One that can be checked |
| --- | --- | --- |
| “It got confused” | Which calculation gave what | “Both animals have the same weight, so the two foods tie” |
| “It is 80% sure that it is true” | Telling probability from truth | “It gives that token 0.8. Whether it is true has to be looked up elsewhere” |
| “It gave what I thought” | The prediction, written before | “I said it would go down to 0.4, because… 0.41 came out” |

Getting a prediction right supports your explanation. It does not prove it: another one can predict the same.

## Closing the project

You train a very small model in Python and publish its card. Check that each piece is there:

| Piece | What has to be visible |
| --- | --- |
| Text | Where it came from and with what license |
| Card, 1 to 2 pages | What it predicts, which part of the text it did not see and what it is not good for |
| Measurement | How wrong it is on what it did not see, next to a simple baseline |
| Three errors | The likely cause of each one and the test that separates it from another |
| Public repository | The program and a verification report |
| Help, if there was any | What you asked for, what you rejected and how you checked what you accepted |

## What is left to close the stage

Two things are left, and you validate both yourself:

- **The project**, with [this prompt for your assistant or its short checklist](https://github.com/pathsto/base/blob/main/tramos/modelos-ia/evaluacion/validar-proyecto.en.md).
- **The [assessment](https://github.com/pathsto/base/blob/main/tramos/modelos-ia/evaluacion/README.en.md)**: a new case, its variant on another day and the true-or-false exam.

The challenges are problems with no steps or hints, for practice. They do not hold anything back. The rehearsal in this class is useful for finding where you get stuck.

## Decide without help

Fictional case. A hair salon uses a model of pairs, which looks only at the last word. With the text “cut and” it writes “color”. Ramiro rehearses the oral and explains: “It put ‘color’ because it understood that the customer wants their hair dyed”.

Rewrite the explanation so that it says which calculation the model did. Propose a test that would give one result if it looks only at the last word and another if it also uses the earlier ones. Keep it for the check.

## Takeaways

- Before choosing a tool, write what you want to know: what went in, where the number came from, how it was chosen, how wrong it is or whether it is true.
- A test helps you choose between two causes if you expect a different result with each one. Write them down first.
- Getting what you predicted weakens the other cause. It does not rule out the ones nobody wrote down.

> **Source:** what the oral and the project ask for comes from the [stage plan](https://github.com/pathsto/base/blob/main/tramos/modelos-ia/tramo.en.json). The tables and the cases are our own.
