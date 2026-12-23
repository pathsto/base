---
original: faf1518dbb1e
---
# Where the point ends up

Fictional case. A robot hands out labels. To receive the next one, it has to be on C3 facing the right edge of the sheet. The request says it starts on B4 facing up, goes forward one square, turns 90 degrees to its right and goes forward one square. Does that leave it ready to receive the label?

## A board that does not turn

Draw five columns, A to E from left to right, and five rows, 1 to 5 from top to bottom. The letter goes first: B4 is in the second column and the fourth row. Keep the sheet still. Up, down, left and right in the record are the edges of the sheet.

| Row | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | A1 | B1 | C1 | D1 | E1 |
| 2 | A2 | B2 | C2 | D2 | E2 |
| 3 | A3 | B3 | C3 | D3 | E3 |
| 4 | A4 | B4 | C4 | D4 | E4 |
| 5 | A5 | B5 | C5 | D5 | E5 |

These are our own rules for every square track in this class:

- **Forward**: move the token one square towards its point without changing its heading. There are no diagonals. If it would leave the board, leave it where it is, mark that instruction as impossible and stop the test. It does not count as a completed route.
- **Turn right** or **turn left**: a quarter turn (90 degrees) on the spot. The side is the token’s. If it points down, its right is on the left of whoever is looking at the sheet. To check it, point the token up, mark its right edge with a dot and turn it to face down. See which side the dot ended up on.
- Carry out one instruction at a time, in the written order. Passing through the goal does not end the trip: the strip has to be finished. Unless the request demands a final heading, only the arrival square matters.

## The test sheet

Before moving, write the whole strip. My prediction is C3 facing right: from B4 I have to go up one row and then move one column to the right. Now I follow the paper, not my intention.

| Instruction | Square after it | Point |
| --- | --- | --- |
| Start | B4 | Up |
| Forward | B3 | Up |
| Turn right | B3 | Right |
| Forward | C3 | Right |

Yes, it is ready. The row for the turn is not extra. If I skipped it when copying because it says B3 again, the last forward move would lead to B2. Keeping both the square and the point explains why the robot leaves B3 towards C3 and not towards B2.

When you test another version, put the token back on the starting square with its original point. If you change the strip halfway through, the result no longer matches what you wrote.

Adapted from [Kidbots, Steps 2 to 5 and 8 to 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Smaller board, individual token, our own routes and tests.
