---
original: f7fd7506d853
---
# What it copied and what it predicted

The outputs are from Python 3.14.3; with 3.9.6 they were the same.

## 1. One row per context, by hand

**Vocabulary:** `ana`, `washes`, `the`, `cup`, `a`, `plate`, `leo`, `dries`, `<end>` and `<unknown>`. That is 10. `pot` does not go in: it is only in the unseen text.

| One word | Followed by | Two words | Followed by |
| --- | --- | --- | --- |
| `<end>` | `ana` 2, `leo` 2 | `<end> <end>` | `ana` 2, `leo` 2 |
| `ana` | `washes` 2 | `<end> ana` | `washes` 2 |
| `leo` | `washes` 1, `dries` 1 | `<end> leo` | `washes` 1, `dries` 1 |
| `washes` | `the` 2, `a` 1 | `ana washes` | `the` 1, `a` 1 |
| | | `leo washes` | `the` 1 |
| `dries` | `the` 1 | `leo dries` | `the` 1 |
| `the` | `cup` 3 | `washes the` | `cup` 2 |
| | | `dries the` | `cup` 1 |
| `a` | `plate` 1 | `washes a` | `plate` 1 |
| `cup` | `<end>` 3 | `the cup` | `<end>` 3 |
| `plate` | `<end>` 1 | `a plate` | `<end>` 1 |

**The row `the`:** `cup` gets 3.1 / 4 = 0.775 and each of the other nine, 0.1 / 4 = 0.025. It adds up to 0.775 + 9 × 0.025 = 1. **A context never seen:** 0.1 / 1 = 0.1 for all ten. It adds up to 1.

`leo dries a plate`:

| Next | One word | Surprise | Two words | Surprise |
| --- | --- | --- | --- | --- |
| `leo` | 2.1 / 5 = 0.42 | 1.25 | 2.1 / 5 = 0.42 | 1.25 |
| `dries` | 1.1 / 3 = 0.37 | 1.45 | 1.1 / 3 = 0.37 | 1.45 |
| `a` | 0.1 / 2 = 0.05 | 4.32 | 0.1 / 2 = 0.05 | 4.32 |
| `plate` | 1.1 / 2 = 0.55 | 0.86 | 0.1 / 1 = 0.10 | 3.32 |
| `<end>` | 1.1 / 2 = 0.55 | 0.86 | 1.1 / 2 = 0.55 | 0.86 |
| Average | | **1.75** | | **2.24** |

`ana washes the pot`:

| Next | One word | Surprise | Two words | Surprise |
| --- | --- | --- | --- | --- |
| `ana` | 2.1 / 5 = 0.42 | 1.25 | 2.1 / 5 = 0.42 | 1.25 |
| `washes` | 2.1 / 3 = 0.70 | 0.51 | 2.1 / 3 = 0.70 | 0.51 |
| `the` | 2.1 / 4 = 0.53 | 0.93 | 1.1 / 3 = 0.37 | 1.45 |
| `<unknown>` | 0.1 / 4 = 0.025 | 5.32 | 0.1 / 3 = 0.03 | 4.91 |
| `<end>` | 0.1 / 1 = 0.10 | 3.32 | 0.1 / 1 = 0.10 | 3.32 |
| Average | | **2.27** | | **2.29** |

In the first note, almost all the difference is in `plate`: with one word, what was counted after `a` is useful; with two, `dries a` is new.

## 2. Complete the program

The four gaps:

```python
            tokens.append("<unknown>")
    return (row.get(follower, 0) + extra) / (total + extra * len(vocabulary))
vocabulary = build_vocabulary(SMALL, 1)
    counts = count(SMALL, vocabulary, length)
```

- Three `<end>` are enough for the longest context. The `for` loops start at 3 so as not to predict those three, which are not part of the note. Whatever the length, the same tokens are predicted.
- `tokens[5 - 2:5]` takes positions 3 and 4.
- The four sums have to give 1.

```text
possible words: 10
context 1
leo dries a plate 1.75
ana washes the pot 2.27
sums: 1.0 1.0
context 2
leo dries a plate 2.24
ana washes the pot 2.29
sums: 1.0 1.0
```

If you built the vocabulary with `SMALL_NEW`, it also gives 10 words and, by coincidence, the same averages. The program gives no warning: you see the error by reading where the list comes from. With the two lists together it gives 11, and the averages hardly change: 1.81 and 2.32 with one word.

## 3. The square

```text
extra: 0.01 possible words: 43
1 1.65 2.73
2 1.1 3.22
3 0.95 3.62
1 rows: 42 sum to 1: 42 only one follower: 27
  new contexts: 1 out of 92
2 rows: 89 sum to 1: 89 only one follower: 62
  new contexts: 12 out of 92
3 rows: 145 sum to 1: 145 only one follower: 128
  new contexts: 29 out of 92
never seen: 1.0
```

**The mark is at two words.** From one to two, the surprise goes down in training from 1.65 to 1.10 and up on the unseen text from 2.73 to 3.22. From two to three it goes on the same way: 0.95 and 3.62. None of the 10 sentences is repeated among the 30.

