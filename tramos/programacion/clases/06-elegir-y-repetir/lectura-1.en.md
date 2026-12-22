---
original: a13daaeba3d2
---
# One question, two ways out

Fictional case. A cart starts on B3 facing up. If B2 is free, it has to end on B2. If there is a box on B2, it has to go around it and end on C3. Whoever writes the sheet does not know what the cart will find. Can a single sheet be written?

## What you already knew and two additions

The board is the one from the previous class: columns A to E from left to right, rows 1 to 5 from top to bottom. **Forward** moves one square towards the point. **Turn right** and **turn left** are quarter turns on the spot. An impossible instruction stops the test.

- **Boxes.** A square with a box is taken. You cannot enter it, just as you cannot leave across the edge.
- **Questions.** The cart can answer “can you go forward?” The answer is **yes** when the square in front of it exists and is free. Asking does not move or turn the token.

## The sheet

```
1  If you can go forward:
2      Forward
3  Otherwise:
4      Turn right
5      Forward
6  End
```

This is **pseudocode**: instructions in ordinary words, with a fixed form so that they can be read in only one way. Indented lines depend on the line above them. Line 2 is carried out only with a yes. Lines 4 and 5, only with a no. When their part is over, both cases continue on line 6.

My prediction is B2 facing up if there is no box and C3 facing right if there is one. Now I follow the paper. I also write down each answer.

| Line | B2 free | B2 with a box |
| --- | --- | --- |
| Start | B3, up | B3, up |
| 1 | Yes | No |
| 2 | B2, up | Not read |
| 4 | Not read | B3, right |
| 5 | Not read | C3, right |
| 6 | End | End |

The sheet works for both boards. On each trip **only one** of the two parts is carried out. After going forward to B2 I do not move down to line 4 “because it comes next on the paper”: that part belongs to the other answer.

## The same plan, drawn

In a **flowchart**, the oval marks the start or the end, the rectangle an instruction and the diamond a question. Two arrows leave the diamond, one for each answer. The numbers are those of the lines on the sheet: line 3, “Otherwise:”, has no box because it is the no arrow.

```mermaid
flowchart TD
  accTitle: Diagram of the sheet with one question
  accDescr: From Start you go to the question Can you go forward? With yes the cart goes forward and reaches End. With no it turns right, goes forward and reaches the same End.
  ini([Start]) --> p{"1. Can you go forward?"}
  p -- yes --> a["2. Forward"]
  p -- no --> g["4. Turn right"]
  g --> b["5. Forward"]
  a --> fin([6. End])
  b --> fin
```

Up to the previous class your strips were a **sequence**: one instruction after another, always the same ones. With “If… Otherwise…” you added a **decision**, also called selection: the paper is the same and the path depends on the answer. In many programming languages, “If” is written `if` and “Otherwise”, `else`.

Adapted from [Kidbots, Steps 2 to 5 and 8 to 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Smaller board, individual token, our own boxes, questions, sheets and tests.

The names sequence and selection, and the shapes in the diagram, are adapted from Wikipedia contributors, [Programación estructurada](https://es.wikipedia.org/w/index.php?title=Programaci%C3%B3n_estructurada&oldid=174866044), “Estructuras de control”, and [Diagrama de flujo](https://es.wikipedia.org/w/index.php?title=Diagrama_de_flujo&oldid=176593217), “Formas comunes”, both in Spanish. English editions: [Structured programming](https://en.wikipedia.org/w/index.php?title=Structured_programming&oldid=1389427829) and [Flowchart](https://en.wikipedia.org/w/index.php?title=Flowchart&oldid=1387504295). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, three shapes out of all the existing ones and our own example.
