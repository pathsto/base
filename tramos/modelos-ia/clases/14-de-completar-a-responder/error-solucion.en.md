---
original: 9e3accfc9509
---
# What changed and what seemed to have changed

I would correct **B, E, G and I**.

**A is correct.** Everything is in a single line of text. The mark says that a document comes next, and the model can use that, but it does not separate it from the rest.

**B is false.** The row changed and the choice did not: `how` has 5 and `<assistant>`, 4. **Smallest test:** compare those two numbers. I would sign: “After training, the most likely one is still another question”.

**C is correct.** The row adds up to 5 + 2 + 4 = 11. The proportion of `<assistant>` is 4/11, about 0.364. B and C look at the same row with two ways of choosing.

**D is correct.** Each example adds 1. With one more they tie at 5 and `how` wins, because it comes first. With two, 6 beats 5.

**E is false.** A draft without capital letters is one of the possible outputs. The same result can happen if the order weighed a lot and something else came out this time. It does not show why it came out or what will happen with another email. **Smallest test:** repeat the request and change the email. A single draft in capital letters refutes it; none coming out does not prove it either. I would sign: “Yesterday it did not follow the order. Another time it may follow it”.

**F is correct.** The assistant only writes drafts. That limit does not depend on what the model does with the order. E and F talk about the same email: E relies on yesterday's result and F, on the permission.

**G is false.** The table looks only at `<assistant>`, and there `little` has 3 and `plenty`, 1. It answers `little` to any question. **Smallest test:** look at the `<assistant>` row. I would sign: “For the fern it answers `little`, and according to its example that is wrong”.

**H is correct.** It separates the two questions: the votes say what people liked, the label says what is true.

**I is false.** The most voted one is the one about the sun. Adjusting towards the most voted makes the false one more likely. **Smallest test:** compare 12 with 8 and see which one gets rewarded. I would sign: “The one about the sun will come out more often. Before adjusting, it has to be compared with the label”.

## What to look at

B takes a change in the row for a change in the output. G assumes the table saw the plant. E draws a rule from a single result. I assumes that adjusting with votes leads towards what is true.

The email, the tables and the notes are our own.
