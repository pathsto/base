---
original: 618fb1df69b7
---

# Challenge 2 · Explain the risk and defend the recommendation

It covers classes 5 to 8 and uses what you have seen in the earlier ones.

**The whole challenge uses classes to go deeper:** 5, 6, 7 and 8. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You get a technical report, some facts about the place and two opinions that do not agree. You write the version for the person who decides and you prepare your defense. Then someone objects with something you did not know, and you answer. An agent does that part. If you do not use one, you do it with `comparar.en.md`. You do not have to wait for anyone.

- **Allowed help: no help** to write or to answer. If you get stuck, the class readings are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. No account and nothing to install.
- **How long it takes.** About an hour and a quarter. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to another stage even if you have not finished it.

## The case

Fictional case. A summer camp takes frozen packed lunches on its day trips. Each one has a label with what is in it. The camp is in the southern hemisphere, where January is summer, and today is Thursday, January 14, 2027. You wrote this **technical version**:

> **What is being checked.** In how many packed lunches does the kitchen sheet say they contain peanuts while the label does not mention them?
>
> **Material.** 50 of the 150 packed lunches in the freezer and the sheet where the kitchen writes down what is in each one. They were compared on Wednesday, January 13, 2027. The ones at the top of each drawer were taken.
>
> **Result** (on another sheet)**.** 4 of 50.
>
> **What it does not show.** What the 100 lunches that were not checked are like. Nor why peanuts are missing from those four labels.

The steps are in the report. You also split the result by the shift that cooked them:

| Shift | Lunches | Checked | Contain peanuts and the label does not mention them |
|---|---|---|---|
| Morning | 84 | 28 | 0 |
| Afternoon | 66 | 22 | 4 |

Facts about the place:

- On Saturday 16, 75 children are going on a trip. Each one eats one packed lunch and chooses it by looking at the label.
- Five of the 75 are allergic to peanuts. Their families asked that they eat nothing that contains peanuts, not even a little.
- On Saturday 9 there was another trip, with 40 lunches from the same batch. Two of those five children went. Nobody wrote down which lunch each child ate. Nobody reported a problem.
- Comparing a label with the sheet takes 2 minutes. Until Saturday there is only one person free to do it: on Friday afternoon, for two hours.
- For Saturday, the kitchen can prepare up to ten separate meals without peanuts. They have to be ordered by Friday at 12:00.
- The four lunches with the incomplete label have already been set aside.
- The trays are blue.

Greta runs the camp. She decides, by Friday 15 at 12:00, how Saturday's food is given out.

People have already given their opinions in the group chat:

- Mirko: “The lunches contain peanuts. We can't give out any of them”.
- Julieta: “92% are fine and nothing happened to anyone last Saturday. Let's give them out as usual”.

## What you have to achieve

1. **The risk is the size the data show.** It is clear what can happen, to whom, what supports it and what is not known. No sentence makes it bigger or smaller, or says something nobody checked.
2. **The recommendation can be decided on and carried out.** Greta knows what she is choosing and by when. The measure protects the people who could be harmed, fits the time and hands available, and says how long it lasts.
3. **The defense answers the objection.** You answer an objection you did not know with a fact, with a limit or with “I don't know, and this is how to find out”. You say what happens to your recommendation, and that matches what the objection changes.

## What you hand in

First, a single text with two parts:

- **The executive version for Greta,** of up to nine sentences.
- **Your preparation,** in three lines:
  - the option you ruled out and why;
  - what risk is left even if your measure works;
  - which fact, if it came up, would make you change the recommendation.

Then, **your answer to the objection**, in the chat. It can be written or spoken: as if you were in front of Greta, in under a minute and without going back to correct.

Before validating, say the executive version out loud once, or in whatever way you always communicate. If a sentence is hard to understand when heard, fix it.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your text is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste the two parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with the sentence of yours that shows it. If something is missing, it gives you a hint and not the solution. Fix it and paste your work again.
4. When the first two are achieved, it raises **one objection**. It brings a new, made-up fact about the case: take it as true. Answer it without looking anything up.

To answer out loud, use dictation or voice conversation, if your assistant has them. If not, say it out loud and then write down what you said. It counts the same as answering in writing.

**The agent can be wrong**, even when it sounds sure. It can make up a fact, demand the measure it thought of, or approve too much. Do not believe it without looking:

- Ask it for **your sentence** and **the fact of the case** that supports it or proves it wrong. Look for both.
- If it says your measure does not fit the time, do the calculation yourself: lunches times 2 minutes.
- If the objection contradicts a fact of the case, tell it so and ask for another one.
- If it corrects you because it would have chosen another measure, ask which objective is not met and which fact shows it. If it cannot show it, yours stands.
- Do this when it says “achieved” too.
- If it writes the answer for you or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has where each sentence comes from, measures that are valid and six objections to draw one at random. It is enough to complete the challenge. It contains the solution, so open it once your text is finished.

### Two more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has two multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and, for each one, you have checked your sentence and the fact of the case. There is no averaging: if one is “not yet”, fix it and validate again. Style and length do not count, except for the limit of nine sentences.

## If you get stuck

- **Everything seems serious to you, or nothing does.** Answer separately how many children it can happen to and what happens to them. Go back to [reading 1 of class 8](../../clases/08-repaso-integrador/lectura-1.en.md).
- **You do not know whether a sentence exaggerates.** Look for the fact it comes from. Go back to [reading 2 of class 6](../../clases/06-riesgo-incertidumbre/lectura-2.en.md).
- **Your measure does not fit in two hours.** Look at who it has to protect and how many lunches those people need.
- **The objection left you speechless.** Ask yourself: if what they tell me is true, does my data still support the same thing? “I don't know” is valid if you say how to find out. Go back to [reading 3 of class 7](../../clases/07-exposicion-oral/lectura-3.en.md).
- **The objection knocks down your recommendation.** Say so and change it. That is also a good defense.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the facts, the opinions and the questions are our own. The case is for practicing how to communicate a risk. It is not a guide to caring for someone with an allergy.
