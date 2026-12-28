---
original: f231366d16e6
---
# One counter per category

Fictional case. A bag holds colored tokens and nobody knows beforehand which colors. You need one counter per color. A **dictionary** (`dict`) holds pairs: a **key** and its **value**. Here the key is the color and the value, how many tokens so far.

```python
tokens = ["red", "blue", "red"]
count = {}
for color in tokens:
    if color in count:
        count[color] = count[color] + 1
    else:
        count[color] = 1
print(count)
```

- `{}` is an empty dictionary. It goes before the loop, for the same reason as the 0.
- `count[color]` is the value of that key. If you assign something to the key, it is created or overwritten.
- `color in count`, after an `if`, asks whether the key is there. It is not the `in` of the `for`.

| Round | `color` | Is it there? | `count` at the end of the round |
| --- | --- | --- | --- |
| before the loop | — | | `{}` |
| 1 | `"red"` | no | `{'red': 1}` |
| 2 | `"blue"` | no | `{'red': 1, 'blue': 1}` |
| 3 | `"red"` | yes | `{'red': 2, 'blue': 1}` |

Python shows the strings in a dictionary or a list with single quotes. The keys come out in the order in which they were created.

The invariant has two parts: the value of each key is the number of those tokens among the ones already visited, and a color that is not a key has not come up yet. It holds before starting, because there are no keys and no color has come up.

## The key that is not there

A key that is not there is not worth 0: it does not exist. `print(count["green"])` stops the program with `KeyError: 'green'`. The same happens with `count[color] + 1` the first time a color appears. That is what the `if` is for.

If you know all the categories, you can start with `count = {"red": 0, "blue": 0, "green": 0}`. Then the ones that do not appear are shown with 0. Other ways to solve it are left out, and so are deleting keys and going through a dictionary.

## Decide before testing

Fictional case. In a vote, only `"yes"`, `"no"` and `"blank"` are valid.

```python
votes = ["yes", "no", "yes"]
count = {"yes": 0, "no": 0, "blank": 0}
for vote in votes:
    count[vote] = count[vote] + 1
print(count)
```

Write what comes out. Then decide what happens if someone writes `"spoiled"` in the list, and whether you prefer that or having the program create the key. Keep your decision for the check.

## Two names, one list

Class 10 left a warning: some values can change on the inside, and there, thinking of boxes makes you predict wrongly. Lists and dictionaries are like that. `append` adds an element at the end of a list. It goes alone on its line, without `=`: it does not give a new list.

```python
guests = ["Ana", "Luz"]
copy = guests
copy.append("Teo")
print(guests)
copy = ["Sol"]
print(guests)
```

`['Ana', 'Luz', 'Teo']` comes out twice.

- Line 2 does not make another list. Both names refer to the same one.
- Line 3 does not move any arrow. It changes the list on the inside, and the change is seen through both names.
- Line 5 does move an arrow, the one from `copy`. The earlier list stays as it was.

`count[color] = 1` is like line 3: it changes the dictionary on the inside. `minors = minors + 1` is like line 5: the name moves to another number. Always ask yourself which of the two things the line does.

## To take with you

- The counter starts at 0 before its loop and says how many there were among the elements already visited. On leaving, they are all of them.
- A `for` over a list that does not change does one round per element and leaves. With the empty list it does none.
- Before adding in a dictionary, the key has to exist.
- Two names can refer to the same list. If it changes on the inside, it is seen through both.
- An allowed case that makes a statement about all cases false is called a **counterexample**. One is enough.

The Python rules are explained in our own words from [The Python Tutorial, section 5.5](https://docs.python.org/3.14/tutorial/datastructures.html#dictionaries) and [section 3.1.3](https://docs.python.org/3.14/tutorial/introduction.html#lists), by the Python Software Foundation. Link only. The programs, the table and the examples are our own.