**The rows add up to 1:** 42 out of 42, 89 out of 89 and 145 out of 145. They are the contexts that appeared in the training text. The last line checks one that never appeared: it gives 1 too.

**A single follower:** 128 of the 145 three-word rows, against 27 of the 42 one-word rows. Those rows remember a single continuation. In the unseen text, 29 of the 92 three-word contexts have no row, and there the model splits evenly.

**I would choose one word.** With one there is already a distance between the two columns, so it is not free of copying either. Limit: it was chosen by looking at the 10 sentences set aside, and 2.73 may be optimistic. To report a final number you need new sentences.

Was it luck in the split? It was tried with 2000 random splits of the same 40 sentences. In 1997, the surprise went down in training and up on the unseen text in both steps. In all 2000, one word was the best on the unseen text. That does not show that it happens with another text or with a longer one.

## 4. Adding 1

```text
extra: 1 possible words: 43
1 3.56 3.82
2 3.67 4.09
3 3.86 4.38
```

The counts are the same. The way they are shared out changed: adding 1 puts 43 on the total of each row, and many rows have a single count. Now the training column goes up, from 3.56 to 3.86. With this output alone you would say that a longer context makes everything worse, and you would not see that the three-word table copies. Besides, both columns are worse than with 0.01.

You do not need to go as far as 1. In the square, with 0.1 the training column gives 2.16, 1.93 and 2.04: it no longer keeps going down. The rows have few counts, and 0.1 × 43 adds 4.3 to the total of each one. That is why 0.01 is used here. The unseen column still picks one word: 2.79, 3.17 and 3.66.

## 5. Unknown words and another topic

```text
extra: 0.01 possible words: 43
1 1.65 2.73
2 1.1 3.22
3 0.95 3.62
unknown: 1 out of 92
surprise: 12.88 the others: 2.62
extra: 0.01 possible words: 36
1 1.65 2.52
2 1.13 2.85
3 0.9 3.21
unknown: 5 out of 92
surprise: 2.12 the others: 2.55
extra: 0.01 possible words: 4
1 1.01 1.02
2 0.78 0.85
3 0.67 0.9
unknown: 55 out of 92
surprise: 0.54 the others: 1.74
```

The unknown ones go from 1 to 5 and to 55 out of 92.

**Why each one costs less.** With the minimum at 1, `<unknown>` has no count at all: it only gets the extra, and the single one there costs 12.88. With 3 it has already been counted in training, and the average goes down to 2.12. That comes from the rule, not from knowing the new words.

**Why 8 is not a good choice.** With the minimum at 8 there are 4 possible tokens left, and six out of ten predictions are `<unknown>`. The surprise goes down to 1.02 because the question became easier. **I would answer:** “It does not predict better: it deleted the words. And since the vocabulary is another one, 1.02 and 2.73 are not comparable”. To show it, the 37 predictions that are still known words were measured separately, with one word of context. There the surprise goes up from 0.77 to 1.74. The drop in the average comes from the ones that became `<unknown>`.

```text
extra: 0.01 possible words: 43
1 1.65 6.19
2 1.1 5.82
3 0.95 5.6
unknown: 20 out of 47
surprise: 10.64 the others: 2.9
even split: 5.43
```

**Two facts that point to another cause:**

- 20 of the 47 tokens are unknown and average 10.64. The others, 2.90. Words such as `oven` or `dough` are missing, and that happens with any context.
- The table is the same in both measurements. With one word it gives 2.73 on the new sentences from the square and 6.19 on the kitchen. What the model stored did not change; the text did.

What is not proved: how much each cause weighs. The ones that are not unknown also cost more than in the square, 2.90 against 2.62. There may be new combinations there and also bets copied from the square.

**It did not improve.** With two and three words most of the contexts have no row, and there the model splits evenly: 5.43. With one word it finds more rows, such as `the` or `on`, and bets on words from the square. That is why it does worse than an even split. Getting closer to 5.43 is giving up betting.

## 6. A new batch

**I would reject the recommendation.** 6 of the 9 sentences were already among the 30: “the white dog runs after the red ball”, “the white dog drinks water at the fountain”, “the wind moves the branch of the old tree”, “the gardener waters the flowers next to the fountain”, “the girl sweeps the leaves with the shovel” and “the wind moves the flowers next to the wall”. The batch mostly measures training text.

With the 3 new ones alone:

```text
extra: 0.01 possible words: 43
1 1.65 2.41
2 1.1 2.73
3 0.95 3.09
```

Now one word wins, and a longer context makes it worse. It is the opposite of what the report says.

I would sign: “Before measuring, remove the sentences that are already in the training text. With the ones that are left, one word gives less surprise than two. They are 3 sentences: enough not to recommend two, not enough to give a final number”. It is also valid to set as a condition gathering more new sentences, if you pointed out the repeated ones. It is not enough to say that the numbers are close or that 9 sentences are few: it may be true, but it leaves a badly made measurement standing.

The notes, the program and the calculations are our own.
