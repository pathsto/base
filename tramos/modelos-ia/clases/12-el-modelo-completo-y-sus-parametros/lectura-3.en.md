---
original: 5e3276d9dac5
---
# Which numbers are adjusted

Following `first` took many numbers. Only some are **parameters**: the ones stored in the tables and adjusted during training. The rest are calculated for each text and thrown away.

| Adjusted | Calculated each time |
| --- | --- |
| The vector of each token and of each place | The sum of the two |
| The query, key and value tables | The queries, keys and values of each token, and the attention weights |
| The weights and the threshold of each unit | What each unit gives |
| The output table | The scores and the probabilities |

A vector can also be obtained by counting which words appear nearby. Here it is one more parameter: it starts with any numbers and moves if that lowers the **surprise**, the measure of how wrong the model is. It is measured in bits: if what followed had probability 1/2, it is 1; with 1/4, 2. In other texts it appears as *loss* or *cross-entropy*.

## Counting without leaving anything out

Each table has rows times columns. A 0 stored in a table counts, because training can move it. In a model of another size, with 20 tokens, 8 places and vectors of 4 numbers, the first tables give:

- vectors: 20 × 4 = 80;
- positions: 8 × 4 = 32;
- query: 4 numbers go in and 4 come out, so 4 × 4 = 16.

In the practice you count the whole `tea` and `bread` model.

The total depends on the size of the tables, not on the text you give it. With two words or with three, the model is the same.

## From this model to a real one

The way of counting is the same: table by table, rows times columns. The sizes change, and there are more tables too. In GPT-2 XL, a model from 2019 with published sizes, the vocabulary is about 50,000 tokens and each vector has 1600 numbers. The table of vectors alone has about 80 million, out of a total close to 1.5 billion. For many commercial models those figures are not published.

**Tables that are not here.** There is one at the output of attention, and another that takes what the units gave back to the length of the vector. The output table is applied to that vector. In some models it is the same table of vectors used again, and then it is counted only once.

**Steps that are missing here.** Real models do several attentions at once and stack many blocks of attention and units. They divide the comparisons by a fixed number, which depends on the length of the key, before turning them into weights. They add the input again after the units and adjust the scale of the vectors between steps. They usually take powers of *e*, a number close to 2.718, instead of 2, and many bring the position in another way.

**Other names.** In other texts you will see *embedding* for the vector of a token, *logits* for the scores, *softmax* for turning them into parts that add up to 1, *ReLU* for the cut that turns anything negative into 0 and *bias* for the threshold with its sign changed.

## When order counts

Suppose two words that come before the last one are swapped. **Without position,** each one takes the same key and the same value wherever it goes. The query of the last one does not change either, so each word keeps its weight, and a sum gives the same in any order.

**With position,** the key and the value of each word can depend on its place. Then the weights and the average can change. Whether they do depends on the tables: if the query multiplies by 0 the number where the place came in, that comparison does not notice it.

## To take with you

- The query of a token is compared with the keys, and the weights come from there. Those weights are used to average the values.
- With a single block and no position, changing the order of the earlier words does not change the result of the last one.
- Adding the position allows order to count. It does not guarantee that it always counts: that depends on the tables.
- The numbers stored in the tables are parameters, including those that are 0. The attention weights are calculated for each text.

> **Sources:** the table-by-table count adapts [Dive into Deep Learning, §5.1.5.2](https://d2l.ai/chapter_builders-guide/model-construction.html), and what happens without position, [§10.4.1](https://d2l.ai/chapter_attention/positional-information.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, our own sizes and examples. The name *ReLU* is in [§4.1.2.2](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html) of the same book. The sizes of GPT-2 XL, the missing data on commercial models and the pieces that are not here come from [Speech and Language Processing, §§7.1, 7.2, 7.4, 7.5 and 7.8](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin. Link only. The multiplication, 50,000 × 1600, is our own.
