---
original: d7b2b106916a
---
# What each step merged

The texts are made up. The outputs come from running each program with Python 3.14.3. With 3.11.11 they were the same.

## 1. Four merges by hand

There are 19 characters, counting the two spaces. The counts at the start:

| Pair | Times | Pair | Times | Pair | Times |
| --- | --- | --- | --- | --- | --- |
| `o`+`r` | 4 | `e`+`r` | 2 | `t`+`e` | 1 |
| `r`+`r` | 3 | `r`+`_` | 2 | `_`+`h` | 1 |
| `r`+`o` | 3 | `_`+`t` | 1 | `h`+`o` | 1 |

The sum is 18, the 19 pieces minus one.

| Merge | Chosen pair | Its count | Was there a tie? | How it looks | Pieces |
| --- | --- | --- | --- | --- | --- |
| 1 | `o`+`r` | 4 | no | `e r r or _ t e r r or _ h or r or` | 15 |
| 2 | `r`+`or` | 3 | no | `e r ror _ t e r ror _ h or ror` | 12 |
| 3 | `e`+`r` | 2 | yes, with `r`+`ror` and `ror`+`_` | `er ror _ t er ror _ h or ror` | 10 |
| 4 | `er`+`ror` | 2 | yes, with `ror`+`_` | `error _ t error _ h or ror` | 8 |

Gluing the pieces gives back `error terror horror`.

In merge 1 there are four `o`+`r`, because `horror` has two. That is the count that usually goes wrong.

**`territorial`** ends up with 9 tokens: `t er r i t or i a l`. `o`+`r` and `e`+`r` were used. `r`+`or` was not, because the `or` comes after a `t`, and neither was `er`+`ror`, because there is no `ror`.

**It allows one more merge.** The only repeated pair is `error`+`_`, with 2. That leaves 6 pieces: `error_ t error_ h or ror`. There, no pair appears twice.

It does not show: that `error` is a token because it is a word. It is a token because its letters repeated together. `ror` is one too.

## 2. Three gaps

```python
        counts[current][following] = counts[current][following] + 1   # gap 1
```

```python
        if count > highest:   # gap 2
```

```python
            i = i + 2   # gap 3
```

Any form that does the same is valid, such as `highest < count`.

- **Gap 1.** If you put just `1`, `{'a': {'a': 1, 'b': 1}}` comes out: each round erases what was counted.
- **Gap 2.** With `count >= highest` the **last** of the tied pairs wins. `banana bandana` still comes out right, because there is no tie there. `cacao cocoa` gives `['c', 'o']` instead of `['c', 'a']`, and `mar` gives `['a', 'r']`, a pair that appears only once.
- **Gap 3.** With `i + 1`, the piece on the right is used twice: the first check gives `['aa', 'aa', 'a', 'b']`, which glued has one `a` too many.

**All together.**

1. `[['o', 'r'], ['r', 'or'], ['e', 'r'], ['er', 'ror']]` comes out, the list made by hand.
2. There are 5 merges, not 50. The fifth is `['error', ' ']`. Then `choose_pair` returns `[]` and `learn` ends.
3. `['t', 'er', 'r', 'i', 't', 'or', 'i', 'a', 'l']` comes out.
4. One possible version:

```python
def show_repeated(counts):
    for current in counts:
        for following in counts[current]:
            if counts[current][following] >= 2:
                print(current, following, counts[current][following])

```

Five lines come out: `e r 2`, `r r 3`, `r o 3`, `r` with the space 2 and `o r 4`. In the one with the space you see three spaces in a row, because `print` adds one on each side. The lines are grouped by the first key: that is why `o r`, which has the highest count, comes out last.

It does not show: that the program works with any text. These are a few tests, chosen so that each wrongly filled gap is noticed.

## 3. There and back

```python
def comes_back(text, merges):
    return glue(tokenize(text, merges)) == text

```

An `if` that returns `True` or `False` is also valid.

