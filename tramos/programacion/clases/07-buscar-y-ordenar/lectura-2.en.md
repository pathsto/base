---
original: ef2f7ca8c3d6
---
# Sorting one card at a time

Fictional case. The cards arrive in a face-down **deck**, one on top of another. Next to it you build a face-up **row**, which starts empty. At the end, all the cards have to be in the row, from smallest to largest. If there are equal ones, they go together.

```
1  While there are cards in the deck:
2      Take the first card from the deck: it is the new one
3      Put your finger at the end of the row
4      While there is a card to the left of your finger and it is greater than the new one:
5          Move your finger to the other side of that card
6      Put the new one where your finger is
7  End
```

This is the **sorting sheet**. There is one repetition inside another: for each new card, your finger may move several times. Line 4 asks two things. If there is no card to the left of your finger, the answer is no and nothing is compared.

```mermaid
flowchart TD
  accTitle: Diagram of the sorting sheet
  accDescr: From Start you go to the question Are there cards in the deck? With no you reach End. With yes you take the new card, put your finger at the end and ask whether there is a card to the left and it is greater. With yes the finger moves to the other side and you return to that question. With no you put the new card down and return to the first question.
  ini([Start]) --> p{"1. Are there cards in the deck?"}
  p -- no --> fin([7. End])
  p -- yes --> t["2 and 3. Take the new one. Finger at the end"]
  t --> q{"4. Is there one to the left and is it greater?"}
  q -- yes --> d["5. Move your finger"]
  d --> q
  q -- no --> c["6. Put the new one"]
  c --> p
```

## The deck 6, 2, 9, 4

| New card | What I compare | Row on returning to line 1 | Left in the deck |
| --- | --- | --- | --- |
| | | empty | 4 |
| 6 | nothing | 6 | 3 |
| 2 | 6 | 2, 6 | 2 |
| 9 | 6 | 2, 6, 9 | 1 |
| 4 | 9, 6, 2 | 2, 4, 6, 9 | 0 |

That is 0 + 1 + 1 + 3 = 5 comparisons. With the 4 I ask about the 9 and the 6, which are greater, and also about the 2. That last answer is no and it stops my finger: it counts too.

If the card on the left is **equal** to the new one, it is not greater. The finger stops and the new card goes to the right of its equal.

## Complete the reason

The invariant of line 1 has two parts: **the row is sorted** and **it has all the cards that have left the deck**. Copy and complete on paper:

- It holds at the start because ____.
- It is kept because, when the finger stops, the cards left on its right are all ____ than the new one, and those on the left, if any, are ____.
- When the deck is empty, the two parts together say that ____.

What decreases is still missing. Here there are two repetitions, so you need two quantities. In the outer one the cards in the deck go down. Find which one goes down in the inner one and write it.

A trap: “sorted” does not mean “in its final place”. After the third round the row was 2, 6, 9. Look at where the 6 ended up.

In technical writing this procedure is called **insertion sort**.

Adapted from Wikipedia contributors, [Ordenamiento por inserción](https://es.wikipedia.org/w/index.php?title=Ordenamiento_por_inserci%C3%B3n&oldid=172584751), introduction, in Spanish, and [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), “Algorithm” and “Relation to other sorting algorithms”. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, a finger and cards instead of positions, our own sheet, diagram and example.
