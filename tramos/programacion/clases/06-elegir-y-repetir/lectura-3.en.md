---
original: d0fdb0f7e8df
---
# Where each path ends

In class 3 you drew networks with points and lines. A flowchart is a graph too: each line of the sheet is a point and each arrow says what can come next. Here the arrows go one way only.

The diagram shows every path the paper **allows**. The test sheet shows which one a trip **took**. To review a sheet you need both. A trip can finish in four ways:

| Ending | What you see on the test sheet |
| --- | --- |
| **It does the job** | It reaches the end and is left as requested |
| **It ends without doing the job** | It reaches the end, but on another square or with another point |
| **It is cut short** | An impossible instruction appears before the end |
| **It never ends** | It returns to a situation that already happened |

The last one needs a reason, because nobody can write down infinitely many rows. The **situation** is the line about to be read, the square and the point. If all three repeat and nobody touches the board, the answer will be the same, so will the next instruction, and everything that already happened happens again. There you can stop writing. Repeating only the square is not enough: with another point, what follows may be different.

“Repeat 2 times” does not go round forever, because the number is already written. So if the sheet uses “Repeat”, also write down how many rounds are left: that is part of the situation. If that number changed, repeating line, square and point does not prove that the trip never ends.

## A sheet to sign

Fictional case. A cart is in corner A1 facing up. It has to be taken out of there to a neighboring square. The sheet says:

```
1  While you cannot go forward:
2      Turn right
3  Forward
4  End
```

On the first board there is a box on B1. On the second there are boxes on B1 and A2. You are asked for one signature that covers both.

Draw the diagram. Decide what you would sign and defend it on paper with one test sheet per board. Keep your decision. In the check, the sheet comes back in another corner.

## To take with you

- “If” asks once and chooses a single part. “While” asks before each round and may not carry out any.
- Reaching the end and doing the job are two different checks.
- To claim that a trip never ends, show two rows with the same line, the same square and the same point. If the sheet uses “Repeat”, the number of rounds left must be the same too.
- A sheet with questions has several paths. Test at least one start for each arrow and another in which “While” answers no from the beginning.

Adapted from [Kidbots, Steps 2 to 5 and 8 to 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Smaller board, individual token, our own boxes, questions, sheets and tests.

The drawing of points and connections is adapted from [Levin ©2013–2019, Graph Theory](https://discrete.openmathbooks.org/dmoi3/ch_graphtheory.html). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: the points are lines of a sheet and the connections have a direction. The four endings are our own classification.
