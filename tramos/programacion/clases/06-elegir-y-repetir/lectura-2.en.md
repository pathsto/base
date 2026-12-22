---
original: 9b407ddb6530
---
# Asking again

Fictional case. A cart faces right in row 3, with no boxes. It has to reach the edge and end up facing down. It can start in any column. Counting the forward moves in advance does not work: from A3 there are four and from D3 there is one.

```
1  While you can go forward:
2      Forward
3  Turn right
4  End
```

**While** asks **before** each round. With a yes, the indented lines are carried out and you go back to line 1 to ask again. With a no, they are skipped and you continue below, on line 3. That is a **repetition**, also called iteration or a loop. In many languages, “While” is written `while`.

I start on C3 facing right. I predict two forward moves and E3 facing down.

| Line | Answer or instruction | Square | Point |
| --- | --- | --- | --- |
| Start | | C3 | Right |
| 1 | Yes | C3 | Right |
| 2 | Forward | D3 | Right |
| 1 | Yes | D3 | Right |
| 2 | Forward | E3 | Right |
| 1 | No | E3 | Right |
| 3 | Turn right | E3 | Down |
| 4 | End | E3 | Down |

There were two forward moves and three questions. The last question is the one that opens the way out.

```mermaid
flowchart TD
  accTitle: Diagram of the sheet with a repetition
  accDescr: From Start you go to the question Can you go forward? With yes the cart goes forward and an arrow returns to the same question. With no it turns right and reaches End.
  a["2. Forward one square"]
  p{"1. Can you go forward?"}
  ini([Start]) --> p
  p -- yes --> a
  a --> p
  p -- no --> g["3. Turn right"]
  g --> fin([4. End])
```

Begin at the **Start** oval and follow the arrows: the first thing you meet is the question, before any forward move. The difference from “If” is in one arrow. After going forward, “If” carries on; “While” returns to the diamond.

## Complete the reason

Now the cart starts on E3 facing right. It is already against the edge. Do the test sheet from the beginning and finish this sentence on paper: “The sheet also works from E3 because the first answer is ____ and so line 2 ____.”

Then change the first word: on line 1 write “If you can go forward”. Predict from C3 and from D3. Write down for which of the two starts you would not notice the change, and why that test on its own would mislead you.

## When the number is known

If the request fixes the number, you can write “Repeat 2 times:” and indent what is repeated. It asks nothing: it does two rounds and carries on. If in some round the cart cannot go forward, the test stops as with any impossible instruction.

Adapted from [Kidbots, Steps 2 to 5 and 8 to 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Smaller board, individual token, our own boxes, questions, sheets and tests.

The name iteration is adapted from Wikipedia contributors, [Programación estructurada](https://es.wikipedia.org/w/index.php?title=Programaci%C3%B3n_estructurada&oldid=174866044), “Estructuras de control”, in Spanish. English edition: [Structured programming](https://en.wikipedia.org/w/index.php?title=Structured_programming&oldid=1389427829). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own example.
