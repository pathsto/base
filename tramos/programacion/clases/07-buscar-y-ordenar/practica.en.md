---
original: 57e06350b4d6
---
# Cards on the table

**Allowed help: none.** Paper, pencil, the seventeen slips from the opening and the two sheets of the class. All cases are fictional.

Decks are written from top to bottom and rows from left to right. “Sorted” means from smallest to largest, with equal ones together. 5a and 5b are worth the same.

**Before moving a card**, write the result you expect, how many comparisons, and what would make you change your mind. **When checking**, write one row each time you are about to read line 1: what is in each place, how many comparisons you have made and whether the invariant is still true. A comparison is a pair of numbers you look at. Looking at them once is enough to know whether one is less than, equal to or greater than the other: it counts as one, even if the sheet asks two questions about that pair.

If you correct a sheet, keep the old one and test again from the beginning. Close each section with something your tests do not show.

## 1. Searching (30 min)

The face-down row is 7, 5a, 12, 5b, 3.

- Follow the search sheet for the 12, for the 5 and for the 10. Then test it with an empty row and with a row that has only the 5a, looking for the 5 and looking for the 8.
- Write another sheet that notes **all** the places where the card you want is, or “it is not there” if there are none. Write its invariant and test it with the 5 and with the 10.
- Write a third sheet for rows that are already sorted. It has to say “it is not there” without turning over everything when that is possible. Test it with the row 2, 5a, 5b, 9, 14, looking for the 5, the 7 and the 20.
- Find a search in which that third sheet gives a wrong answer, in an unsorted row. Say which part of the reason falls.

**To pick up again:** keep the three sheets with their tests. Gather all the slips.

## 2. Sorting (45 min)

The deck is 9, 4, 5a, 12, 5b, 1.

- Follow the sorting sheet. After each round, copy the row, what is left in the deck and the comparisons for that card.
- Test it with an empty deck and with one that has a single card. Which lines are read in each case?
- Change line 4: instead of “it is greater than the new one”, write “it is greater than or equal to the new one”. Follow that version with the short deck 4, 9, 5a, 5b or, if you want to check it in full, with the six-card one.
- Two offices want to use the changed version. The first one only asks for the row to end up sorted. The second one also asks for records with the same number to stay in the order in which they left the deck. Give a verdict for each one.
- Write the defense of the invariant of the original sheet in three sentences: why it holds at the start, why each round keeps it and what it guarantees at the end.

**To pick up again:** leave the two sheets and your three sentences in view. In the next section you will review other people’s sheets.

## 3. What decreases (35 min)

A classmate proposes the **bottom sheet**:

```
1  While there are cards in the deck:
2      Take the first card from the deck: it is the new one
3      If the row is empty or the last card in the row is not greater than the new one:
4          Put the new one at the end of the row
5      Otherwise:
6          Put the new one at the very bottom of the deck
7  End
```

- Test it with the deck 3, 6, 8 and with the deck 6, 3, 8. Decide whether each trip ends and show the proof.
- The classmate says: “The deck goes down, so it ends.” Point out the round that contradicts this. Then describe all the decks with which the sheet does end.

Another classmate works on a face-up row, with the **neighbors sheet**:

```
1  While there are two neighboring cards with the left one greater than the right one:
2      Choose one such pair and swap the two cards
3  End
```

- Follow it with the row 4, 2, 5a, 1. Then repeat it choosing other pairs. Write down how many swaps you made each time.
- To defend that it ends, two quantities have been proposed. **First:** how many pairs of **neighbors** are the wrong way round. **Second:** how many pairs of cards, neighbors **or not**, are the wrong way round. Calculate both at each step of the row 3, 1, 2. Decide which one works and explain why it goes down by one each time you swap two neighbors. Think about what happens to that pair and to the pairs they form with the rest of the row.

**To pick up again:** keep the quantity you chose. Go back to the sorting sheet for the next section.

## 4. Doubling (40 min)

Copy the table. On the first pass, fill it all in with your predictions, in light pencil.

| Cards | Searching for one that is not there | Sorting an already sorted deck | Sorting a reversed deck |
| --- | --- | --- | --- |
| 4 | | | |
| 8 | | | |
| 16 | | | |

- Check the rows for 4 and 8 with slips 1 to 8, by running the sheets. Use only the 5a.
- Work out the row for 16 **without** running it. Write the reason for each number.
- In each column, compare each count with twice the previous one and with four times the previous one. Write what you would say to someone who thinks that “twice the cards is twice the work”.
- Shuffle slips 1 to 8 and sort them. Before starting, write between which numbers the count has to fall.
- The deck 4, 3, 2, 1 costs 6. Find another deck with those four cards that also costs 6.
- Sorting two decks of 8 separately, both reversed, does not cost the same as sorting one reversed deck of 16. Explain where the difference comes from.

**To pick up again:** mark the corrected table and leave visible the prediction that failed, if there was one. Use a clean sheet for the last job.

## 5. The tray of records (25 min)

In a doctor’s office there is a tray with records 2, 5a, 9, 14, 11, 16, in that order. Record 12 arrives. An employee proposes saving work: they use the tray as the row, put only the 12 in the deck and follow the sorting sheet. They run the test and show the result: “The 12 ended up between the 11 and the 16, and no record was lost. Approved for every day.”

Authorize it, reject it or set a condition. Hand over the procedure you would sign, with your evidence, its cost in comparisons and its limit.

**To pick up again:** keep the signed verdict before opening the solutions. Write down what you expect the solution to confirm or contradict.

Adapted from Wikipedia contributors, [Ordenamiento por inserción](https://es.wikipedia.org/w/index.php?title=Ordenamiento_por_inserci%C3%B3n&oldid=172584751) and [Algoritmo de búsqueda](https://es.wikipedia.org/w/index.php?title=Algoritmo_de_b%C3%BAsqueda&oldid=168530372), “Búsqueda secuencial”, in Spanish. The version for sorted rows is adapted from [Búsqueda lineal](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_lineal&oldid=158255513), “En una lista ordenada”, in Spanish; the English edition is [Linear search](https://en.wikipedia.org/w/index.php?title=Linear_search&oldid=1379509240). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: paper cards, our own sheets, decks, tests and jobs.
