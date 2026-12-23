---
original: 62692e32a5a5
---
# Choosing the one people like best

With examples, the model learns the form of an answer. But for a single request there are many possible answers, and writing the ideal one for each takes work. Comparing is easier: two answers are shown and a person says which one they prefer. With many comparisons, the model is adjusted so that the preferred ones become more likely.

## A table of votes

Fictional case. A museum tries two answers to “Can I take photos with flash?”. Fifteen visitors vote, without the rules at hand. The rules say that flash is forbidden.

| Answer | Votes |
| --- | --- |
| Of course! Take as many as you like. | 9 |
| No, flash is forbidden. Without flash, yes. | 6 |

The first one wins, and it is false. Nobody cheated: they were asked which one they like best, and that is the answer to that question. If the model is now adjusted with the winner, the false one becomes more likely than before.

## What a vote measures

A vote brings several things together: whether the answer is clear, kind, short, whether it says what you expected and, sometimes, whether it is true. The last one counts only if the voter can tell.

That does not make votes useless. Often the true answer is also the one people like. In 2022, a team at OpenAI adjusted a model with examples and preferences. In tasks where everything had to come from a given text, such as summarizing it, it added information that was not there **less** often than the model they started from: 21% versus 41%. They also reported that it still made simple mistakes, such as making things up.

In 2023, a team at Anthropic studied what happens when an answer agrees with someone who is wrong. People tended to prefer the one that corrected the mistake, but not always: sometimes they chose the pleasing one. Agreeing with someone or telling them what they want to hear, even if it is not true, is called *sycophancy*. These are results from those models and those tests.

## What can be added

Votes are not corrected with more votes of the same kind. Another question is needed, separately: **what does the source say?** For example, compare each answer with the rules before voting and leave out the ones they contradict.

There are three cases, not two: the source backs it, contradicts it or says nothing.

## How much was simplified

This table is a very simplified version of how models are adjusted with preferences. In real ones, votes are not counted question by question. Usually another model is trained with them, and it learns to score answers nobody voted on. Then the first one is adjusted, little by little, so that it gets a good score. That way, whatever the votes reward too much can carry over to new questions.

## To take with you

- The model gets a single text. The marks say who is speaking because it learned to use them from examples; they lower a risk, they do not put up a barrier.
- A pasted document can carry an order. What limits the harm is outside the model: fewer permissions and a person who reviews before acting.
- Training further with questions and answers moves the probabilities towards the form of an answer. It does not check that it is true.
- The most voted is what people liked best. Whether it is true has to be looked up elsewhere.

> **Sources:** the preference for pleasing answers is adapted from [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548), by Mrinank Sharma, Meg Tong and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The 2022 result comes from Ouyang and others, [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155), introduction. The model that gives scores, from Jurafsky and Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §§8.3 and 8.4. For these two, link and paraphrase only. The museum case is our own.
