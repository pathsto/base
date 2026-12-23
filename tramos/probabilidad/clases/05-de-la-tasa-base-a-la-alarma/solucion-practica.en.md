---
original: c4da2cbb1cc7
---
# Compare your tables

The calculations were redone with a program. A difference in the last decimal is fine. A different total is fine too, if your boxes keep the same proportions. Your predictions don’t have to match anything: they’re there to show what you expected.

## 1. The breathalyzers

With 20,000 drivers, the smallest total that gives whole numbers:

| | Drunk | Sober | Total |
|---|---|---|---|
| **Alert** | 20 | 999 | 1,019 |
| **No alert** | 0 | 18,981 | 18,981 |
| **Total** | 20 | 19,980 | 20,000 |

- **The zero box** is the false negatives, because the example says the device never fails to detect a drunk person.
- **True alerts:** 20 out of 1,019, or 2.0%. With 100,000 drivers it’s 100 out of 5,095, the same 2.0%.
- **The 49.95** is 5% of the 999 sober people there are in 1,000 drivers. In the table for 20,000 it corresponds to the 999 false positives: 49.95 × 20. It isn’t a mistake in the article. It’s an average per 1,000 drivers.
- **If they stop people who are weaving,** the 1 in every 1,000 no longer holds, since it was for drivers chosen at random. You’d need to find out how many people are drunk among those who drive that way. It’s reasonable to expect more, but the example doesn’t say how many. You can also question whether the 5% is the same in that group.

The most common mistake here is to answer 95%. That number tells you how many sober people the device doesn’t get wrong. The question is about the people with an alert.

## 2. The smoke alarm

First neighborhood, with 10,000 apartments:

| | Fire | No fire | Total |
|---|---|---|---|
| **Goes off** | 95 | 396 | 491 |
| **Doesn’t go off** | 5 | 9,504 | 9,509 |
| **Total** | 100 | 9,900 | 10,000 |

95 out of 491 alerts are true: 19%.

Second neighborhood. With 10,000 apartments there would be 9.5 true alerts, so it’s better to use 100,000:

| | Fire | No fire | Total |
|---|---|---|---|
| **Goes off** | 95 | 3,996 | 4,091 |
| **Doesn’t go off** | 5 | 95,904 | 95,909 |
| **Total** | 100 | 99,900 | 100,000 |

95 out of 4,091 alerts are true: 2.3%.

**The comparison, with 100,000 apartments in both neighborhoods:**

| | Goes off and there’s a fire | Goes off and there’s no fire | True |
|---|---|---|---|
| First neighborhood | 950 | 3,960 | 19% |
| Second neighborhood | 95 | 3,996 | 2.3% |

The true alerts drop to a tenth. The false ones hardly move, because in both neighborhoods almost all the apartments have no fire. That’s why the percentage falls so much. It doesn’t fall to exactly a tenth, which would be 1.9%, because the total number of alerts goes down too: from 4,910 to 4,091. If you predicted “close to a tenth,” your reasoning was good. If you predicted it would stay the same because the alarm is the same, go back to reading 2.

**What the calculation assumes.** Two of these, or others like them:

- That the neighborhood’s records are complete and that this year is similar to that one.
- That the alarm behaves the same way in both neighborhoods. If people in one of them cook with the door open more often, the 4 out of every 100 may change.
- That each apartment goes in only one box.

**The neighbor.** One possible answer: “It’s true that in your neighborhood most alerts are false: out of 4,091 apartments where it went off, only 95 had a fire. But that same alarm went off in 95 of the 100 that had one. To decide, you still need to compare what each mistake costs: getting up to look at some toast, and not finding out about a fire. The table alone doesn’t say you should take it down.”

The answer has to accept the number without jumping from there to taking it down or to saying it’s definitely worth having. This is a fictional case: don’t use these calculations to ignore a real alarm.

## 3. A sentence for the committee

The competition team, 500 people:

| | Injured | Not injured | Total |
|---|---|---|---|
| **Alert** | 180 | 30 | 210 |
| **No alert** | 20 | 270 | 290 |
| **Total** | 200 | 300 | 500 |

180 out of 210 is 86%: the first number in the draft is worked out correctly. The questionnaire’s two percentages come from here too: it flags 90 out of every 100 people with an injury and 10 out of every 100 without one.

The recreational groups, 5,000 people:

| | Injured | Not injured | Total |
|---|---|---|---|
| **Alert** | 45 | 495 | 540 |
| **No alert** | 5 | 4,455 | 4,460 |
| **Total** | 50 | 4,950 | 5,000 |

45 out of 540 is 8%.

One possible note:

> In the competition team, 86 out of every 100 people flagged had an injury. That figure is correct and holds for that team, where 40 out of every 100 were injured. In the recreational groups injuries are much rarer: 1 out of every 100. If the questionnaire behaves the same way, we expect about 540 alerts, and about 45 of those people will have an injury: 8 out of every 100. We’re assuming it catches and makes mistakes in the same proportion as in competition, and that hasn’t been tested. Going from 86 down to 8 doesn’t mean the questionnaire has got worse or that it’s useless. To decide, we still need to know how much it costs to examine 540 people and what happens to the 5 injured people who get no alert.

Your note can use other words. Five things can’t be missing: the 86 holds only for the first group, the base rate changes, you expect about 8 out of every 100, you’re assuming both percentages stay the same, and this isn’t enough to conclude whether the questionnaire is worth using.

If you looked for a flaw in the questionnaire, that’s understandable: the draft draws attention to the tool. What changed is the group.

> **Source.** Original worked solution. Part 1 uses the data from [Falacia de la frecuencia base](https://es.wikipedia.org/w/index.php?title=Falacia_de_la_frecuencia_base&oldid=170569549), by Wikipedia contributors, version of November 19, 2025, in Spanish, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), which gives 1.9627% for the same calculation. The [English edition](https://en.wikipedia.org/w/index.php?title=Base_rate_fallacy&oldid=1392870499) gives the same figure.
