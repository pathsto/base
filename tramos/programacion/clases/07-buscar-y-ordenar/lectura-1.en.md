---
original: 8edd1205d26b
---
# What lets you say “it is not there”

Fictional case. There are four cards face down in a row: 8, 3, 11 and 6. They are not in order, and the person searching does not know it. Someone asks for the 11 and then for the 5.

```
1  While there are face-down cards:
2      Turn over the first face-down card
3      If it equals the one you want:
4          Write “it is there” and its place
5          End
6  Write “it is not there”
7  End
```

This is the **search sheet**. It uses the three forms you already know: sequence, decision and repetition. It has two lines that say End, and the trip is over at the first one it reads.

Each time you compare the number on a card with another number, you count **one comparison**. Asking whether there are cards left does not count.

## I follow it with the 5

I predict “it is not there”, with four comparisons. I write one row each time I am about to read line 1.

| Face-up cards | Face-down cards | Comparisons |
| --- | --- | --- |
| none | 4 | 0 |
| 8 | 3 | 1 |
| 8, 3 | 2 | 2 |
| 8, 3, 11 | 1 | 3 |
| 8, 3, 11, 6 | 0 | 4 |

In the last row the answer to line 1 is no. I go on to line 6: “it is not there”. With the 11 the trip is shorter: I find it in place 3, with three comparisons, and I finish on line 5.

## Two things to look at in the table

**What stays true.** This sentence holds in all five rows: “the one I want is not among the face-up cards”. At the start it holds because no card is face up. After that it is kept, because I only return to line 1 if the new card was different. A sentence that holds every time the question of a repetition is about to be read is called a **loop invariant**, or invariant for short. The cards change state in every round. The sentence is still true.

**What decreases.** The face-down cards go down by one in every round and cannot be fewer than zero. With four cards there are at most four rounds. The sheet ends.

Each one does a part. What decreases guarantees that the sheet reaches an End. If I reach line 6, line 1 answered no: there are no face-down cards left. The invariant adds that the one I want is not among the face-up cards. So it is not in the row. Without the invariant I could not sign. Without something that decreases, I would not know whether I will get there.

## The small cases

- **Empty row.** The first answer is no. I write “it is not there”, with zero comparisons.
- **A single card.** I make one comparison, whether or not it is the one I want.
- **Repeated cards.** In the row 4, 7, 7, if I look for the 7, the sheet writes place 2 and ends. It does not say whether there is another one.

The card-by-card search and the reason for claiming that something is not there are adapted from Wikipedia contributors, [Algoritmo de búsqueda](https://es.wikipedia.org/w/index.php?title=Algoritmo_de_b%C3%BAsqueda&oldid=168530372), “Búsqueda secuencial”, in Spanish. The definition of invariant is adapted from [Loop invariant](https://en.wikipedia.org/w/index.php?title=Loop_invariant&oldid=1374771716), introduction. The quantity that decreases is adapted from [Loop variant](https://en.wikipedia.org/w/index.php?title=Loop_variant&oldid=1348317423), introduction. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, cards instead of an array, our own sheet and examples.
