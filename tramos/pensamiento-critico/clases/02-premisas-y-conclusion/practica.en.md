---
original: b75fa610f120
---
**Help allowed:** no help. For vocabulary you can use a dictionary and the glossary below. Work on paper and keep every attempt, including the ones you correct.

# Reconstruct the explanation of an outage

You're going to read a few lines of [appendix D of *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/). It's a **fictional** incident report: the book includes it as an example of how to write one, and the search service it talks about is introduced in [chapter 2](https://sre.google/sre-book/production-environment/) as a sample service. It's good for practice. Don't cite it as proof that something happened.

The story: a service that searches for words in Shakespeare's works stops working for 66 minutes on the day an unknown sonnet turns up.

| Term | What it means here |
|---|---|
| *cascading failure* | One part goes down, the others get its work, and they start going down too. |
| *load* | How much work the system receives at a given moment. |
| *resource leak* | The program takes something limited from the machine and doesn't give it back. Also just called a *leak*. |
| *corpus* | The set of texts it searches in. |
| *task failures* | Crashes of individual copies of the program that handles searches. |

## 1. Predict and read (30 min)

Before opening the link, write down what cause you expect to find and why.

Open the appendix and read from the heading through “Root Causes.” That entry has three sentences. Write in your own words what each one says and number them 1, 2 and 3. Don't look at “Timeline” yet.

Answer:

- Which fact does the report take as known?
- What does it ask you to accept about that fact?

**To pick up later:** keep your prediction and the three sentences in your own words. When you come back, cover the original and continue with your version.

## 2. Build the card (40 min)

Write the conclusion and the explicit premises, one per line and as claims. Next to each one, note which sentence it comes from. One sentence can contain more than one part.

Then draw the arrows. If getting to the conclusion takes a step the text doesn't write down, add it and mark it “[implicit].”

Check the card in two ways:

- Read it from top to bottom with “therefore” at each arrow.
- Go back to the original and look for any claim in the three sentences that isn't on your card. If you left it out on purpose, write down why.

**To pick up later:** keep the card with its arrows. When you come back, tell the argument out loud without looking at it.

## 3. Look for what goes unsaid (35 min)

Write at least two implicit premises. A hint: the report talks about a **combination**. What would have to happen with each factor if it acted alone?

Run the test on each candidate: imagine it's false, leave what the text says as it is, and see whether the conclusion still has support. Write the result in one line.

Run the same test on these two and decide whether you'd add them:

- Any new word brings down any search service.
- The search service is used in several countries.

Finish with a choice: which of your implicit premises seems weakest to you, and why?

**To pick up later:** keep the candidates with their tests, including the ones you ruled out.

## 4. Compare it with the timeline (25 min)

Choose three lines from your work: two explicit premises and one implicit. Before going on, write down what you expect to find about each one in “Timeline.”

Look for them there and fill in:

| Line of your card | Time and what the entry says, in your words | What that entry doesn't prove |
|---|---|---|

If you don't find any entry, write “not recorded.” Not being recorded doesn't make it false.

## 5. A new case (38 min)

A fictional case. The manager of a plant nursery writes to the owner:

> “Let's move the watering to the early morning. On Tuesday twelve seedlings dried out because the hose was left shut off; we've already talked about that and I'm not disputing it. What worries me is something else. The meter shows 900 liters when we water at noon and 600 when we water at five in the morning, the same beds. Therefore, at noon we lose 300 liters per watering. Who wants to pay for water that never reaches the plant?”

Hand in the complete card, the arrows and the implicit premise you'd check first, with the test that reveals it. If you left any sentence out, justify it.

Before opening the solution, write down which line of the two cases you're least confident about. Then compare and mark the first difference. Your wording may be different: what matters is what supports what.

> **Source:** the case in parts 1 to 4 is appendix D of [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), by Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (eds.), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). It is linked and retold in our own words; it is neither copied nor translated. The idea of a cascading failure follows [chapter 22](https://sre.google/sre-book/addressing-cascading-failures/) of the same book. The nursery case is our own.
