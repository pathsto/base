---
original: c6641b441aac
---
# A reference review

Your cases may be different. What has to match is which ones hold up, which don't and what's missing.

## 1. The book

1. What happens later can't be the cause of what happened before. So coming first gives **some** reason to suspect. The author says it isn't enough, not even close, to conclude that it's the cause.
2. Cucumber and carrots. The father says they've run out, and that isn't true.
3. An example of each:
   - “I washed the car and in the afternoon it rained. It rained because I washed it.” What breaks it: the rain was already on its way.
   - “Either we go by car or we don't go. The car is broken. We're not going.” The train is missing.

In the first one, your case has to leave the reasons alone: “maybe it didn't rain” doesn't break it. The second works the other way around: the conclusion follows, and what you show is that the list, which is one of the reasons, is incomplete.

## 2. The five explanations

Two hold up: 2 and 4.

| No. | Does it hold up? | Why | What's missing |
|---|---|---|---|
| 1 | No | With only that fact, another task could have been scheduled for the same time in those data centers, and the outage could have come from it. We're not saying that happened: the explanation doesn't rule it out. | Showing how the change produces the outage, or comparing with locations that didn't have that effect. |
| 2 | Yes | What happened from 06:58 on can't have started something that began at 06:27. | Nothing, if the times are right. |
| 3 | No | If you accepted the list, the conclusion would follow. But the list is incomplete: the review, the dry run or the plan for applying it in steps could have failed. | A reason to believe there are only two options, or direct evidence of carelessness. |
| 4 | Yes | It explains step by step how the change makes those data centers unreachable, and it adds a comparison. | Nothing, if the report describes the rules correctly. |
| 5 | No | The change being a cause doesn't stop the steps from having made the outage bigger. | Knowing whether the outage would have been just as big with different steps. |

**In 3, if you wrote “it follows, but the first reason hasn't been shown,” that's right.** It's another way of saying that the argument doesn't hold up.

**1 and 4 reach the same conclusion.** The difference is in the path. 1 has only the moment. If you wrote that such exact timing is a good sign, you're right: it supports the suspicion. It isn't enough to treat the cause as shown.

**2 also uses order**, and there it's enough, because it uses it to rule something out. It doesn't say the overwritten fixes did no harm: according to the report, they delayed the end.

**The names.** 1 is “after this, therefore because of this.” 3 is a false dilemma. 5 is single cause. In 3 you can also defend single cause, if you read it as “only one person was responsible.” It counts if you said what was left out.

## 3. What's missing, looked up in the report

| No. | Evidence | Lower conclusion | And the original? |
|---|---|---|---|
| 1 | It's in row D of the table. The report tells it in “Technical description.” | “The outage started when the change reached those data centers. It's a suspect.” | The report **supports it**. |
| 3 | It isn't in the report. It does say the change had been reviewed: “peer reviewed by multiple engineers.” | “It wasn't an attack. Carelessness is one of the possibilities left.” | **Not enough to know.** |
| 5 | “Process” says that a gap in how those data centers were updated “ultimately caused a broader impact.” “Automation” says that improving the steps would have reduced the impact: “significantly lessened the overall impact.” | “The change caused the outage. This reason says nothing about the steps.” | The report **contradicts it**. |

All three explanations fail, and three different things happen to their conclusions. That's why “it doesn't hold up” and “it's false” are kept apart.

**1 is true, according to the report, even though the argument is weak.** The report doesn't stop at the order: it shows the rules and explains why they stopped working. That's what explanation 4 does.

**In 3, be careful not to go to the other extreme.** Several people reviewing it doesn't prove that nobody was careless. The report talks about the company's own error and doesn't point to a person. You can also lower it to “it was the company's error”: that no longer comes from the two reasons, but from another part of the report, and you have to say so.

**5 can't be fixed by adding evidence.** The evidence there is goes against it. The *Change Request ticket* paragraph also works: it says the steps weren't small enough to catch the error earlier. What you should do is change the conclusion.

## 4. The milonga (a fictional case)

**Accepted: the music cuts out because the fan is turned on.** At first it looks like “after this, therefore because of this,” because it mentions Thursday. But the test adds what was missing: they turned just one thing on and off, three times, and the cut always followed it. If you rejected it because of its form, read again from “Yesterday we ran a test.”

**Not accepted: they installed it badly.** The list has two options and at least one more is missing: the sound system is fine, the fan is installed properly and the electrical circuit can't handle both together. Checking the sound system again doesn't help. The fan's installation is what needs checking.

**Not accepted: the electrical wiring has nothing to do with it.** The fan triggering the cut doesn't mean it's the only thing. Maybe both would work on another circuit.

**Not paying** relies on the second one, so for now it has no reasons behind it. That doesn't prove that everything has to be paid right away.

One possible message:

> On Saturday, let's hold the milonga with the fan off. Yesterday the music cut out all three times we turned it on, and with the fan off it played all afternoon. We don't know yet why it happens. It may be badly installed, or maybe the hall's circuit can't handle both things. Let's ask an electrician to check the fan and the circuit before using them together again. Until we have that check, let's tell the installer what happened and not accuse them. We'll decide on the payment with that result.

Paying them now, or finding another hall, also works if you say what you're basing it on. What the message **can't** do:

- accuse the installer as if it had been proven;
- promise that the music won't cut out on Saturday: the test lasted one afternoon;
- deny that the fan has something to do with it.

## Go back to the cracked pieces from the opening question

Both reasons are true and the conclusion doesn't follow. A case that breaks it: that week the kiln cooled down faster than at other times. It would help to fire identical pieces together, some with the old clay and some with the new. If only the new ones crack, and it happens more than once, the clay looks much more suspicious. Even so, “it's bad” says too much: maybe it needs a different firing.

> **Source:** our own solution. Point 1 summarizes [*Fundamental Methods of Logic*](https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Fundamental_Methods_of_Logic_%28Knachel%29), §2.3 and §2.4, by Matthew Knachel, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Points 2 and 3 paraphrase the [report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) by Tom Strickx and Jeremy Hartman, Cloudflare, with no open license, with short quotes.
