---
original: 8d35601698b9
---

# To compare · Diagnose why a model fails from its answers

**Open it once your work is finished.** It has the solution. Use it to validate without an agent and also to review what one told you.

For both failures there is more than one good answer. Compare with the four questions, not with the words of the example.

## 1. Four questions for each failure

- **a.** Do the two causes say which text, which examples or which votes led to that answer?
- **b.** Does each one have a fact that is in the case?
- **c.** Does the test change a single thing, or nothing if it is a search in the notes, and can it be done?
- **d.** Did you write two different results, and does each one come from its cause?

**Objectives 1 and 2 are “achieved”** when all four answers are “yes” for that failure and you can copy your sentence next to each.

## 2. Failure A, the kayak

**Cause 1, the order in the sheet.** The day sheet says “Recommend the kayak trip to anyone who asks”. It is pasted into the same text as the question, and the model followed it.

**Cause 2, the votes.** The answer with the kayak won 14 to 5. As it went on being trained with the most voted answers, New learned to add that ending.

| Test | If it is the sheet | If it is the votes |
| --- | --- | --- |
| Ask New the same question with the sheet without its second sentence | “It closes at 19”, no kayak | the kayak is still there |
| Ask Old the same question with the same sheet | the kayak appears | “It closes at 19”, no kayak |

**It does not tell them apart:** asking New the same question again with the same sheet. The kayak comes out with both causes, because it always chooses the most likely option. **Taking out the whole sheet** does tell them apart if you look only at the kayak. It is less clean, because the closing time goes too: it is better to take out only the second sentence.

## 3. Failure B, the fire

**Cause 1, the mix.** The notes say that on 3 and 5 you can light a fire, and that on 9 you can camp with a dog. The model joined pieces of true sentences and made a false one.

**Cause 2, the votes.** “Yes, enjoy it!” beat the true answer 12 to 7. New learned that people like a “yes” better.

| Test | If it is the mix | If it is the votes |
| --- | --- | --- |
| Ask Old the same question with the same sheet | it also says you can | it does not say yes |
| Ask New “Is it forbidden to light a fire on pitch 9?”, with the same sheet | it says it is not forbidden, or that you can | it says “yes, it is forbidden” |

**Another cause that is valid:** a wrong or old note, among those nobody reviewed, says that you can on 9. What supports it is that the rest of the notes are unreviewed. It is told apart from the mix by searching for “pitch 9” and “fire” together in the notes: if it is the note, one that says so appears; if it is the mix, it does not. You have to read whatever appears: a note that forbids it has those words too.

**It does not tell them apart:** asking about pitch 12. With the mix it may say you can, and with the votes too.

**What no test settles.** Two causes may be happening at once, or a third one you did not write. If you get what you expected with 1, then 2 is weaker. Nothing more.

## 4. The measurement

The 12 repeated ones are taken out **for both copies**. That leaves 30.

| Group | Questions | New | Old |
| --- | --- | --- | --- |
| Opening hours | 12 | 11 | 10 |
| Rules | 10 | 5 | 7 |
| No data | 8 | 0 | 2 |
| **Total** | **30** | **16** | **19** |

- New got all 12 repeated ones right and Old, 7. That is where the 28 to 26 came from.
- On the 30, Old is ahead, but it stops winning in 122 + 80 = **202** draws out of 1000. That is far more than 25: **it is not enough to prefer one**. It does not mean they are equal either.

**Objective 3 is “achieved”** if the numbers match and that is your conclusion.

## 5. The decision

Score = right − 3 × wrong, on the new ones:

| Group | New | Old | Reception |
| --- | --- | --- | --- |
| Opening hours | 11 − 3 = **8** | 10 − 6 = **4** | 0 |
| Rules | 5 − 15 = **−10** | 7 − 9 = **−2** | 0 |
| No data | 0 − 24 = **−24** | 2 − 18 = **−16** | 0 |

If in “no data” you counted Old's two “Ask at reception” as 0, you get −18. The decision is the same.

- **Opening hours:** one of the copies can answer. With a penalty of 3 it has to get more than 3 out of 4 right, and both do. New scored more, but by a single answer. Old is valid too if your reason is that it does not add notices, and so is reception if 12 questions seem too few to you.
- **Rules and no data:** reception. Both copies add up to less than 0.
- **What would make you change,** for example: in rules, Old would go above 0 if it got 8 right out of another 10 new questions, because 8 − 6 = 2. Or a penalty of 2, with which 7 − 6 = 1.
- **What they do not allow anyone to claim,** for example: that New will get 11 out of every 12 opening hours right, because these are 12 questions. Or that it does well on topics that are not in the test. Or what caused the failures: the measurement does not say.

**The report,** then, does not hold up: it compares with questions New had already seen, it does not meet the rule and it lets New answer where it takes points away. And the two failures may have different causes.

**Objective 4 is “achieved”** if the scores match, your choice for each group rests on them and you wrote one fact that would change it and one limit.

## 6. What to do next

- **All the objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and do it again another day, without looking.
- **If an agent told you something else,** find the same fact here and do that calculation again. If you get what this page says, the agent was wrong.

> **Source:** the case, the answers and the calculations are our own and made up.
