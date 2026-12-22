---
original: a5ad2cf9aaf2
---
# Notes from four trips

Fictional cases. The notebook has **four wrong notes**. The usual board and the questions of this class were used. An impossible instruction stops the test.

**Warehouse trip.** It starts on B4 facing up. There is a box on B1.

```
1  While you can go forward:
2      Forward
3  Turn right
4  If you can go forward:
5      Forward
6  End
```

**Plant nursery trip.** It starts on D2 facing down. The goal is D5. There are no boxes.

```
1  While you are not at the goal:
2      Forward
3  End
```

**Gallery trip.** It starts on C3 facing up. There are no boxes.

```
1  While you can go forward:
2      Turn right
3  End
```

**Workshop trip.** It starts on A2 facing right. There is a box on C2.

```
1  If you can go forward:
2      Forward
3  Otherwise:
4      Turn right
5  Forward
6  End
```

- **J.** In the nursery, if the cart started already on the goal, it would go forward once and the test would be cut short there.
- **K.** In the warehouse, the cart ends on C2 facing right.
- **L.** In the gallery, the trip reaches the end, because the diagram has an arrow from the question to the end.
- **M.** In the warehouse, if the box were removed, the cart would end on C1 facing right.
- **N.** In the nursery, if the cart started on C2 facing down, the trip would never end.
- **O.** In the workshop, the instruction on line 5 is carried out only when the answer on line 1 is no.
- **P.** In the gallery, after four turns the line, the square and the point repeat.
- **Q.** In the warehouse, the question on line 1 is answered three times.

Write down your verdict for each note before moving the token. Then run the tests. For each error, quote the row that refutes it and write a note you would sign. For each correct note, point out which row backs it. Keep your verdict before opening the solution.

Adapted from [Kidbots, Steps 2 to 5 and 8 to 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Smaller board, individual token, our own boxes, questions, sheets and tests.
