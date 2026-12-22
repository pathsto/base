---
original: ab4f8a3fbfa8
---
# How to compare your tests

Fictional cases. Other sheets are possible. Compare what yours promises, which sentence it keeps and which quantity goes down, not only the words.

## 1. Searching

| Row | Wanted | Result | Comparisons |
| --- | --- | --- | --- |
| 7, 5a, 12, 5b, 3 | 12 | it is there, place 3 | 3 |
| 7, 5a, 12, 5b, 3 | 5 | it is there, place 2 | 2 |
| 7, 5a, 12, 5b, 3 | 10 | it is not there | 5 |
| empty | any | it is not there | 0 |
| 5a | 5 | it is there, place 1 | 1 |
| 5a | 8 | it is not there | 1 |

**All the places.**

```
1  While there are face-down cards:
2      Turn over the first face-down card
3      If it equals the one you want:
4          Note its place
5  If you noted no place:
6      Write “it is not there”
7  End
```

Invariant: “the noted places are exactly those of the face-up cards equal to the one I want”. With the 5 it notes 2 and 4. With the 10 it writes “it is not there”. Both times it makes five comparisons: it can no longer stop when it finds the first one.

**Sorted row.**

```
 1  While there are face-down cards:
 2      Turn over the first face-down card
 3      If it equals the one you want:
 4          Write “it is there” and its place
 5          End
 6      If it is greater than the one you want:
 7          Write “it is not there”
 8          End
 9  Write “it is not there”
10  End
```

In 2, 5a, 5b, 9, 14: the 5 is in place 2, with two comparisons. For the 7 it stops at the 9, with four. For the 20 it turns over all five: the shortcut does not always save work.

In the row 7, 5a, 12, 5b, 3, looking for the 5, that sheet turns over the 7 and writes “it is not there”. That is false. It is still true that the card you want is not among the face-up ones. What falls is the reason for ruling out the face-down ones: “all those that follow are greater” needs the row to be sorted. Looking for the 3 shows the same thing. With the 12, on the other hand, the sheet answers correctly in this row, because there is no greater card before it. That success does not save the sheet.

## 2. Sorting

| New card | Comparisons | Row | Left in the deck |
| --- | --- | --- | --- |
| 9 | 0 | 9 | 5 |
| 4 | 1 | 4, 9 | 4 |
| 5a | 2 | 4, 5a, 9 | 3 |
| 12 | 1 | 4, 5a, 9, 12 | 2 |
| 5b | 3 | 4, 5a, 5b, 9, 12 | 1 |
| 1 | 5 | 1, 4, 5a, 5b, 9, 12 | 0 |

Total: 12. With the empty deck, lines 1 and 7 are read. With a single card, lines 1, 2, 3, 4, 6, 1 and 7 are read. In both cases there are zero comparisons and the row does the job.

**The short deck 4, 9, 5a, 5b.** The original sheet ends as 4, 5a, 5b, 9 with 0 + 1 + 2 + 2 = 5 comparisons. With “greater than or equal to”, the 5b also goes to the other side of the 5a and stops at the 4: it makes three. The row ends as 4, 5b, 5a, 9 and the total goes up to 6. If you tested the changed version with the deck of six, the row is 1, 4, 5b, 5a, 9, 12 and the total goes from 12 to 13.

- **First office: authorized.** The row is sorted and no card is missing. It gives the result requested, although it may make some extra comparison when there are equal cards.
- **Second office: rejected.** The 5a left the deck before the 5b and ended up after it. The original sheet does comply: the finger stops when it finds an equal card.

**The three sentences.** At the start, the empty row is sorted and nothing has left the deck. In each round the new card goes in with all the greater ones on its right and, if there is one left on its left, that one is not greater: the row is still sorted and gains exactly the card that left the deck. At the end, the deck is empty, so the row has all the cards, sorted.

## 3. What decreases

**Bottom sheet.** With 3, 6, 8 it ends: all three move to the row. With 6, 3, 8 it does not end:

| On reading line 1 | Row | Deck |
| --- | --- | --- |
| Start | empty | 6, 3, 8 |
| First round | 6 | 3, 8 |
| Second | 6 | 8, 3 |
| Third | 6, 8 | 3 |
| Fourth | 6, 8 | 3 |

The last two rows are the same situation: same line, same row and same deck. Nothing else affects what comes next, so it repeats forever. The second round contradicts the classmate: the deck had two cards and still has two. A quantity that goes down **sometimes** does not guarantee an ending.

