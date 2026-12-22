---
original: ce5019d3fffe
---
# What if the deck is twice as big?

Counting comparisons lets you talk about work without a stopwatch. A fast person and a slow one take different times with the same deck, but if they follow the same sheet they make the same comparisons.

## Same size, different count

Fictional cases. These decks have four cards and are sorted with the sorting sheet.

| Deck, from top to bottom | Comparisons per card | Total |
| --- | --- | --- |
| 1, 2, 3, 4 | 0 + 1 + 1 + 1 | 3 |
| 6, 2, 9, 4 | 0 + 1 + 1 + 3 | 5 |
| 4, 3, 2, 1 | 0 + 1 + 2 + 3 | 6 |

The first card is never compared. Each of the others makes **at least one** comparison and **at most as many as there are cards in the row**. That is why, with four cards, no deck goes below 3 or above 6. “Sorting four cards costs 5” says nothing until you explain which deck it was.

In the deck that comes in reverse order, each new card is smaller than all those in the row. The finger always reaches the beginning: each card is compared with **all** the previous ones.

## Decide before counting

Now the decks have eight cards. Without running the sheet, write three numbers and the reason for each:

- Searching for a card that is not there, in a row of four and in a row of eight.
- Sorting a deck of eight that was already sorted.
- Sorting a deck of eight that came in reverse order.

Next to each count, write whether doubling the cards doubled the work, came close to doubling it or made it grow more than that. Defend the one for the reversed deck in words: how many cards is the last one to arrive compared with? Keep the sheet. Other sizes appear in the check.

In Logic the same question is asked about walks through a graph: how much the count grows when what you go through grows.

## To take with you

- An invariant is a sentence that holds every time the question of a repetition is about to be read. You defend it in three steps: it holds at the start, each round keeps it, and on leaving it says something useful.
- To guarantee that a sheet ends, show a whole-number quantity that goes down in **every** round and cannot go down forever.
- Ending and sorting are different promises. “The row is sorted” is not enough either if a card was lost.
- When a deck doubles, the count may double or grow much more. Say which sheet you used, which deck it was and what you counted.

The counts for the sorted deck and the reversed deck are adapted from Wikipedia contributors, [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), “Best, worst, and average cases”. The one for the search, from [Búsqueda lineal](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_lineal&oldid=158255513), “Análisis”, in Spanish; the English edition is [Linear search](https://en.wikipedia.org/w/index.php?title=Linear_search&oldid=1379509240). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, exact counts instead of notation and our own decks.

That doubling the list doubles the maximum number of comparisons in the search is adapted from the *Computer Science Field Guide*, Computer Science Education Research Group, University of Canterbury, [“Searching”](https://github.com/uccser/cs-field-guide/blob/7e323930cf6f0786b8c2aee2da88f1e526284f4e/csfieldguide/chapters/content/en/algorithms/sections/searching.md). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and cards instead of boxes.
