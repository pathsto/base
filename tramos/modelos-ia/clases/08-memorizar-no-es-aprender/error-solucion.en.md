---
original: 3798a7858351
---
# What each number measures

I would correct **K, O, Q and R**.

**J is correct.** The 6 notes are compared one by one with the 20. There are similar sentences, such as “tom keeps the old map in the drawer” and “tom keeps the blue book on the big table”, but none is the same.

**K is false.** 0.91 is the surprise on the notes the model has already counted. On the new ones, three words is the worst of the three: 3.07 against 2.20 with one. Smallest test: read the same row in the unseen column. I would sign: “Three words is the best at repeating the training text; for new notes, the best of these three is one”.

**L is correct.** With no counts, what is left is 0.01 / (0.01 × 28), which is 1/28. Twenty-eight equal parts add up to 1.

**M is correct.** It goes up from 3.01 to 3.44. The extra does not change what was counted: it changes how much it weighs. With rows of one or two counts, adding 28 to the total covers them up.

**N is correct.** 3.07 − 0.91 = 2.16 and 3.96 − 3.44 = 0.52. The three-word table is the same in both cases.

**O is false.** 14 of the 25 predictions at the station are words the model did not have. That fails even if it has not copied anything. Smallest test: measure the unknown ones and the others separately, as in part 5 of the practice. I would sign: “At the station there are missing words and new combinations; with this data I do not know how much is due to memorizing”.

**P is correct.** 5.22 is greater than 4.81. With three words most of the contexts have no row (18 out of 25), and the model gets closer to the even split. O and P talk about the same measurement: P compares it with a reference and O gives it a cause without proof.

**Q is false.** They are not the same words: now 17 of the 54 are `<unknown>`, against 2, and there are 14 options instead of 28. Smallest test: count the unknown ones with each rule. On the 37 predictions that are still known words, measured separately, the surprise goes up from 0.98 to 1.61. I would sign: “With the minimum at 5 the task is easier; 1.67 and 2.20 are not comparable”.

**R is false.** Without the 2 unknown ones there are 52 predictions left. The two that were removed cost a lot. Smallest test: count how many numbers go into the average. I would sign: “On the 52 known words the surprise is 2.00; on all 54, 2.20, with 2 unknown ones”.

## What to look at

K reads the wrong column. Q and R change what is measured and compare anyway. O has the numbers right and the cause unproved. Before comparing two surprises, ask three things: on which text, with which vocabulary and over how many predictions.

The cases and the calculations are our own.
