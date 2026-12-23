---
original: dc22485702c7
---
# What goes in, what comes back and what depends on what

Fictional cases. The outputs and the messages come from running each program with Python 3.14.3. With 3.11.11, 3.12.8 and 3.13.12 the same came out.

## 1. Predict and run

| Step | Line | Inside which function | What happens | Out |
| --- | --- | --- | --- | --- |
| 1 | 1 | none | `price` exists | |
| 2 | 5 | none | `total` exists | |
| 3 | 8 | none | `delivery` refers to 500 | |
| 4 | 9 | none | calls `total`: `quantity` is 9 and `delivery` is 500 | |
| 5 | 6 | `total` | calls `price`: `quantity` is 9 | |
| 6 | 2 | `price` | `9 >= 10` gives `False` | |
| 7 | 4 | `price` | returns 900 | |
| 8 | 6 | `total` | `amount` is 900 | |
| 9 | 7 | `total` | returns 1400 | |
| 10 | 9 | none | `print` receives the 1400 | `A: 1400` |

Python Tutor may show more steps, because it also marks the start and the end of each call. What matters is that the order of the lines is the same.

`A: 1400`, `B: 800` and `500` come out.

**On line 10,** the `delivery` inside is worth 0, which is the second argument. The one outside is still 500. They are two names spelled the same.

**With `print(amount)` at the end** the three lines from before come out and the program stops with a `NameError`: `amount` existed only inside `total`.

**With `print` instead of `return`** on line 7 five lines come out:

```text
1400
A: None
800
B: None
500
```

The function shows the result and returns `None`. The `1400` comes out first, because Python has to finish the call before carrying out the `print` outside.

**With `total(10)`** `A: 1400` comes out and it stops on line 10:

```text
TypeError: total() missing 1 required positional argument: 'delivery'
```

It is not enough that a `delivery` exists outside: the parameter is filled with an argument.

It does not show: what happens with negative quantities. The request does not say.

## 2. Investigate what changes outside

`300` and `[100, 200, 50]` come out.

| Moment | Arrows |
| --- | --- |
| Just when `note_down(orders)` starts | `orders` and `items` go to the same list |
| Just when line 2 finishes, in the call on line 8 | `bill` is still at the 300; `amount` moved to a 350 |

When each call starts, the parameter refers to the same object as the argument. Class 10 showed it with two names: `copy = bookings` does not make another 40. Class 12 showed it with a list. What comes next is different:

- Line 2 **moves a name**. It works out a 350 and the arrow of `amount` goes to that number. The 300 does not change and `bill` is still there.
- Line 5 does not move any arrow: it **changes the object**. The list changes on the inside. Since `orders` refers to that same list, the change is seen from outside.

**For `350` to come out:** line 8 becomes `bill = surcharge(bill)`. Changing line 10 to `print(surcharge(bill))` also works.

**With `orders = note_down(orders)`** the last output is `None`. `note_down` has no `return`. The list changed, but `orders` no longer refers to it.

**With `items = items + [50]`** the last output is `[100, 200]`. `+` makes another list and the assignment moves only `items`. It is the same thing that happened with `amount`.

**The corrected sentence:** “In both cases, the parameter refers to the same object as the argument. Making the name inside refer to something else changes nothing outside. Changing the object on the inside, with `append` or with `count[key] = value`, does. A number cannot be changed on the inside.”

It does not show: that it is always better to avoid `append` inside a function. It shows that you have to know whether the function changes what it receives.

## 3. Rebuild someone else’s functions

**Game A.** It allows two orders. This is one:

```python
def fine(days):
    if days <= 7:
        return 0
    extra = days - 7
    return extra * 20
print(fine(7), fine(10))
```

In the other, `extra = days - 7` goes before the `if`. The calculation is always done, even if sometimes it is not used, and the result is the same. The line with the call always goes last, because before that `fine` does not exist.

`    print(extra * 20)` is left over. In place of the `return`, `60` and then `0 None` come out.

There is an order that shows `0 60` and does not comply: putting `return extra * 20` before the `if`. With 7 and with 10 it matches, but with 5 days it returns −40.

**Game B.** It allows three. This is one:

```python
def add_up(minutes):
    total = 0
    for m in minutes:
        total = total + m
    return total
def notice(total):
    if total > 60:
        return "Long"
    return "Short"
total = add_up([20, 30, 25])
print(notice(total))
```

The sum is 75 and `Long` comes out. The arrows:

```text
total = add_up(...)  →  add_up
print(notice(total)) →  notice
print(notice(total)) →  total = add_up(...)
```

Each point goes after the ones it needs. That leaves three orders: `add_up`, `notice` and the two lines; `notice`, `add_up` and the two lines; or `add_up`, the line with the sum, `notice` and the `print`. There is no arrow between the two functions, and that is why they can swap places.