| Text | Sound program | With `i + 1` |
| --- | --- | --- |
| `error terror horror` | `True` | `False` |
| `¿Qué? ¡Ñandú!  20 °C` | `True` | `True` |
| `Terror, error...` | `True` | `False` |
| the empty one | `True` | `True` |

**Why it always comes back.** At the end of each round of `merge`, if I glue the pieces of `new_pieces` I get the part of the text already visited, that is, what is before position `i`. At the start nothing has been visited and `new_pieces` is empty. In each round one or two pieces are added in order, and `i` moves forward by that same amount. On leaving, everything has been visited. Since each merge keeps the text, twenty merges do too.

**The texts that are no use.** The second one has accents, signs and double spaces, and even so it does not find the fault. It contains none of the learned pairs: `merge` never enters the broken branch. The empty one is no use either, because the `while` does no rounds there. It is not enough for a text to be unusual. It has to go through the line you want to test.

It does not show: that the tokens are the right ones. A `tokenize` that merges nothing also returns `True` with all four.

## 4. The same sentence in two languages

| Merges learned from | `el perro y la puerta` | `the dog and the door` |
| --- | --- | --- |
| none | 20 | 20 |
| `sample_es` | 8 | 20 |
| `sample_en` | 19 | 8 |
| the two together | 16 | 15 |

With `sample_es`, the first one becomes `['e', 'l perro', ' ', 'y la ', 'pu', 'er', 't', 'a']`. With `sample_en`, the second one becomes `['the ', 'do', 'g', ' and', ' the ', 'd', 'oo', 'r']`. In the 19 there is a single saving, ` l`, which came from `looks`.

**The first two merges, for those who worked on paper.** In `sample_es`: `a`+`_`, with 15, and `l`+`a_`, with 6. In `sample_en`: `t`+`h`, with 8, and `th`+`e`, also with 8.

**The ship.** `un barco sale temprano` takes 22 tokens, one per character. It is in Spanish and the merges also came from a text in Spanish, but it shares none of the merged pairs with it. What saves is looking like the sample. The language helps only to the extent that it brings repeated pairs.

The same goes for the recipe and the match: the recipe is expected to take fewer tokens, because it shares more pairs with the sample. It is a prediction, not a guarantee: if the match took the same or fewer, you would have to look at which pairs it shares.

**The two samples together.** The 20 merges are shared out between the two languages, so each phrase benefits less. If you join the samples the other way round, `sample_en + " " + sample_es`, they give 16 and 11: the pair that appears first in each tie changes.

**One possible conclusion.** “With the same number of characters, each phrase took 8 tokens when the merges came from its own sample and 19 or 20 when they came from the other one. With two samples of two sentences and two phrases chosen to look like them, this does not say how much each language takes in a real tokenizer or that one is harder”.

“Spanish needs more tokens than English” does not meet the task, and neither does the reverse: the table has a row that refutes each one.

## 5. One token fewer

I would not sign the report as it stands. The text does **not** always come back. `té  verde` goes in with 9 characters and comes back as `té verde`, with 8. The example that shows the saving is already the counterexample.

The saving does not come from merging better. It comes from erasing. The text is lost in `split_b`, before `merge` and `glue` do anything, so not having touched them gives no protection. None of the three messages has two spaces together: they do not go through the case that changed.

With Python programs it is worse. `    return 2` comes back as ` return 2`. The spaces at the start decide which lines depend on which: if a line with eight and another with four are both left with one, the program changes or stops running.

Either of these two can be signed, or another that says the same:

- “Rejected. With `té  verde` the text does not come back, and it was promised that it did”.
- “Authorized only for messages where the business accepts, in writing, that the exact text is not recovered. Not for programs”.

Authorizing it because “a space changes nothing” does not meet the task: with programs, it does. Neither does rejecting it because it saves little: that objection is valid, but it does not find the fault.

It does not show: how much it would save in the real messages. Nobody counted how many have repeated spaces.

The programs, texts and reports are our own.
