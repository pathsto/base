---
original: 64a1eba05055
---
# Compare your record and your calculations

The outputs are from Python 3.14.3, and with 3.11.11 they were the same.

## 1. The record

Your table cannot match this one, because the text is different. Look at the form. It is a **made-up** record of ten words, on a text that is also made up: “The bus was packed. A woman got on with **a huge box and asked people to let her through**. Nobody moved. Then the box barked”.

| No. | 1st | 2nd | 3rd | It said | Tries |
| --- | --- | --- | --- | --- | --- |
| 1 | her | a | two | a | 2 |
| 2 | big | baby | dog | huge | +3 |
| 3 | bag | suitcase | dog | box | +3 |
| 4 | and | of | in | and | 1 |
| 5 | sat | the | a | asked | +3 |
| 6 | for | the | if | people | +3 |
| 7 | to | if | for | to | 1 |
| 8 | move | let | give | let | 2 |
| 9 | her | them | the | her | 1 |
| 10 | through | pass | in | through | 1 |

Tally: 1, four times; 2, twice; 3, none; +3, four; seen, none. It adds up to 10.

**Check your table:**

- The five amounts add up to the words you played: 20, or between 15 and 19 if you stopped at 30 minutes.
- In each row with 1, 2 or 3, the word under “It said” is in exactly that column.
- No row repeats a candidate.
- The candidates were written before uncovering. If you do not remember, put “seen”.

A record with many +3 is well done if it meets this. It **does not prove** that you play badly or that the text is strange: it is a few words from a single text.

## 2. The next word

In the example, word 11 comes after “let her through”: The 6, She 6, Everyone 4, Nobody 4, People 3, through 0. It said “Nobody”.

- **If yours had a high score,** the table was not proved. **If it had a low one,** it was not refuted either. One case is not enough for either of the two.
- **If it was not there,** your table gave it no score at all. A program with a fixed list of options has the same problem.
- **A lot of doubt:** row 2. After “with a” almost any object, or a word that describes it, can come. **Almost none:** row 10. After “let her”, in someone who wants to get past, “through” is highly expected, although “pass” or “in” could also come.
- **Where they come from:** they are scores decided by a person. There is no calculation that can be repeated with other examples, even if you were guided by everything you have read in your life.

## 3. The workshop, by hand

Today is Wednesday, so tomorrow is Thursday.

| Day | From the examples | From the rule | Score |
| --- | --- | --- | --- |
| Monday | 0 | | 0 |
| Tuesday | 3 | | 3 |
| Wednesday | 0 | | 0 |
| Thursday | 2 | +2 | 4 |
| Friday | 4 | | 4 |
| Saturday | 2 | | 2 |
| Sunday | 1 | becomes 0 | 0 |

They add up to 12. Thursday and Friday tie at 4, and it suggests **Thursday**, which comes earlier.

**Whose is each thing.** Examples: a and c. Person: b, d, e and f. The two zeros are different: no message says “Monday”; one says “Sunday”, and the rule takes it to 0. In e, the score comes from the calculation, but someone decided that each message is worth 1.

**Today is Saturday.** Tomorrow is Sunday. Thursday loses the 2 and is left with 2. Sunday adds 1 + 2 = 3 and then becomes 0. It suggests **Friday**, on its own, with 4. If you said that only Thursday’s score changes, that is right: Sunday’s stays at 0. What changes in that row is the rule column.

**Two “Friday” for two “Wednesday”, Wednesday again.** What moves is Friday, from 4 to 2, and Wednesday, from 0 to 2. The other examples do not change. The +2 for Thursday and the 0 for Sunday stay fixed, because they are rules. It suggests **Thursday**, now without a tie: 4 against 3 for Tuesday.

## 4. The workshop’s program

The gaps are `total = total + 2` and `total = 0`.

```python
examples = ["Friday", "Tuesday", "Friday", "Saturday", "Thursday", "Friday",
            "Tuesday", "Saturday", "Friday", "Sunday", "Thursday", "Tuesday"]
week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
tomorrow = "Thursday"

def count(examples, option):
    times = 0
    for e in examples:
        if e == option:
            times = times + 1
    return times

def score(examples, tomorrow, option):
    total = count(examples, option)
    if option == tomorrow:
        total = total + 2
    if option == "Sunday":
        total = 0
    return total

table = {}
for option in week:
    table[option] = score(examples, tomorrow, option)
    print(option, table[option])

best = "Monday"
for option in week:
    if table[option] > table[best]:
        best = option

print("Suggests:", best)
```

```text
Monday 0
Tuesday 3
Wednesday 0
Thursday 4
Friday 4
Saturday 2
Sunday 0
Suggests: Thursday
```

- **The tie.** With `>=` it suggests `Friday`. The seven scores are the same. What changed is the way of breaking the tie, which a person wrote. The suggestion did not come only from the examples.
- **The order of the rules.** With `tomorrow = "Sunday"`, the original gives `Sunday 0`. With the `if`s the other way round it gives `Sunday 2`: first it becomes 0 and then it adds 2. The original does what was asked. Both versions suggest `Friday`, so by looking only at the last line you do not notice the fault.
- **The test.** “Thursday” goes from 4 to 5. The examples go from 2 to 3 and the +2 stays fixed: the added line goes from `2 4` to `3 5`. Now it suggests `Thursday` without a tie.

It **does not prove** that the bike will be ready on Thursday. The program knows nothing about the bike: it counts messages and applies rules.

## 5. The café’s program

Out come `table 4`, `slice 5` and `chair 3`.

| Option | From `orders` | From `learned` | Score |
| --- | --- | --- | --- |
| table | 3 | 1 | 4 |
| slice | 2 | 3 | 5 |
| chair | 1 | 2 | 3 |

The names are confusing: `rule` counts examples and `learned` has fixed numbers.

**A possible verdict.** I would not sign it. One part of the score comes from the orders, but “slice” is not first because of them: in the orders “table” wins, 3 against 2. It is first because of the 3 written in `learned`. Test: I empty the list, `orders = []`. If “slice” were first because of the orders, it would stop being first. I predict `table 1`, `slice 3` and `chair 2`. I ran it and that is what comes out: it is still first without a single order. From reading this program I do not know where that dictionary came from. Someone may have made it up or copied it from another count. What I do know is that the orders do not change it.

Another change in the data is also valid if you predicted a number, separated the two parts and said which result would make you sign the sentence. Adding two “chair”, for example, shows that the orders count, but it does not explain why “slice” is first. It is not enough to say “it is a rule because it is written down”: the list of orders is written down too.

> **Source:** the record, the cases and the programs are our own.