Inside each function only one order complies. Others also show `Long` with this list. For example, if `return "Short"` ends up at the end of `add_up`, it is never carried out, and `notice` returns `None` when the sum is 60 or less.

`notice(60)` returns `"Short"` and `notice(61)`, `"Long"`. “Go over 60” leaves the 60 out.

It does not show: that the sum is right with any list. For that you have to read the function, not only its output.

## 4. Modify and split your plan

**The modification:**

```python
def notice(total, limit):
    if total > limit:
        return "Long"
    return "Short"
```

The last line becomes `print(notice(total, 60))`. The three tests return `"Short"`, `"Long"` and `"Short"`.

**One possible way to split the raffle:**

```python
def add_up(sales):
    total = 0
    for s in sales:
        total = total + s
    return total
def count_big(sales):
    how_many = 0
    for s in sales:
        if s >= 1000:
            how_many = how_many + 1
    return how_many
def prize(total, big):
    if total < 5000:
        return 0
    return big * 500
sales = [1000, 3001, 999]
total = add_up(sales)
big = count_big(sales)
print(total)
print(big)
print(prize(total, big))
```

No function calls another: there are no arrows between them. The lines at the end are the ones that need all three.

| Call | Returns |
| --- | --- |
| `add_up([1000, 3001, 999])` | 5000 |
| `add_up([])` | 0 |
| `count_big([999, 1000])` | 1 |
| `count_big([])` | 0 |
| `prize(4999, 3)` | 0 |
| `prize(5000, 3)` | 1500 |

| List | Collected | Sales of 1000 or more | Prize |
| --- | --- | --- | --- |
| `[1000, 3001, 999]` | 5000 | 2 | 1000 |
| `[1000, 3000, 999]` | 4999 | 2 | 0 |
| `[]` | 0 | 0 | 0 |

The sale of 999 is there on purpose. Without it, a program that counts every sale, or that adds up only the big ones, would look right.

**In pencil:** this split goes through the list twice. With 4 sales that is 8 visits and with 8, 16. If the list doubles, so do the visits. A single function that adds and counts in the same round would make 4 and 8.

**Your split can be another one.** For example, `prize(sales)` can call `add_up` and `count_big`. It is valid, it has two arrows and it goes through the list four times if the other two results are also asked for outside. To check yours:

1. It gives the nine outputs in the table.
2. Each function can be described in one sentence that says what it receives and what it returns.
3. The ones that others need return their result with `return`. Showing it is not enough.
4. Each function uses only its parameters, what it creates inside and the functions it calls. It is tested on its own, or after the ones it needs.
5. Your tests for each function include the boundaries that belong to it: 999 and 1000 for the one that counts, and 4999 and 5000 for the one with the prize. The one that adds up is tested with some small sale.
6. The number of times you noted for going through the list matches the `for` loops that are carried out.

A program with a single function or with none can also give the nine outputs. In that case it passes these tests, but it does not meet the instruction to test each part on its own.

**The proposed function:** `is_big(sale)` can be defended or discarded. For: the boundary of 1000 stays in one place and is tested with two numbers, without making lists. Against: it is a comparison that already reads well in the `if`, and it is used only once. What counts is the reason you give.

It does not show: that your split is the best one. It shows that it complies and that it can be checked in parts.

## 5. The cabin

I would not sign the report as it stands. `to_pay` receives the people first and passes them to `stay` in the place of the nights. With 2 people and 7 nights:

| | It works out | It had to work out |
| --- | --- | --- |
| `stay` | 2 × 1000 + 7 × 200 = 3400 | 7 × 1000 + 2 × 200 = 7400 |
| `discount` | 500 | 500 |
| `to_pay(2, 7)` | 2900 | 6900 |

**Why it was not noticed:** the test of the whole program used 3 and 3. With both numbers equal, swapping them changes nothing. With any other pair it comes out wrong. Arguments are handed out by position, not by what they are called outside.

What the report says about `stay` and `discount` is true: on their own, they come out right. What fails is the join, and the only test of the join could not show it.

You can sign any of these three, or another one that says the same:

- “Rejected. With 2 people and 7 nights it gives 2900 and it should be 6900.”
- “Approved only when there are as many people as nights.”
- “Approved when line 8 says `stay(nights, people) - discount(nights)` and it is tested with two different numbers.” The program handed in is still not approved.

Rejecting it because `to_pay` receives the data in a different order from `stay` does not hold up. It is awkward, but it is not the fault: with line 8 corrected, it works. Neither does the boundary of 7, which is tested.

It does not show: what happens with 0 people or 0 nights. The job does not say.

That two names can refer to the same list is explained in our own words from the [Programming FAQ](https://docs.python.org/3.14/faq/programming.html), by the Python Software Foundation. Link only. The programs, tables and rulings are our own.
