---
original: c22420169cb5
---
# Notes on a model of colors

Fictional case. A team built a model with the same shape as the one in the practice and other numbers. It has 6 tokens, 4 places, vectors of 2 numbers and 3 units:

```python
vectors = {"red": [1, 0], "blue": [-1, 0], "green": [2, 0], "gray": [0.5, 0], "color": [0, 1], "<end>": [0, -1]}
positions = [[0, -1], [0, 1], [0, 0], [0, 2]]
query = [[0, 1], [1, 1]]
key = [[0, 1], [1, 0]]
value = [[3, 0], [0, 0]]
units = [[1, 1], [-1, 1], [0, 1]]
thresholds = [0, 0, 0.5]
output = {"red": [1, 0, 0], "blue": [0, 1, 0], "green": [1, 0, -1], "gray": [0, 0, 1], "color": [-1, -1, 0], "<end>": [0, 0, 0]}
```

They followed `color`, which is at the end of these two sentences. The table shows the attention weights in the order of the text, the first number of the sum, which puts together attention and the vector of `color`, and two of the probabilities:

| Text | Position | Weights | Sum | `red` | `blue` |
| --- | --- | --- | --- | --- | --- |
| `red blue color` | yes | 0.250, 0.250, 0.500 | 0.0 | 0.248 | 0.248 |
| `blue red color` | yes | 0.040, 0.640, 0.320 | 1.8 | 0.451 | 0.065 |
| `red blue color` | no | 0.444, 0.111, 0.444 | 1.0 | 0.381 | 0.095 |
| `blue red color` | no | 0.111, 0.444, 0.444 | 1.0 | 0.381 | 0.095 |

The notebook has **four wrong notes**.

- **A.** The query, key and value tables add up to 12 parameters. Half of those numbers are 0, and they count the same as the rest.
- **B.** Without position, the two sentences give the same because attention shares the weight in equal parts between `red` and `blue`.
- **C.** While it follows a sentence of 3 tokens, the model has 62 parameters: 59 in the tables and 3 attention weights.
- **D.** The model has the same number of parameters with a text of 2 tokens as with one of 4, even though the shorter one leaves places unused.
- **E.** With position, the key of `red` is not the same in the two sentences. Its row in the table of vectors is the same.
- **F.** If the vectors, queries, keys and values go from 2 to 4 numbers, the total goes from 59 to 118: double.
- **G.** Adding a color to the vocabulary adds 5 parameters: 2 in the table of vectors and 3 in the output table. The other tables stay as they are.
- **H.** With position, the order of the first two words changed the result. It also changes it between `blue color red` and `color blue red`.
- **I.** With position, the sum goes from 0.0 to 1.8 when the order changes, even though the values of `red` and `blue` are the same in both sentences.

Write your verdict for each note before doing any calculations. Then check with a calculator, or paste the tables at the end of `follow.py` and use `show`. For each error, give the **evidence that refutes it**, the smallest test that shows it, and write the note you would sign. For each correct one, say what backs it. Keep your ruling before opening the solution.

The model and the notes are our own.
