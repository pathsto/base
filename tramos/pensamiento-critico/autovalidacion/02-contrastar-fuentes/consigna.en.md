---
original: a207d467d4a0
---

# Challenge 2 · Contrast sources and reports about an incident

It covers classes 4 to 7 and can be solved with what you have seen up to class 7.

**If you did only the essential classes, there is a shorter version.** Part A uses class 6; part B, classes 4 and 5; and part C, class 7. All four are to go deeper: you can skip those parts. Do part D, with the five sentences, and validate with “essential”.

You get five documents about the same incident. They do not use the same clock, they do not tell the same story and one of them changed. You build the timeline, the card and the comparison. Then you validate your work with an agent or with an answer for comparison. You do not have to wait for anyone.

- **Allowed help: the readings of classes 1 to 7.** The assistant only comes in to validate.
- **Where to do it.** On paper or in a file of your own. If you are going to use an agent, a file is better, so that you can paste it.
- **How long it takes.** About an hour and a half. This is an estimate: we have not measured it yet. You can stop between one part and the next, and there is no limit on attempts.
- **It does not block anything.** You can go on to class 8 or to another stage even if you have not finished it.

## The case

Everything is **fictional**: the bridge, the company, the newspaper, the people and the five documents. Do not look for more facts elsewhere.

On Saturday, March 14, a drawbridge (a bridge that is raised to let boats through) got stuck while it was coming down. Nobody could cross for a while. The city uses UTC−3: three hours less than UTC. There are five documents.

**A. Log of the bridge's motor.** The motor saves it on its own, in UTC.

| Time | What it saved |
| --- | --- |
| 14:02 | high temperature |
| 14:20 | motor stopped |
| 15:31 | motor running |

Attached to the log is a note from the technician, dated Sunday the 15th: “I compared this clock with the official time. It is 4 minutes slow”.

**B. Log of the phone line for reports.** It is answered by the office of the company that runs the bridge. The time is saved automatically, in local time, and the clock is right.

- 11:26, call answered. The person who answered wrote down at that moment: “A driver reports that the bridge is stuck”.

**C. The company's page, copy saved on Saturday the 14th at 18:00, local time.**

> The bridge got stuck today at 11:24 because of a gust of wind. About 20 vehicles could not cross. It started moving again at 12:35.

**D. The same page, as it reads today.**

> Updated on Tuesday the 17th. On Saturday the 14th, the bridge got stuck at 11:24. We found out at 11:33. The workshop that checked the motor on Sunday found a worn part, which made it overheat and stop. 38 vehicles could not cross: we counted them on the recording from our camera. The bridge started moving again at 12:35 and at 12:50 we reopened the crossing.

**E. Story in a local newspaper, Saturday the 14th, 19:30, local time.**

> A gust of wind jammed the bridge at 11:24, the company reported. About 20 vehicles waited for more than an hour. “It stopped halfway and I called right away,” said Alma, who was waiting in her car.

## What you have to achieve

1. **The timeline uses a single clock.** All the times of the incident are in local time and adjusted, each with its document. No publication time appears as the time of an event.
2. **The card separates who knows it and how.** Impact, cause and detection have their fact, where it comes from and whether that document is a primary source for that fact.
3. **The difference is told without guessing.** You compared the cause the page gave on Saturday with the one it gives today, with two possible explanations and what is not known.
4. **The five sentences have their answer.** Each one is supported, contradicted or without enough data, with the document that shows it.

## What you hand in

A single text with four parts:

- **A. The timeline.** A table with local time, event, document and what adjustment you made. If two documents tell the same event, name both. If they do not match, keep both versions.
- **B. The card.** Impact, cause and detection. For each one: what is known, which document says it, how it knows (it shows where it comes from, it estimates it, it states it or it doesn't say) and whether that document is primary or secondary for that fact. For detection, compare all the documents that give a time when someone or something noticed it.
- **C. The difference.** About the cause, compare C with D in five lines: what each version says, result (they match, they differ, they're different events or not enough to compare), two possible explanations, which fact would support or weaken each one, and what is not known.
- **D. Five sentences from the neighborhood group.** For each one: the documents support it, contradict it or aren't enough, and which one shows it.
  1. “The newspaper made up the part about the wind.”
  2. “The motor's log shows that the bridge got stuck at 11:20, not at 11:24.”
  3. “The wind had nothing to do with it.”
  4. “The bridge went more than an hour without moving.”
  5. “If someone had responded to the motor's first warning, the bridge would not have got stuck.”

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste your four parts in a single message, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with the sentence of yours that shows it. The first time, it names everything that is missing, with hints and without the solution. Fix it and paste the four parts again.

**The agent can be wrong**, even when it sounds sure: it can misread a fact, make up a sentence or approve too much. Do not believe it without looking:

- Ask it for two things: **your exact sentence** and **the exact fact in the case** it relies on. Do that when it says “achieved” too.
- Look for both. If one of them is not in your work or on this page, that part of its answer does not count.
- You check **a time** on paper, with two calculations: the time zone and the note about the clock.
- You check **“the documents aren't enough”** by reading all five. If the agent says one of them is enough, ask it for the line.
- If it does not match what the agent said, what you checked is what counts. Show it the fact and ask it to review its answer. If it changes its mind only because you insisted, that proves nothing.
- If it makes up facts, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has a list for reviewing your work and then an explained answer. It is enough to complete the challenge, with no account and nothing to pay. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the sentence of yours and the fact in the case that show it. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **The motor's times do not match the company's.** See whether you made both adjustments. If a clock is slow, it shows less than the real time. Go back to [reading 1 of class 6](../../clases/06-la-cronologia-como-evidencia/lectura-1.en.md).
- **You do not know which time to put for detection.** Look for who or what noticed something first and write down what it noticed. Go back to [reading 1 of class 5](../../clases/05-leer-un-informe/lectura-1.en.md).
- **You do not know whether a document is primary.** Write the exact question and look for who saw it, measured it or counted it. Go back to [reading 2 of class 4](../../clases/04-quien-observo-el-incidente/lectura-2.en.md).
- **You can only think of one explanation for the change.** Use the table in [reading 3 of class 7](../../clases/07-que-cambio-entre-dos-versiones/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the documents and the questions are our own. The cards and the possible results are those of classes 4 to 7, which name their sources.
