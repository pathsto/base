---
original: 0e3aa96989da
---
# One reason for all the cases

There are two questions that tests do not answer: whether something **always** holds and how much work it will take when there is **more** data. Both are studied in Logic. You do not need to have done that stage here.

## The strip: it starts and it goes on

With one, two, three and four folds there are 1, 3, 7 and 15 creases. The rule “add two” gives 1 and 3, and falls at the third. The rule “double plus one” got all four right. Will it get the fifth?

Counting again does not answer the question. Looking at **where** the creases appear does. If the strip has 7 creases, it is split into 8 stretches: there is always one more stretch than creases. The new fold goes through the middle of each stretch and leaves a crease in each one. To the 7 that were there, 8 are added. With any number the same happens: the ones that were there, plus that number and one more. Double plus one.

Now this sentence: **“creases plus one” is 2 multiplied by itself as many times as there are folds**. It is defended in three steps:

| Step | What you have to show | In the strip |
| --- | --- | --- |
| **It starts** | It holds in the first case | One fold leaves 1 crease, and 1 + 1 = 2 |
| **It goes on** | If it holds in any one case, it holds in the next | The creases become double plus one. “Creases plus one” becomes exactly double |
| **So** | It holds from the first one on | With six folds: 2 × 2 × 2 × 2 × 2 × 2 = 64, that is, 63 creases |

This is called **induction**. It is the same defense you made with the invariant of a loop: it holds before the first round, each round keeps it and that is why it holds on the way out. For a loop one more thing is missing: showing that it ends.

The first two steps are both needed. Try “creases plus one is a multiple of 3”. The step “it goes on” is fine: double a multiple of 3 is one too. But it does not start: with one fold it gives 2. The sentence never holds.

## The corridor: how much work

Fictional case. You have to put 5 chairs in a corridor, at 1, 2, 3, 4 and 5 meters from the stack. We count only the meters on the way there, carrying.

- **One at a time**, it is 1 + 2 + 3 + 4 + 5 = 15 meters.
- **With a trolley** that takes them all and leaves each one in its place, it is 5 meters.

Both ways leave the chairs the same. What changes is the work, and above all how it grows:

| Chairs | With a trolley | One at a time |
| --- | --- | --- |
| 5 | 5 | 15 |
| 10 | 10 | 55 |
| 20 | 20 | ____ |

When the chairs double, the trolley travels double. One at a time, it grows in another way: you will complete the last row yourself. To avoid adding everything up there is a shortcut: 1 + 2 + … + 10 is half of 10 × 11. If you write the sum and below it the same one backwards, each column gives 11, and there are 10 columns.

Doing something **once per item** is not the same as **starting over with each item**.

## Complete the reason

Same corridor. Someone calculates: “With 10 chairs I walked 55 meters. With 20 it will be 110”.

Copy and complete: “The first 10 chairs add up to ____ meters. Number 11 is at ____ meters and number 20, at ____. The 10 new ones add up to ____ meters, so they do not cost the same as the first ones because ____”.

Keep your answer for the check.

> **Source:** the steps of induction adapt [Inducción matemática](https://es.wikipedia.org/w/index.php?title=Inducci%C3%B3n_matem%C3%A1tica&oldid=175294315), in Spanish, and the link with loops, [Loop invariant](https://en.wikipedia.org/w/index.php?title=Loop_invariant&oldid=1374771716), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and our own examples.
