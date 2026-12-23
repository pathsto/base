---
original: 25662a36cc54
---
# Splitting into functions

Fictional case. A print shop makes booklets. It wants to know how many staples an order uses: 1 per booklet, or 2 if it has 40 pages or more. It knows the pages in each chapter and the number of copies.

The chapters arrive in a **list**: several values in order, between square brackets, such as `[15, 20, 5]`. To go through it, `for p in chapters:` carries out the moved-in lines once for each value, and on each pass `p` refers to the one whose turn it is.

```python
def add_up(chapters):
    pages = 0
    for p in chapters:
        pages = pages + p
    return pages
def staples(pages):
    if pages >= 40:
        return 2
    return 1
def order(chapters, copies):
    pages = add_up(chapters)
    return staples(pages) * copies
print(order([15, 20, 5], 3))
```

With `[15, 20, 5]`, `pages` goes from 0 to 15, to 35 and to 40. That is 2 staples per booklet and `6` comes out.

## Which part needs which

Draw a point for each function and an arrow from each one to the ones it **calls**:

```text
order → add_up
order → staples
```

That is a **dependency graph**. `add_up` and `staples` need no other function, so they can be tested first. `order` goes last. There is no arrow between `add_up` and `staples`: `staples` receives a number and does not care who worked it out.

## Test each part on its own

| Call | It has to return |
| --- | --- |
| `add_up([15, 20, 5])` | 40 |
| `add_up([])`, the empty list | 0 |
| `staples(39)` | 1 |
| `staples(40)` | 2 |
| `order([15, 20, 5], 3)` | 6 |

To test the boundary of `staples` you write 40 and that is it. If everything were together, you would have to invent chapters that add up to 40. And if something comes out wrong, you know which function to look at first.

The last row is needed anyway. Both parts can be right and the join, wrong: for example, if `order` passed the copies to `staples` instead of the pages.

## When a function is one too many

Someone wants to split further and proposes this:

```python
def limit():
    return 40
def reaches(pages):
    return pages >= limit()
def staples(pages):
    if reaches(pages):
        return 2
    return 1
```

It does the same. But to understand a single decision you have to read three functions, and `limit` receives nothing and decides nothing. To separate a part, look for a reason:

- You can say in one sentence what it receives and what it returns, and that is not just repeating its only line.
- You can test it on its own with a case worked out by hand.
- It is used more than once, or it takes a problem off the hands of whoever calls it.

They do not all have to hold, and there can be several good ways to split.

## Going through it twice

If one function adds up the list and another counts its values, the list is gone through twice: with 3 chapters that is 6 visits and with 1000, 2000. It is double the visits, not the square, and in exchange each function is tested on its own.

## Decide before testing

Fictional case. A cinema opens another screen if the tickets sold in the day reach 200. There is already a function `add_up(sales)`. To decide, someone writes `worth_it(sales)`, which calls `add_up`. Someone else writes `worth_it(total)`, which receives the sum already done. Draw the arrows of each version. Which one can be tested if `add_up` is not written yet? Keep your decision for the check.

## To take away

- Defining keeps; calling makes it work. The argument goes in through the parameter.
- `return` returns a value and ends the call. `print` only shows. Without `return`, `None` comes back.
- Names created inside do not exist outside.
- Test each part on its own, starting with the ones that need no others. Then test the join.

`for` and lists are explained in our own words from [The Python Tutorial, sections 3.1.3](https://docs.python.org/3.14/tutorial/introduction.html#lists) [and 4.2](https://docs.python.org/3.14/tutorial/controlflow.html#for-statements), by the Python Software Foundation. Link only. The dependency graph and the reasons for splitting are an adaptation of Wikipedia contributors, [Dependency graph](https://en.wikipedia.org/w/index.php?title=Dependency_graph&oldid=1384855970) and [Function (computer programming)](https://en.wikipedia.org/w/index.php?title=Function_(computer_programming)&oldid=1392708025). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, criteria for not splitting too much, and our own programs, table and examples.
