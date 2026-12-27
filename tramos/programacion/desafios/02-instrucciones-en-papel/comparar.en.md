---
original: 3e60e11e6587
---

Part 1 has tests for your sheet. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

## 1. Test your sheet

Follow **your** sheet, line by line, with these pairs. The piles go from top to bottom.

| Pair | Blue | Red | Row at the end |
| --- | --- | --- | --- |
| A | empty | empty | empty |
| B | empty | 4, 9 | 4, 9 |
| C | 4, 9 | empty | 4, 9 |
| D | 5 | 5 | 5, 5 |
| E | 1, 2 | 6, 8 | 1, 2, 6, 8 |
| F | 6, 8 | 1, 2 | 1, 2, 6, 8 |
| G | 3, 3, 7 | 1, 3, 9, 9 | 1, 3, 3, 3, 7, 9, 9 |

**Your sheet works** if in all seven pairs it reaches End, with no impossible orders or questions, with both piles empty and that row.

- If **B or C** fails, it compares or moves a photo without asking first whether there are any left.
- If photos are missing in **E or F**, the sheet ends when one pile runs out and forgets the other.
- If **D or G** fails, look at what it does when the two on top are equal.

Seven pairs do not prove that it works for all of them. Part 3 does that.

**Objective 1 is “achieved”** if your two tests also match what your sheet does, one has three photos or more in each pile and the other starts with an empty pile.

## 2. Two sheets that work

**Sheet 1.** It compares while there are photos left in both. Then it moves the rest.

```
1  While there are photos left in blue and there are photos left in red:
2      If the top blue photo is less than or equal to the top red photo:
3          Move the top blue photo
4      Otherwise:
5          Move the top red photo
6  While there are photos left in blue:
7      Move the top blue photo
8  While there are photos left in red:
9      Move the top red photo
10 End
```

**Sheet 2.** A single “While”, which asks about empty piles before comparing.

```
1  While there are photos left in blue or there are photos left in red:
2      If there are no photos left in blue:
3          Move the top red photo
4      Otherwise:
5          If there are no photos left in red:
6              Move the top blue photo
7          Otherwise:
8              If the top red photo is less than the top blue photo:
9                  Move the top red photo
10             Otherwise:
11                 Move the top blue photo
12 End
```

A test of sheet 1, with blue 2, 6, 7 and red 3, 6, 9:

| When reading | Blue | Red | Row | Comparisons |
| --- | --- | --- | --- | --- |
| line 1 | 2, 6, 7 | 3, 6, 9 | empty | 0 |
| line 1 | 6, 7 | 3, 6, 9 | 2 | 1 |
| line 1 | 6, 7 | 6, 9 | 2, 3 | 2 |
| line 1 | 7 | 6, 9 | 2, 3, 6 | 3 |
| line 1 | 7 | 9 | 2, 3, 6, 6 | 4 |
| line 1 | empty | 9 | 2, 3, 6, 6, 7 | 5 |
| line 6 | empty | 9 | 2, 3, 6, 6, 7 | 5 |
| line 8 | empty | 9 | 2, 3, 6, 6, 7 | 5 |
| line 8 | empty | empty | 2, 3, 6, 6, 7, 9 | 5 |

## 3. The reasons

**Why it ends.** The number of photos left between the two piles. In each round, of any “While”, one comes out and none go in. There cannot be fewer than zero.

**Objective 2 is “achieved”** if you named a quantity that goes down in **each** round of your sheet and said why it cannot go down forever. “The blue photos” does not work for sheet 1: there are rounds in which a red one comes out. “It ends because they run out” does not say why they run out.

**What is preserved.** “The row is in order, it has the photos that have already left the piles, and none of the ones left is smaller than the last one in the row”.

- **It is true at the start:** the row is empty and nothing has come out.
- **Each round preserves it.** The piles come in order, so the top one is the smallest in its pile. I move the smaller of the two on top: it is the smallest of all the ones that were left. It is not smaller than the last one in the row, because of the sentence above, and none of the ones that follow is smaller than it. If they are equal, it does not matter which one I move.
- **After the first “While”.** In sheet 1 at most one pile still has photos, and it is in order. Its photos are not smaller than the last one in the row, so they are added in order. In sheet 2, when it finishes there are none left.
- **At End** both piles are empty: the row has all the photos, and it is in order.

**Objective 3 is “achieved”** if all four ideas are there, in your own words. The one people forget most is the second: why the photo you add does not break the order of the row. It has to mention that **the piles were already in order**. Without that, the same sheet fails: with blue 5, 1 and red 3, the row ends up as 3, 5, 1.

## 4. How much work it takes

For both sheets, with 3 blue and 5 red: **minimum 3, maximum 7**.

| | Blue | Red | Comparisons |
| --- | --- | --- | --- |
| Minimum | 1, 2, 3 | 4, 5, 6, 7, 8 | 3 |
| Maximum | 2, 4, 7 | 1, 3, 5, 6, 8 | 7 |

- **Why there are no fewer than 3.** Each comparison moves a single photo. The comparing stops when one pile runs out, and the shorter one has 3.
- **Why there are no more than 7.** Each comparison moves one photo and there are 8. The last one left is not compared, because the other pile is already empty.

If your sheet asks twice about the same pair, for example “less than” and then “equal to”, your numbers can be higher, and other pairs may be the ones that reach them. That is fine, if they are those of your sheet. Write down how many comparisons it makes to move a blue photo and how many to move a red one. If each round moves a single photo, check it like this:

- **The minimum** is the lower count between moving the 3 blue ones without any red and moving the 5 red ones without any blue.
- **The maximum** is the higher count between moving 2 blue ones and all 5 red ones, and moving all 3 blue ones and 4 red ones. One photo is always left without being compared.

If the cost of moving a photo changes with the numbers, use the cheapest for the minimum and the most expensive for the maximum. Your two pairs have to reach those counts. For example, if you ask “less than” and then “equal to”, and move blue for both, a blue one costs 1 or 2 and a red one costs 2: minimum 3 × 1 = 3, maximum 2 × 2 + 5 × 2 = 14.

If one round moves two equal photos together, that count is not enough: work out separately what that round costs and how many of them there can be.

**Objective 4 is “achieved”** if your two numbers come out when you follow your sheet with your two pairs and you explained both reasons. “I tried several and it never went over 7” is not a reason.

## How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your sheet.
- **Any of them “not yet”:** fix it and repeat the part that applies. If you changed the sheet, do the seven tests again and go over your reasons. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** follow your sheet with the piles it uses. If the result is the row in order and complete, the assistant was wrong.

> **Source:** the sheets, the tests and the reasons are our own. Joining two rows that are in order adapts [Merge algorithm](https://en.wikipedia.org/w/index.php?title=Merge_algorithm&oldid=1378002457), “Merging two lists”, by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: photos instead of lists, rules for looking only at the top one, a second sheet, and our own tests and counts.
