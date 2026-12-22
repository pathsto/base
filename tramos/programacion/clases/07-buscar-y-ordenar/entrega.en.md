---
original: a32ea5957429
---
# The procedure you defend

## Back to the ten cards (8 min)

Fictional case. Copy your first answer before touching it. Turn it into pseudocode without improving it. Follow it with three decks: an empty one, one with two equal cards and one with four cards in reverse order. Write down how each trip ends and how many comparisons it makes.

- My first sheet said… Now I would hand over…
- I had thought that with twenty cards the work would be… Now I say… for this kind of deck…
- The test that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

## Present two sheets (12 min)

From the practice, choose one sheet that works and one that fails or never ends. For each one attach the numbered pseudocode, the prediction made before the test and the record with one row for each reading of line 1.

For the one that works, write:

- **the invariant**, with its three steps: it holds at the start, each round keeps it, what it says on leaving;
- **what decreases** in each repetition and why it cannot go down forever;
- **how many comparisons** it makes with two deck sizes and which kind of deck you are talking about.

For the one that fails, point out the row where the invariant breaks, the round in which nothing decreases or the card that was lost. Mark each decision as **backed**, **contradicted** or **without enough proof**. Close with a limit on what you can claim.

## Verification report (10 min)

- I did on my own… I consulted…
- For each result I expected… I checked it with… I observed… I corrected… This is still not proved…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after testing your first sheet

The sorting sheet of the class is one possible answer. With the empty deck it makes zero comparisons; with two equal cards, one; with four in reverse order, six. Other sheets also sort, for example finding the smallest of the remaining cards each time, or swapping neighbors for as long as needed. They may make a different number of comparisons: count those of yours.

With the sheet of the class, ten cards that are already sorted cost 9 comparisons and twenty cost 19. Ten in reverse order cost 45 and twenty cost 190. The person knows they have finished when the deck is empty, and can trust the row because the invariant was kept in every round.

Our own template and criteria. The sheet and its counts are adapted from [Ordenamiento por inserción](https://es.wikipedia.org/w/index.php?title=Ordenamiento_por_inserci%C3%B3n&oldid=172584751), in Spanish, and [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), by Wikipedia contributors. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: cards, our own sheet and counts.
