---
original: a276bb5117f2
---
# Reading the two columns

Now a real text: *Don Quixote*, in English. The program counted chapters 11 to 20 of the first part, about 33,000 words. It was measured on chapters 21 and 22. The rule for unknown words, set beforehand: words that appear only once in the training text are counted as `<unknown>`. That way this token has counts too, which does not happen if it is only reserved. That leaves 2073 possible tokens. In the unseen text, 1114 of the 9237 predictions are `<unknown>`. The extra is 0.01.

| Context | Training surprise | Unseen surprise |
| --- | --- | --- |
| 1 word | 5.50 | 7.68 |
| 2 words | 4.52 | 9.50 |
| 3 words | 4.42 | 10.58 |

Read on its own, the first column says that looking at three words is best. The second says the opposite. Each word added to the context improves what the program has already seen and makes what is new worse. That is called **overfitting**: the table copies the training text instead of keeping what is repeated in other texts.

You can see it in the rows too. With three words there are 28,511, and 26,509 have a single follower. In the unseen text, seven out of ten contexts have no row.

The cut is at the step from one word to two: from there on, a longer context only helps with what was already seen. That holds for this amount of text. With much more, the cut could be somewhere else.

## Three misleading readings

**Adding 1 hides the signal.** With the same chapters and an extra of 1:

| Context | Training | Unseen |
| --- | --- | --- |
| 1 word | 8.74 | 8.87 |
| 2 words | 9.74 | 10.46 |
| 3 words | 9.95 | 10.88 |

The training column no longer goes down. The stored counts are the same; what was added covers them up. How much it covers depends on the counts in each row and on the size of the vocabulary. In a short text, 0.1 can also be enough.

**Lumping many words into `<unknown>` lowers the number.** If every word that appears fewer than 100 times is sent there, the unseen surprise with one word goes from 7.68 to 3.33. But now 4492 predictions are `<unknown>`, almost half; before there were 1114. Getting “some rare word goes here” right is easier than getting which one. Two surprises are only compared with the same vocabulary and the same tokens to predict.

**Not every error is memorizing.** A text about another topic brings missing words and different combinations. That fails even if the model has not copied anything. The **even split** is useful for comparing: if the 2073 options all got the same, the surprise would be 11.02. A number close to that says the model contributes almost nothing. A higher one says it bet on other words.

## Decide before going on

Fictional case, with invented numbers. Two programs use the same vocabulary and predict the same tokens.

| | Training | Unseen |
| --- | --- | --- |
| Program R | 1.2 | 4.6 |
| Program S | 2.9 | 3.3 |

Which one would you use with new notes of the same kind? Which one copies more? What changes if the notes are about another topic? Keep your decision for the check.

## To take with you

- Split, fix the vocabulary and choose the rule for new words before measuring.
- The extra goes to every word in the vocabulary. That way each row adds up to 1, including the one for a context never seen.
- If the surprise goes down in training and up on the unseen text, the model is copying.
- Report how many unknown ones there are. With another topic, look for more than one cause.

The text is *Don Quixote*, by Miguel de Cervantes, translated by John Ormsby, in the public domain, in the [Project Gutenberg edition](https://www.gutenberg.org/ebooks/996). For counting, it was put in lowercase, the punctuation and headings were removed, and each paragraph ends in `<end>`. The measurements are our own. The curves that move apart are an adaptation of Google for Developers, [Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and different data.