The sheet ends only if the deck was already sorted, with equal cards allowed, or empty. Suppose that a card has a greater one before it. If the greater one enters the row, the smaller one can no longer enter. If the greater one does not enter, that is because the last one in the row is greater still, and it is the one that will not be able to enter. In both cases a card keeps going back to the bottom and the deck is never empty. Notice that “the row is sorted” holds all the time and that no card is lost: each one is in the row or in the deck. A true invariant does not prove that the sheet ends.

**Neighbors sheet.** The row 4, 2, 5a, 1 is always sorted with four swaps, whichever pairs you choose. One path is 2, 4, 5a, 1 → 2, 4, 1, 5a → 2, 1, 4, 5a → 1, 2, 4, 5a.

| Row | Neighbors the wrong way round | Pairs the wrong way round, neighbors or not |
| --- | --- | --- |
| 3, 1, 2 | 1 | 2 |
| 1, 3, 2 | 1 | 1 |
| 1, 2, 3 | 0 | 0 |

The first quantity did not go down in the first swap. It does not work. The second one does: swapping two neighbors changes only the order between those two. As for the others, each one stays on the same side. That pair was the wrong way round and no longer is, so the count goes down by **exactly one**. It cannot go below zero, and the sheet ends. On leaving there are no neighbors the wrong way round, so the row is sorted.

## 4. Doubling

| Cards | Searching for one that is not there | Already sorted | Reversed |
| --- | --- | --- | --- |
| 4 | 4 | 3 | 6 |
| 8 | 8 | 7 | 28 |
| 16 | 16 | 15 | 120 |

- **Searching:** one comparison per card. It doubles exactly.
- **Already sorted:** one per card, except the first. It is one above double: twice 3 is 6 and it gives 7; twice 7 is 14 and it gives 15.
- **Reversed:** 0 + 1 + 2 + … + 15 = 120. It goes past four times the previous one: 4 × 6 = 24 and it gives 28; 4 × 28 = 112 and it gives 120.

I would say that it depends on the sheet and the deck. “Twice” is right for the search. With the reversed deck, doubling the cards more than quadruples the comparisons.

Your shuffled deck of eight has to fall between 7 and 28, because each card after the first makes at least one comparison and at most one with each card in the row. A count of 7 or of 28 is valid too.

**Another deck that costs 6:** for example, 3, 4, 2, 1. The 4 is compared with the 3, the 2 with both and the 1 with all three. There are eight such decks: each new card has to be the smallest or the second smallest of those that have left the deck. With the second smallest, the finger stops only at the last one that remained.

**Two decks of 8.** They cost 28 + 28 = 56 and give two rows, not one. That leaves 120 − 56 = 64 comparisons. They are those of each card in one half with each card in the other: 8 × 8.

## 5. The tray of records

I do not approve it as it is. The result is 2, 5a, 9, 14, 11, 12, 16. It is not sorted: the 14 was left before the 11. The neighbors of the 12 are fine and looking at them is not enough.

The sheet compared the 12 with the 16 and with the 11, and stopped. It has no way of finding out about the 14, because it trusts that the row was already sorted. That is the first part of the invariant and here **it did not hold at the start**. Each round keeps the order only if it finds it there.

Starting with a row that is not empty is not the problem. With a sorted tray, the proposal works and makes between one and six comparisons for six records. I would set a condition: check the tray first.

- **With a check beforehand.** I compare each record with its neighbor. There are five pairs, and 14 greater than 11 shows up. If there were none the wrong way round, I would use the tray as the row.
- **If the check fails,** I put them all in the deck and start with the empty row. With the deck 2, 5a, 9, 14, 11, 16, 12 there are 0 + 1 + 1 + 1 + 2 + 1 + 3 = 9 comparisons, on top of those in the check. It ends as 2, 5a, 9, 11, 12, 14, 16.

It is also valid to always put everything through the complete sheet, with no check beforehand: it costs more when the tray was fine and does not depend on what someone else did. My signature holds as long as nobody moves the records between the check and the addition.

Adapted from Wikipedia contributors, [Ordenamiento por inserción](https://es.wikipedia.org/w/index.php?title=Ordenamiento_por_inserci%C3%B3n&oldid=172584751), [Algoritmo de búsqueda](https://es.wikipedia.org/w/index.php?title=Algoritmo_de_b%C3%BAsqueda&oldid=168530372) and [Búsqueda lineal](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_lineal&oldid=158255513), in Spanish. Which decks reach the highest count comes from [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), “Best, worst, and average cases”. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, our own sheets, decks, tests and counts.
