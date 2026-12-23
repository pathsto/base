---
original: c3e7296380f8
---
# Notes on a table of soup and bread

Fictional case. The text has eleven words:

> we want soup and we want bread and they want soup

Someone built the table with the program from the class, which adds `<end>` and uses these functions:

```python
def proportions(row):
    total = 0
    for following in row:
        total = total + row[following]
    result = {}
    for following in row:
        result[following] = row[following] / total
    return result

def one_proportion(counts, current, following):
    row = counts[current]
    total = 0
    for token in row:
        total = total + row[token]
    if following in row:
        return row[following] / total
    return 0 / total
```

Then they wrote nine notes. **Four are wrong.**

- **J.** The counts of the whole table add up to 11, one for each word in the text.
- **K.** After `want`, the proportion of `bread` is 1 out of 11.
- **L.** If the first `we` were written `We`, the table would have eight rows instead of seven, and the only one without counts would still be the one for `<end>`.
- **M.** If the program did not add `<end>`, the row for `soup` would still add up to 1, but the proportion of `and` would be different.
- **N.** If `<end>` were not added, `bread` would have a different proportion after `want`.
- **O.** `one_proportion(counts, "<end>", "we")` returns `0.0`, because that pair did not appear.
- **P.** `proportions(counts["<end>"])` returns `{}` and the program goes on, because it never gets to divide.
- **Q.** If the first `we` were written `We`, there would be two different rows, and in both of them `want` would have proportion 1.
- **R.** The six rows with counts add up to 1, so the pairs were counted correctly.

Write down your verdict for each note before building the table. Then build it by hand and, if you can, check with your `pairs.py`. For each error, quote the row, the number or the message that refutes it and write a note you would sign. For each correct one, point to what supports it. Keep your ruling before opening the solution.

The text, the functions and the notes are our own.
