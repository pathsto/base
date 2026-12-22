---
original: 44d68968fdbf
---
# A reference reconstruction

Compare what supports what. The words may be different.

## 1. What is known and what you're asked to accept

The report takes as known that the search service went down. It asks you to accept **why**: that it was because of two factors together.

If you wrote “the search service went down” as the conclusion, you took the fact being explained. Nobody disputes it.

## 2. The card

| | Line | Sentence |
|---|---|---|
| P1 | When a search fails because the word isn't in the corpus, the program loses a resource. | 1 |
| P2 | The new sonnet had a word that didn't appear in any earlier work. | 2 |
| P3 | That was the word people were searching for. | 2 |
| P4 | The load was exceptionally high. | 1 |
| P5 | Under normal conditions, crashes from that leak are so few that nobody notices. | 3 |
| IC [implicit] | That day, a huge number of searches triggered the leak. | |
| C | The cascading failure was due to the combination of the exceptional load and the leak. | 1 |

- P1 + P2 + P3 + P4 → IC
- IC + P4 + P5 → C

Both arrows are still missing an implicit premise. They're in part 3.

Sentence 1 contains the conclusion and two premises. That's why it isn't enough to say “the first one is the conclusion and the other two are the premises.”

Splitting it this way is our reading: the report states a cause, it doesn't write out an argument. If you left the load and the leak only inside the conclusion, check whether your card still shows where each one comes from.

P5 shows that the leak alone, on an ordinary day, doesn't bring the service down. That's half of what it takes to speak of a combination.

If you didn't write the intermediate conclusion, your card may still be right. Check whether you explained how to get from “a rare word” to “many failures.”

## 3. What's implicit

| Candidate | If it were false… | Decision |
|---|---|---|
| When people started searching, the sonnet wasn't in the corpus yet. | The word would have been found, and those searches wouldn't have triggered the leak. The first arrow falls. | It goes in. |
| Without the leak, the service would have withstood that load. | The load alone would have been enough to bring it down, and there'd be no need to speak of a combination. The second arrow falls. | It goes in. |
| Any new word brings down any search service. | The argument still stands: it's about this service and that day. | Left out, it says too much. |
| The search service is used in several countries. | Nothing changes. | Left out. |

The second one seems the weakest. P5 is about the leak without exceptional load, but the three sentences say nothing about the load without the leak. Choosing another is fine too if you show which arrow falls and which part of the text is missing.

Being weak doesn't make it false. It tells you what would need checking.

## 4. The timeline

| Line | Entry | What it doesn't prove |
|---|---|---|
| P1, the leak | 15:18. They find in the logs that a resource ran out and confirm in the code that the leak exists when someone searches for a word that isn't there. | That the leak alone is enough to bring the service down. |
| P4, the load | 14:53. Traffic increases 88 times. | That the service would have coped without the leak. |
| Implicit, the sonnet wasn't loaded | 14:53. The same entry notes that they didn't have it yet. At 15:10 they add it and start building the new index. | That every search was for that word. |
| Implicit, it would have coped without the leak | Not recorded. By 15:36 the new index is everywhere, but in those minutes they also change how traffic is distributed and the number of instances. | Which of the changes helped, or how much. |

## 5. The nursery

| | Line |
|---|---|
| P1 | When watering at noon, the meter shows 900 liters. |
| P2 | When watering at five in the morning, it shows 600. |
| P3 | The same beds are watered. |
| P4 [implicit] | With the 600 early-morning liters, the beds get all the water they need. |
| IC | At noon, 300 liters are lost per watering. |
| P5 | It doesn't make sense to pay for water that never reaches the plant. |
| C | It makes sense to move the watering to the early morning. |

- P1 + P2 + P3 + P4 → IC
- IC + P5 → C

**The final conclusion is at the start**, as a proposal. “Therefore” marks the intermediate one. If you wrote the 300 liters as the final conclusion, ask why the manager mentions them.

**The twelve seedlings stay out.** “Because” explains something both of them already accept, and the manager says she isn't disputing it. It doesn't support the change of time either: a hose that's shut off dries out plants at any hour.

**The question is a premise.** It claims that paying for that water doesn't make sense.

**The implicit premise to check first is P4.** Imagine that in the early morning the beds are left half watered. The three facts from the meter are still true, but the 300-liter difference is no longer lost water: it's water that was missing. The meter counts what goes out, not what reaches the plant.

“The same amount of water reaches the beds at both times” works too. It's more modest and supports the same arrow.

The second arrow has an implicit premise too: watering at that hour doesn't bring a cost that eats up the savings.

## Go back to the gate from the opening question

- P1. The gate got stuck twice this week.
- P2. Both times it had rained.
- P3 [implicit]. What fails in the rain is the sensor.
- C. It makes sense to replace the sensor.
- P1 + P2 + P3 → C

If what fails is the motor, P1 and P2 are still true and stop supporting the replacement of the sensor. “A new sensor would withstand the rain” works too.

> **Source:** our own solution. Parts 1 to 4 paraphrase the fictional appendix D of [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), by Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (eds.), [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). The split into premises, the implicit ones and the arrows are our reading; the book doesn't include them.
