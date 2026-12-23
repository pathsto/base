---
original: c41d939572d9
---
# To compare your searches

Your words can be different. Check whether you looked where the error would show and whether the decision comes from what you found.

## 1. The two paragraphs

1. We look for what we'd expect to see if our explanation were true. We leave aside what would happen if it were false.
2. A “yes” to “is it odd?” says it's odd, and a “no,” that it's even. With “is it even?” the same happens the other way around. **Both tell you the same.** What changes is that the first one expects a “yes.” After “it's odd,” 3 is still possible, and so are 1, 5 and all the other odd numbers.
3. That preferring them isn't, on its own, a bias: “in itself is not a bias.” It gives the reason right away: those questions can tell you a lot.
4. When it combines with other things. In real life there are many facts and they're mixed, and something in favor of any idea almost always turns up. Then the search confirms what you already believed, whether it's true or not.

If you predicted it would say it's always a mistake, the sentence in point 3 contradicts you.

## 2. The outage

| Sentence | In favor | Against | Decision |
|---|---|---|---|
| A. The whole network at once | “swiftly took these 19 locations offline.” Also, “it hit all of our spines.” | 03:56, a first location. 06:17, the busiest ones, without the MCPs. 06:27, the MCPs. The plan was in stages (“stepped rollout”). | I correct it |
| B. Finding the cause took longer than undoing | At 06:51 they were still verifying the cause. | From 06:27 to 06:58, 31 minutes. From 06:58 to 07:42, 44 minutes. | I correct it or drop it |
| C. The change caused it | It started when the change reached the MCPs. Once it was undone, they came back. When the fixes were overwritten, the problem reappeared at times. The report shows how the new order of the rules left those data centers disconnected. | I looked in the timeline and in the technical part. At 03:56 the change reached one location and didn't affect any. The report explains it: they used the earlier design there. | I keep it |

**A, corrected:** “They applied the change in stages. The new data centers were all left for the last step, and that's why they didn't see the error earlier.” “Process” puts it this way: “not include an MCP data center until the final step.”

Look at your two numbers. After five minutes of looking in favor, A already had two sentences from the report. Both are real and they fit. That's why they convince. The second technical paragraph also names the stages (“steps,” “stepped rollout”). If you saw that while looking in favor, you already had a fact against it. The timeline is a few lines above and is enough to correct it. Notice too that one part survives: in those 19 data centers, the change did go in during a single step.

**B, corrected:** “Undoing the change took longer than finding the cause, and it was delayed because some engineers overwrote others' fixes.” If you counted from 06:32, when they declared the incident, finding the cause took 26 minutes and the result is the same. Those minutes made the outage longer too: what falls is the comparison. Dropping it is also valid, if you said the comparison was the sentence's main point. One confusing fact is that the engineers had trouble reaching the affected data centers. It sounds like it's in favor. The report presents it as a difficulty in **undoing** the change.

**C stays.** It was the first explanation and it held up. The 03:56 entry looks like a blow against it: the change arrived and nothing happened. When you read the whole sentence, the fact is about another design, and the technical part explains what the change did in the new data centers. That isn't a patch made up to save it: it's in the report, with the lines of the change. About 06:17, the report doesn't say whether there was any effect, and it puts the start at 06:27. If you noted that as a gap, that's fine.

If you dropped C because it seemed too easy, look for the fact that led you there. Being suspicious without a fact isn't looking for evidence against it either.

**The limit.** All the facts come from the company that had the outage. We didn't see the equipment's logs, which are the data its programs save on their own, or a measurement made from outside. C is kept “according to the report.”

## 3. Your explanation

There's no single answer. Review it with this table:

| It's fine if… | Correct it if… |
|---|---|
| Each search says what you'd see if you were wrong. | It only says what you'd see if you're right. |
| The other explanation could be true. | You put it there to lose. |
| What you decided comes from what you found. | You decided before looking. |
| “I don't know yet” comes with what's left to check. | “I don't know yet” stands alone. |

**With the wifi (fictional case).** My explanation: the microwave. Another: more people connect in the afternoon. If it isn't the microwave, the wifi would also be slow on an afternoon with the microwave unplugged and in another room. Unplugging it without moving it isn't enough: it could be blocking the signal. By contrast, asking whether anyone lost the connection while heating food easily finds cases in favor: it's slow all afternoon, whoever is eating.

## 4. The club's scoreboard (fictional case)

- **The readings go against it.** The big rise is from February to March: 230 kWh. The scoreboard was installed on April 2. **It couldn't have caused a rise that was already there.** From March to April there are 10 kWh more.
- **What the member says carries little weight.** The meter spins faster with everything that's on, and on a tournament day there are lights, a snack bar and people. Nobody knows how much of it was the scoreboard.
- **What the seller says carries little weight too**, even though it goes against your idea. There's no number, and it suits the seller to say so. If you accepted it because it agrees with the readings, notice that you asked more of the member.
- **The minutes bring another explanation.** The freezers started on March 5 and the rise is in March. It fits. It still has to be measured: one thing coming after another isn't enough.

**Decision:** I drop the explanation of the rise. I don't know how much the scoreboard uses. The 10 kWh don't say, because other things may have changed from one month to the next. “I correct it” is also valid, if your new version says March's rise wasn't because of the scoreboard.

> The bill went up in March and the scoreboard arrived in April, so it didn't cause that rise. In March the two freezers started running. It may be because of that, and we haven't measured it yet. Before selling anything, I suggest reading the meter over a few hours with the freezers plugged in and everything else off. Then, the same number of hours with the freezers and the scoreboard. The difference gives us an idea of how much the scoreboard uses.

If you ended up at “the scoreboard uses nothing,” you went further than the facts. If you suggested unplugging the freezers to measure, check first what happens to the food. Measuring another way is valid too, for example with a plug-in meter, if it tells you how much the scoreboard uses on its own.

> **Source:** the brief quotations and the times are from [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman, without an open license. The quotation in point 1 is from [Confirmation bias](https://en.wikipedia.org/w/index.php?title=Confirmation_bias&oldid=1392627802), by the Wikipedia community, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The tables, the decisions and the cases belong to this class.
