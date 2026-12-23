---
original: c1075c312ffb
---
# What moved and why

The outputs are from Python 3.14.3. With 3.13.12, 3.12.8, 3.11.11 and 3.9.6 the output was the same. A difference of 1 in the last decimal is fine.

## 1. Three results by hand

`ana` is compared with itself; `opens`, with `ana` and itself; `letters`, with all three. That is 1 + 2 + 3 = 6 comparisons.

| Token | Scores | Powers | Total | Weights | Result |
| --- | --- | --- | --- | --- | --- |
| `ana` | 5 | 32 | 32 | 1 | (1, 2) |
| `opens` | 2, 4 | 4, 16 | 20 | 0.2, 0.8 | (1.8, 0.4) |
| `letters` | 2, 0, 1 | 4, 1, 2 | 7 | 0.571, 0.143, 0.286 | (0.857, 1.429) |

For example, the first number for `letters` is (4 × 1 + 1 × 2 + 2 × 0) / 7 = 6/7 = 0.857.

In the row for `letters`, `ana` weighs most, not the token itself. `letters` is (0, 1): only the second number of the other vector counts. For `ana` it is 2 and for `letters`, 1. `opens` has a score of 0 and still weighs 0.143.

It does not show: that `ana` and `letters` have anything to do with each other. The vectors are invented.

## 2. Change the last one

Only the third one moves. Its scores are 1, 2 and 1; the powers, 2, 4 and 2, over 8; the weights, 0.25, 0.5 and 0.25; the result, (1.5, 0.5).

To the person who wants to redo everything: the rows for `ana` and `opens` do not use the third vector in any step. No vector can change them, so trying others adds nothing. Redoing them would help to find a calculation mistake, which is another question.

It does not show: that the third result changes with any replacement. With the same vector and another name it would be the same.

## 3. The program

The three missing parts:

```python
return a[0] * b[0] + a[1] * b[1]
return current + 1
result[0] = result[0] + shares[i] * vectors[i][0]
```

Other forms that give the same are fine, such as `1 + current`. This comes out:

```text
['ana', 'opens', 'letters']
1 weights [1.0] result [1.0, 2.0]
2 weights [0.2, 0.8] result [1.8, 0.4]
3 weights [0.571, 0.143, 0.286] result [0.857, 1.429]
```

It does not show: that the program works with vectors of three numbers. `score` and `attend` use only two.

## 4. Predict before running

**Another ending.** Only row 3 moves, as in part 2:

```text
['ana', 'opens', 'doors']
1 weights [1.0] result [1.0, 2.0]
2 weights [0.2, 0.8] result [1.8, 0.4]
3 weights [0.25, 0.5, 0.25] result [1.5, 0.5]
```

**Another beginning.** All three move. `luis` is in every calculation:

```text
['luis', 'opens', 'letters']
1 weights [1.0] result [2.0, 1.0]
2 weights [0.5, 0.5] result [2.0, 0.5]
3 weights [0.4, 0.2, 0.4] result [1.2, 0.8]
```

**Another sentence, and its beginning changed:**

```text
['no', 'bread', 'today']
1 weights [1.0] result [0.0, 0.0]
2 weights [0.333, 0.667] result [0.667, 0.0]
3 weights [0.25, 0.25, 0.5] result [0.25, 0.5]
['more', 'bread', 'today']
1 weights [1.0] result [-2.0, 0.0]
2 weights [0.111, 0.889] result [0.667, 0.0]
3 weights [0.25, 0.25, 0.5] result [-0.25, 0.5]
```

| Row | Weights | Result |
| --- | --- | --- |
| 1 | the same | changes |
| 2 | change | the same |
| 3 | the same | changes |

You most likely said all three would move, and the second one did not. In row 2, the first number was 0 and now it is −2, but it also weighs less: 1/9 × (−2) + 8/9 × 1 = 6/9, the same as 2/3. The two routes cancelled out. It is a coincidence of numbers chosen for that, not a rule.

To the person in the third reading: I would not believe them. The second token does look at the first one, and here you can see it in the weights, which changed. I would ask for the weights in that row before and after, or for a try with another vector.

**Without the rule:**

```text
['ana', 'opens', 'letters']
1 weights [0.8, 0.1, 0.1] result [1.0, 1.7]
2 weights [0.19, 0.762, 0.048] result [1.714, 0.429]
3 weights [0.571, 0.143, 0.286] result [0.857, 1.429]
['ana', 'opens', 'doors']
1 weights [0.842, 0.105, 0.053] result [1.105, 1.684]
2 weights [0.167, 0.667, 0.167] result [1.667, 0.333]
3 weights [0.25, 0.5, 0.25] result [1.5, 0.5]
```

Now a change at the end also moves rows 1 and 2. In training, the result for `opens` is used to predict the third token, and it already carries something of it inside. Row 3 is the same as with the rule, because the last token has nothing ahead. That is why looking only at the last row is not enough to find this error.

It does not show: how much a model would gain from looking at the answer. It shows that it can.

## 5. The urgent message

**I would not sign it.** The first number of the result is 0.727 × 0 + 0.091 × 4 + 0.182 × 0 = 0.364, greater than 0.3. All of it comes from `leak`: the other two vectors have 0 in that position, and their weight cannot add anything there.

The test is to change one word at a time and apply the rule again:

| Test | Weights in the last row | First number | Urgent? |
| --- | --- | --- | --- |
| As it arrived | 0.727, 0.091, 0.182 | 0.364 | yes |
| `hello` becomes (0, 0) | 0.25, 0.25, 0.5 | 1 | yes |
| `leak` becomes (0, 0) | 0.727, 0.091, 0.182 | 0 | no |

Taking the word out instead of changing it is fine too. Without `hello`, the first number is 1.333; without `leak`, 0.

`hello` added nothing to the first number. It made it smaller, because it took weight away from `leak`. If `leak` is removed from the list, this message stops coming out urgent. That the weights add up to 1 says the sharing out was done right, not why it came out urgent.

**I would sign:** “In this message, `leak` is what makes it urgent, even though it weighs 0.091. We do not recommend removing it. We tested a single message: others need testing before changing the list”.

**It cannot be claimed** what happens with other messages, or that the calculation can be followed like this in a large model. Here there is a single attention and a rule in plain sight.
