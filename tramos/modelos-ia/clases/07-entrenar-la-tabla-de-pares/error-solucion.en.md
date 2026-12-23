---
original: bcbca629c72c
---
# What scores say and what they do not

I would correct **B, D, F and H**. The outputs are from Python 3.14.3.

**A is correct.** `2 ** 4.1` divided by `2 ** 3.1` is 2: what matters is the subtraction. 0.667 is twice 0.333.

**B is false.** The `0.0` is rounding. Without rounding, the probability is about 0.000038: some 4 times in every 100,000 draws after `with`. It is rare, but possible. **Smallest test:** `print(probabilities(scores["with"])["tea"])`. I would sign: “This table almost never chooses `tea` after `with`, but it can”.

**C is correct.** In the counted table that pair is worth 0, and halving 1 never reaches 0. In the trained one it is worth more than 0, so the surprise is a large number. B and C talk about the same pair, and only C tells 0 from “almost 0”.

**D is false.** The seven scores of `with` are 5 points higher than in the first run. There is still 1 point between `milk` and `lemon`, and the row gives 0.667 and 0.333 again. **Smallest test:** calculate the row with the scores in the note, or run with `start = 5`. I would sign: “Both runs give `lemon` the same probability. The scores differ by 5 because they started differently”.

**E is correct.** No pair starts with `<end>`, so no nudge changes the surprise and the seven scores stay equal. 1/7 is 0.143.

**F is false.** The score goes down, but that of `milk` goes down more: from 4.1 to 2.05. The difference shrinks from 1 to 0.5 and the row becomes more even. `lemon` **goes up** from 0.333 to 0.405, and `milk` goes down from 0.667 to 0.573. **Smallest test:** divide the seven scores by 2 and calculate the row. I would sign: “With temperature 2, `lemon` goes up and `milk` goes down”.

**G is correct.** Each pass takes away another 0.1. With 200 passes, the probability is about 0.000000037. The rounded output still shows `0.0`.

**H is false.** After `milk`, `and` followed once and `<end>` followed once. Counted, that gives 0.5 and 0.5. If one of the scores gets ahead of the other, the average surprise of that row goes up, and the program does not keep that nudge. **Smallest test:** run with 200 passes; both are still at 3.6. I would sign: “The tie is what the text shows”.

**I is correct.** Adding the same to the whole row `with` leaves its probabilities as they were. The other rows were not touched.

## What to look at

D and F read a score alone, without the others in its row. B takes what shows on screen for the stored value. H assumes that more passes always change something. A and I also talk about scores, but they look at differences.

The text and the notes are our own.
