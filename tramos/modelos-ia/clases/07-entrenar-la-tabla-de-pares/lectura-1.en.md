---
original: e4085051fbb1
---
# From scores to probabilities

A model of pairs stores numbers to say which token can follow another. Throughout this class, each word is a token. That is a simplification: the models you use every day split text into pieces.

If it stores probabilities, adjusting them is awkward. None can go below 0, and the ones in a row have to add up to 1. If you raise one, you have to touch up the rest. That is why it is better to store **scores**, which can be any number, and calculate the probabilities only when they are needed.

## Two steps

A row has three options, with scores 0, 1 and 2.

1. **Raise 2 to each score.** You get 1, 2 and 4.
2. **Divide each result by the total.** The total is 7, so you get 1/7, 2/7 and 4/7.

| Option | Score | Power | Probability |
| --- | --- | --- | --- |
| bread | 0 | 1 | 1/7 = 0.143 |
| milk | 1 | 2 | 2/7 = 0.286 |
| tea | 2 | 4 | 4/7 = 0.571 |

All three are positive and add up to 1. One more point is twice as likely, and two more points, four times.

In this class you round to 3 decimals. If your last one is one more or one less, that is fine.

## If the score is negative or has decimals

In Python, `2 ** x` is 2 raised to `x`. With positive whole numbers, you multiply: `2 ** 3` is 2 × 2 × 2 = 8. Each time `x` goes down one point, the result is halved. If you keep going down, the other cases appear:

| `x` | 3 | 2 | 1 | 0 | −1 | −2 |
| --- | --- | --- | --- | --- | --- | --- |
| `2 ** x` | 8 | 4 | 2 | 1 | 0.5 | 0.25 |

A negative score does not give a negative probability. It gives a power smaller than 1, always greater than 0.

What about half a point? Two rises of half a point have to give the same as one rise of a whole point, that is, multiply by 2. So `2 ** 0.5` is the number that gives 2 when multiplied by itself: about 1.414. With `2 ** 1.5` you do one point and then a half: 2 × 1.414 = 2.828. Python calculates any of these powers.

## The function

A row is a dictionary: the key is the token that can follow and the value is its score. `for token in row` goes through the keys, and `/` divides.

```python
def probabilities(row):
    powers = {}
    total = 0
    for token in row:
        powers[token] = 2 ** row[token]
        total = total + powers[token]
    result = {}
    for token in powers:
        result[token] = powers[token] / total
    return result
print(probabilities({"bread": 0, "milk": 1, "tea": 2}))
```

This comes out:

```text
{'bread': 0.14285714285714285, 'milk': 0.2857142857142857, 'tea': 0.5714285714285714}
```

It takes two loops. During the first one, the total is not complete yet.

## Adding the same to all of them changes nothing

With scores 5, 6 and 7, the powers are 32, 64 and 128. The total is 224 and the probabilities are 1/7, 2/7 and 4/7 again. Adding 5 to the whole row multiplies each power by 32, and the total too. When you divide, the 32 goes away.

So a score on its own says nothing: what matters is the **difference** with the others in its row. To compare two models, compare their probabilities.

## What it is called in other texts

Scores appear as *logits* and the two steps together as **softmax**. It usually takes powers of *e*, a number close to 2.718, instead of powers of 2. Changing the base only changes the scale: with the scores multiplied by a fixed number you reach the same probabilities.

> **Source:** the two steps and the effect of adding the same amount adapt [Dive into Deep Learning, §3.1.1.3](https://d2l.ai/chapter_linear-classification/softmax-regression.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The change of base comes from [Softmax function](https://en.wikipedia.org/w/index.php?title=Softmax_function&oldid=1384926698), by Wikipedia contributors, CC BY-SA 4.0. Changes: summary, base 2, our own program and examples. `2 ** x` is explained in our own words from [The Python Language Reference, section 6.5](https://docs.python.org/3.14/reference/expressions.html#the-power-operator). Link only.
