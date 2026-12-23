---
original: 9e98483dcedb
---
# How to read your closeness results

## 1. Three pairs, by hand

| | someone | opens | the | door | closes | box | lamp | shines | Sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `opens` | 2 | 0 | 2 | 1 | 0 | 1 | 0 | 0 | 6 |
| `closes` | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 3 |
| `door` | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 0 | 4 |
| `lamp` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2 |

`door` does not have `someone`: it is three places away. `opens` has `door` 1 time and `door` has `opens` 1 time.

| Pair | Product | Lengths | Similarity |
| --- | --- | --- | --- |
| `opens` and `closes` | 2 + 2 + 1 = 5 | 3.1623 and 1.7321 | 0.91 |
| `door` and `lamp` | 2 × 1 = 2 | 2.4495 and 1.4142 | 0.58 |
| `opens` and `door` | 2 × 2 = 4 | 3.1623 and 2.4495 | 0.52 |

The lengths are the roots of 10, 3, 6 and 2.

`opens` and `door` are together and come last: they share a single column, `the`. If you put them first, you measured whether they appear together and not whether they have the same neighbors. The similarity of `door` and `lamp` also comes entirely from `the`, a word that goes with almost everything. The order between 0.58 and 0.52 does not say much in a text of four notes.

## 2. The program

The four gaps:

1. `j != i`
2. `a[i] * b[i]`
3. `math.sqrt(product(a, a))`
4. `product(a, b) / (length(a) * length(b))`

Another form that gives the same is also valid. With `i` equal to 0, `start` is 0 and `stop` is 3: `j` goes through 0, 1 and 2, and the first gap skips the 0. Multiplying a list by itself, position by position, and adding is exactly what the length asks for.

```text
same proportions: 1.0
nothing in common: 0.0
no neighbors: None
['someone', 'opens', 'the', 'door', 'closes', 'box', 'lamp', 'shines']
opens [2, 0, 2, 1, 0, 1, 0, 0] length: 3.1623
closes [1, 0, 1, 1, 0, 0, 0, 0] length: 1.7321
door [0, 1, 2, 0, 1, 0, 0, 0] length: 2.4495
lamp [0, 0, 1, 0, 0, 0, 0, 1] length: 1.4142
opens closes 0.91
opens door 0.52
door lamp 0.58
```

The small tests check the similarity calculation, not the counting. The counting is checked by comparing the vectors with yours.

## 3. The cabin notebook

```text
close to freezing
   hot 0.94 appearances: 3
   cold 0.87 appearances: 4
   very 0.87 appearances: 2
close to opens
   closes 1.0 appearances: 3
   heats 0.83 appearances: 2
   leaves 0.83 appearances: 2
close to open
   closed 0.92 appearances: 4
   soup 0.64 appearances: 5
   milk 0.6 appearances: 7
product of opens and closes
   the 9
   door 1
   window 1
   someone 9
   box 1
```

**Opposite pairs.** `opens` and `closes`, `open` and `closed`, and also `freezing` and `hot`. If you looked up other words, `heats` and `cools`, 0.91, and `cold` and `hot`, 0.88, are also valid.

**Why `freezing` ends up closer to `hot` than to `cold`.** All three appear with `soup`, `milk` and `is`. `cold` also has the note `the milk stays cold until late`, which adds `stays`, `until` and `late`. Those columns make its vector longer and `freezing` does not have them. A single note decides it: without it, both would be at 0.94. And if instead you take out only `the soup is hot`, the order flips: `cold` 0.87 and `hot` 0.83. With 2, 3 and 4 appearances, one note is enough to change which one comes first. This order says nothing about opposites in general. It says that there are too few notes to rank these two words.

**What `opens` and `closes` share.** It is always `someone` who does them, to `the` door, `the` window or `the` box. The 1.00 says that in these notes they have exactly the same counts. Nothing in those numbers shows that one action undoes the other.

`very` does not mean “freezing” either. It is there because it shares `is`.

## 4. Change the window

```text
window 1
close to key
   pot 0.99 appearances: 3
   storm 0.98 appearances: 3
   table 0.98 appearances: 5
window 2
close to key
   door 0.86 appearances: 5
   someone 0.83 appearances: 12
   box 0.82 appearances: 4
window 4
close to key
   opens 0.92 appearances: 3
   closes 0.9 appearances: 3
   someone 0.87 appearances: 12
product of key and storm
   the 15
```

**Window of 1.** Almost everything `key` has beside it is `the`, and the same happens to `storm`. The whole product, 15, comes from that column. The 0.98 says that both go after `the`.

**Window of 4.** The closest ones are actions, `opens` and `closes`. In `someone opens the door with the key`, `key` reaches `door`, `with` and both `the`. All four are also four places or fewer from `opens`. `key` does not need to reach `opens`: they share what is in between.

**The right window.** There is none that works for everything. It depends on what kind of closeness you are looking for. It is chosen, reported and tested with pairs that a person has reviewed. With another notebook, the result may be different.

## 5. Without the word that is everywhere

```text
key storm with the: 0.98 without the: None
key pot with the: 0.99 without the: 1.0
key door with the: 0.84 without the: 0.0
key silence with the: None without the: None
product of key and pot
   on 1
```

- **`storm`**: with a window of 1 its only neighbor was `the`. Without that column, its vector is all 0 and there is nothing to compare.
- **`pot`**: it rises to 1.00. `contributions` shows a single column, `on`, with 1. The two lists have a single count, the same one. It is the highest number and it rests on one note for each word.
- **`door`**: both have neighbors besides `the`, but none in common. This 0 is a measurement.
- **`silence`**: it is alone in its note. It never had neighbors.

If the program wrote 0 instead of `None`, `storm` and `door` would look the same. In one it was measured and there was nothing in common; in the other it could not be measured.

## 6. The club notices

The report sorts by the number and looks at nothing else.

| Pair | Appearances | Decision | Why |
| --- | --- | --- | --- |
| `buys` and `sells` | 4 and 4 | Reject | They are opposite actions. Someone who wants to buy would get sale notices without being told |
| `flashlight` and `compass` | 1 and 1 | Do not turn on yet | The 1.00 comes from one note each, with `fails`. They are also different objects |
| `rope` and `cord` | 4 and 4 | The best candidate, with review | They have more notes, and a person can confirm that the club uses them for the same thing |

More appearances do not fix `buys` and `sells`: the problem is what similarity measures. For a search tool that puts together every notice about transactions, it could be useful, if it says so.

The 0.98 does not prove that `rope` and `cord` are the same either: `rope` and `tent` have 0.95. What decides is a person’s review, and the number only served to propose the pair. Asking for more notices before turning it on is also valid. Rejecting it is valid too, if you explain that in mountaineering the two words can name different things: that is what the person has to confirm.

Rejecting `flashlight` and `compass` outright is also valid, if the reason is that they are different objects. Saying that it is rejected because 1.00 “is miscalculated” is not: the calculation is correct.

**What would make me change.** For `rope` and `cord`, a notice where they cannot be swapped. For `flashlight` and `compass`, the club wanting to group equipment instead of replacing words.

All the notes, the programs and the calculations are our own.
