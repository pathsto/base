---
original: f13795a9cef3
---
# Four readings with evidence

**Allowed help:** no help in the first round of each part, just the pages indicated, paper and a pencil. In the second round, **documentation**: a dictionary for individual words. Don’t use tools that rewrite or summarize pages, or assistants. You don’t need to create accounts or install anything.

In each part, **write down what you expect to find before opening the page**. Keep the first version of your records. If you correct something, write next to it which sentence changed your mind.

Use this record for each fact:

| Fact | Value | Exact quote | Location on the page | States, conditional or doesn’t say |
|---|---|---|---|---|

The computers and the form in this practice are fictional. The advisories and the documentation are real.

## Locate (30 min)

Open [MFSA 2026-111](https://www.mozilla.org/en-US/security/advisories/mfsa2026-111/).

1. Do the first pass in five minutes, timed. Write down the product, fixed version and impact from the header. Don’t read the descriptions yet.
2. List the entries with their code and level. Mark which ones have a *Description* and which don’t.
3. Find the entry with the lowest level. Compare its title with the definition of that level in the [Impact key](https://www.mozilla.org/en-US/security/advisories/). Which words match?
4. Write a sentence that would be false if someone copied the header’s impact to all the entries.

**For next time**, save the record and the list. When you return, reconstruct from memory the order in which you went through the page.

## Check conditions (45 min)

Open [MFSA 2026-115](https://www.mozilla.org/en-US/security/advisories/mfsa2026-115/). It’s an advisory about Thunderbird, an email program.

1. First pass: product, fixed version, impact and list of entries.
2. Second pass: for each of the four entries, copy the sentence that says **in what situation** the flaw occurs or **who** it affects. If an entry has two different conditions, separate them. If an entry doesn’t say, write that down.
3. As you read, make two columns of unfamiliar words: “stops me” and “can wait.” A word goes in the first if it changes who, which version or under what condition. Look up only those.
4. Below the header there’s a note that starts with *Many of these flaws*. Someone reads it and says, “So if I only use email, none of these flaws affect me.” Reply with one quote from the note and another from an entry.

**For next time**, save what you wrote down for the four entries. When you return, cover the quotes and explain one in your own words. Then compare.

## Choose the version (40 min)

Open [MFSA 2024-51](https://www.mozilla.org/en-US/security/advisories/mfsa2024-51/). Firefox ESR (*Extended Support Release*) is an edition of Firefox with extended support. The advisory lists it as a separate product.

Before opening it, write down how many fixed versions you expect to find.

| Computer | Installed program |
|---|---|
| A | Firefox 131.0.1 |
| B | Firefox ESR 128.3.1 |
| C | Firefox ESR 115.15.0 |
| D | Thunderbird 128.3.0 |

1. For each computer, write down which fixed version applies according to the advisory, or why the advisory isn’t enough. Add the quote.
2. If the advisory isn’t enough for one of them, look for that program in the titles of the advisories from the following days, in [Mozilla’s list](https://www.mozilla.org/en-US/security/advisories/). Open the right one, confirm it has the same CVE and complete the row.
3. Find the sentence with *in the wild*. It’s a set phrase: rewrite it as what it communicates. Then write down something about the attacks you’d like to know that the advisory doesn’t tell you.
4. Test the rule “if my number is higher than one of the fixed ones, I’m fine.” Make up a version that breaks it.

**For next time**, save the table. When you return, decide on computer C again without looking.

## Another kind of document (40 min)

This part has no guiding questions. Use both passes to decide. A *radio button* is an option in a group where only one can be chosen. A *checkbox* is a box you tick or leave blank.

A fictional web form asks for details to join a club. Whoever built it used `required`, an attribute that marks a field as mandatory. An **attribute** is a word added to a field to change how it behaves. On MDN, almost all form fields appear as `input`. You don’t need to know how to program: the answer is in the [MDN documentation for `required`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required).

Decide whether each claim is correct:

1. “The Member number field has `required` and also `readonly`, which prevents changing it. It’s empty, so it won’t be possible to submit the form.”
2. “There are three shifts in a group of *radio buttons* with the same name. Only Morning has `required`. So you have to choose Morning.”
3. “There are three *checkboxes* with the same name. Only I accept the rules has `required`. Ticking any of the three is enough.”
4. “The shirt color is chosen in a *color* field. Adding `required` to it doesn’t add any requirement.”

Submit a verdict for each claim, with the quote, the section it’s in and a change to the case that would reverse your answer.

**For next time**, save the four verdicts and mark the one you’re least sure of.

## Compare (10 min)

Before opening the worked solution, write down in which row you expect to find a difference. In the practice field, enter your records for the three advisories, the table of computers and the four verdicts. Then compare. If something differs, find the first sentence you read differently. If everything matches, choose a quote and check that it’s on the page word for word.

> **Sources:** Mozilla, [MFSA 2026-111](https://www.mozilla.org/en-US/security/advisories/mfsa2026-111/), [MFSA 2026-115](https://www.mozilla.org/en-US/security/advisories/mfsa2026-115/), [MFSA 2024-51](https://www.mozilla.org/en-US/security/advisories/mfsa2024-51/) and [Impact key](https://www.mozilla.org/en-US/security/advisories/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). MDN contributors, [HTML attribute: required](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required), [CC BY-SA 2.5 or later](https://creativecommons.org/licenses/by-sa/2.5/). Pages accessed on December 22, 2026. The computers, the form and the instructions are our own.
