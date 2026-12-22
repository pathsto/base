---
original: 80205517c171
---
# How to compare the sheets

Fictional cases. In the records, each pair of square and point shows how the token was left. Other sheets are possible: compare the request, the ending and the rows of your test, not only the words.

## 1. From the strip to the sheet

```
1  Repeat 4 times:
2      Forward
3  Turn right
4  Repeat 4 times:
5      Forward
6  End
```

```
1  While you can go forward:
2      Forward
3  Turn right
4  While you can go forward:
5      Forward
6  End
```

| Start, facing up | With “Repeat” | With “While” |
| --- | --- | --- |
| A5 | Does the job: E1 right | Does the job: E1 right |
| A3 | Cut short on A1, at the third forward move | Does the job: E1 right |
| C4 | Cut short on C1, at the fourth forward move | Does the job: E1 right |

The test from A5 does not tell the sheets apart. The other two do.

The sheet with “While” works from all 25 squares. With no boxes, the first “While” answers no only in row 1, without changing columns. The turn leaves the point to the right. The second one answers no only in column E, without changing rows. That is E1. In each repetition there are at most four forward moves, so both end. The reason relies on starting facing up: from A5 facing down it ends on A5.

A box on C1 is enough: A5 up → A4 → A3 → A2 → A1 up → A1 right → B1 right. The answer on B1 is no and it reaches the end on B1. Any box placed on the route works. A box off the route changes nothing.

## 2. A crossing with a box

```
 1  If you can go forward:
 2      Forward
 3      Forward
 4  Otherwise:
 5      Turn right
 6      Forward
 7      Turn left
 8      Forward
 9      Forward
10      Turn left
11      Forward
12  End
```

- **Light blue.** C4 up → C3 up → C2 up. It does the job.
- **Gray.** C4 up → C4 right → D4 right → D4 up → D3 up → D2 up → D2 left → C2 left. It does the job.
- **Red.** C4 up → C4 right. Line 6 is impossible and the test is cut short on C4. The no on line 1 led to a part that takes column D to be free without asking.

**The copy is not the same thing.** “Otherwise” uses the answer that was already given. “If you cannot go forward” asks again, with the cart perhaps in another place. On the light blue and gray boards the path is the same. On the green one, the original sheet ends on C2 and does the job. The copy goes forward to C2, asks again, finds the box on C1 and starts the detour: C2 right → D2 right → D2 up → D1 up. The next forward move goes over the edge and the test is cut short on D1. I reject the copy.

For the red board I ask again after the first turn:

```
 1  If you can go forward:
 2      Forward
 3      Forward
 4  Otherwise:
 5      Turn right
 6      If you can go forward:
 7          Forward
 8          Turn left
 9          Forward
10          Forward
11          Turn left
12          Forward
13      Otherwise:
14          Turn left
15          Turn left
16          Forward
17          Turn right
18          Forward
19          Forward
20          Turn right
21          Forward
22  End
```

On the red board: C4 up → C4 right → C4 up → C4 left → B4 left → B4 up → B3 up → B2 up → B2 right → C2 right. There are three paths to the end: yes (light blue), no and yes (gray), no and no (red). I did not test every board. With boxes on C3, D4 and B4 it is cut short on C4, and with boxes on C3 and D3 it is cut short on D4.

## 3. The rounds

Two arrows leave line 1: yes goes to line 2 and no goes to the end. From 2, yes goes to 3 and no goes to 5. The arrows that leave 3 and 5 return to 1.

- **Goal on A1.** The first answer is no: it is already at the goal. It does the job without moving.
- **Goal on E4.** A1 → B1 → C1 → D1 → E1, a turn to face down, E2 → E3 → E4. It does the job with seven forward moves and one turn.
- **Goal on C3.** It goes along the edge: from A1 to E1, to E5, to A5 and back to A1. There it turns and faces right, about to read line 1. It is the same situation as at the start, after 16 forward moves and 4 turns. It never ends.

The sheet reaches the 16 squares on the edge and none of the 9 inside. The test with C3 covers all nine: as long as the goal is not on the edge, the path is the same, because the answer on line 1 is always yes.

From C3 facing up it goes through C3, C2 and C1 and then continues along the edge. C3 and C2 change groups: now 18 goals are reached. The first repeated situation is C1 facing right, about to read line 1. It does not match the start: the cart joins the rounds and never returns to C3.

## 4. Surrounded

It fails with all four boxes: C3 up → C3 right → C3 down → C3 left → C3 up. It returns to line 1, with the same square and the same point. In the diagram there is an arrow to line 3, but this trip never gets the answer that opens it.

```
1  Repeat 3 times:
2      If you cannot go forward:
3          Turn right
4  If you can go forward:
5      Forward
6  End
```

As soon as the point faces a free square, the remaining rounds do nothing.

- **No boxes.** It does not turn. It ends on C2 facing up.
- **B3 as the only way out**, with boxes on C2, D3 and C4. Three turns: C3 right → C3 down → C3 left. It goes forward and ends on B3.
- **Four boxes.** Three turns. On line 4 the answer is no and it reaches the end on C3 facing left.

Three is the minimum. With two rounds, if the only way out is B3, the cart is left facing down against the box on C4 and reaches the end without doing the job. With four it also does the job, but one round is extra: the fourth turn happens only when it is surrounded. In that case the cart is back on C3 facing up, as at the start, and it still ends: at the start there were four rounds left and now there are none. The situation is not the same.

If you wrote questions inside one another, without “Repeat”, the board that forces the last turn is the same one: boxes on C2, D3 and C4, with B3 as the only way out.

In the sheet above, every path reaches the end because “Repeat” has its number written down and the only forward move is behind a question that confirms it is possible. Reaching the end does not say whether it got out or stayed surrounded: to know that, you have to look at the square.

## 5. Three good tests

I reject the sheet. The question on line 1 protects the first forward move. Nobody asks before the second.

| Start | Sheet as delivered | With a single “Forward” |
| --- | --- | --- |
| A3 | Does the job | Does the job |
| B3 | Reaches E3 and is cut short | Does the job |
| C3 | Does the job | Does the job |
| D3 | Reaches E3 and is cut short | Does the job |
| E3 | Does the job, no forward moves | Does the job, no forward moves |

From D3: answer yes → E3 → line 3 is impossible. The cart was left on the goal, but the test was cut short before the end. A photo of the arrival does not show that difference. The three starts the team chose are four, two and zero squares away from the goal: always in pairs.

```
1  While you are not at the goal:
2      Forward
3  End
```

Now the question comes after every forward move. The five starts are tested, and they are all the ones the request allows. The signature covers the clear row: with a box on D3, the cart that starts on A3 is cut short on C3.

Adapted from [Kidbots, Steps 2 to 5 and 8 to 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Smaller board, individual token, our own boxes, questions, sheets and tests.
