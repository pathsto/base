---
original: e8f3b423554d
---
# From someone else’s function to your plan

**Allowed help: documentation.** The three readings and [section 4.8 of the Python tutorial](https://docs.python.org/3.14/tutorial/controlflow.html#defining-functions). Predictions are done without help. All cases and their numbers are fictional. Number the lines of each program on your sheet, starting from 1.

**Where to run it.** On [Python Tutor](https://pythontutor.com/visualize.html), free, with no account and nothing to install. It is in English.

1. Leave Python 3.11, tick *show strings and numbers as objects* to see the arrows, and type the program. After a line that ends with a colon, the page moves the next line in by itself. **When a line is moved in less than the one above, press the backspace key once for each level** before typing it.
2. Press *Visualize Execution* and move on with *Next*. The red arrow marks the next line. When a function is called a box appears with its names, and *Return value* shows what it returns.
3. To change something press *Edit this code*.

Your program is sent to its server, so do not type personal data. If a notice asking for donations appears, close it and go on.

**If it does not open**, use the console at [python.org/shell](https://www.python.org/shell/). Three dots (`...`) appear while the function is still open. To close it, press *Enter* on an empty line before the first line that no longer belongs to that function. Do the same between one function and the next. There is one difference: if a line is just a call, such as `cost(3)`, the console shows what it returns. In a program nothing comes out. To start another program, type `exit()`, press *Enter* and reload the page. If you only reload it, the earlier names are still there. **If you cannot use either**, do everything on paper and compare with the solution, which has the tables and the outputs. Write down that you did not run it.

**If Python gives a `SyntaxError` or an `IndentationError`**, check the colons, the parentheses and the spaces on the line it marks and on the one above. **If it gives a `NameError`**, see whether the name is spelled right and whether it was created inside a function.

**Before running** write what comes out and what would make you change your mind. **When comparing**, stop at the first difference and do not erase your prediction. Close each part with something your tests do not show.

**You can do the class in several sessions.** There are three best places to stop: before starting this practice, when you finish part 2 and when you finish part 5, before the planted error.

## 1. Predict and run (30 min)

A copy shop charges 100 for each copy, or 80 if there are 10 or more. Someone else wrote the program.

```python
def price(quantity):
    if quantity >= 10:
        return quantity * 80
    return quantity * 100
def total(quantity, delivery):
    amount = price(quantity)
    return amount + delivery
delivery = 500
print("A:", total(9, delivery))
print("B:", total(10, 0))
print(delivery)
```

Copy the table and continue it until the first line comes out.

| Step | Line | Inside which function | What happens | Out |
| --- | --- | --- | --- | --- |
| 1 | 1 | none | `price` exists | |
| 2 | 5 | none | ____ | |
| 3 | 8 | none | `delivery` refers to 500 | |
| 4 | 9 | none | calls `total`: `quantity` is ____ and `delivery` is ____ | |
| 5 | ____ | `total` | ____ | |

- Write the three lines that come out. Run the program and compare step by step.
- In the call on line 10, what is the `delivery` inside worth? And the one outside?
- Add `print(amount)` at the end. Predict what happens and what gets to come out.
- Go back to the original. On line 7, change `return amount + delivery` to `print(amount + delivery)`. Predict **all** the lines that come out, in order.
- Go back to the original. On line 10, write `total(10)`. Predict what comes out and which error it stops with.

**To pick up again:** keep the table and mark the step you doubted most.

## 2. Investigate what changes outside (30 min)

`append` adds an element at the end of the list, as in class 12.

```python
def surcharge(amount):
    amount = amount + 50
    return amount
def note_down(items):
    items.append(50)
bill = 300
orders = [100, 200]
surcharge(bill)
note_down(orders)
print(bill)
print(orders)
```

- Predict the two lines that come out. Run it and compare.
- Draw the names and their arrows at two moments: just when `note_down(orders)` starts and just when line 2 finishes, in the call on line 8.
- Change a single line outside so that the first output is `350`.
- Go back to the original. Change line 9 to `orders = note_down(orders)`. Predict the last output.
- Go back to the original. Change line 5 to `items = items + [50]`. Between lists, `+` makes a new list. Predict the last output.
- Someone says: “With a number, the function receives a copy. With a list, it receives the original.” Correct the sentence with what your drawings show.

**To pick up again:** keep the drawings. If you stop here, the next session starts with the strips in part 3.

## 3. Rebuild someone else’s functions (30 min)

Copy each line onto a strip of paper, with its spaces. The spaces do not change. Put the strips in order before running anything.

**Game A.** A library charges no fine up to 7 days late. After that it charges 20 for each day beyond 7. `0 60` has to come out. **One strip is left over.**

```text
    return extra * 20
        return 0
print(fine(7), fine(10))
    print(extra * 20)
def fine(days):
    extra = days - 7
    if days <= 7:
```

**Game B.** A radio station adds up the minutes of a program and shows `Long` if they go over 60. If not, `Short`. All of them are used.

```text
    return "Short"
        total = total + m
print(notice(total))
def notice(total):
    total = 0
total = add_up([20, 30, 25])
    if total > 60:
    return total
def add_up(minutes):
        return "Long"
    for m in minutes:
```

- Write your order for each game and predict what comes out. Then run it.
- In game A, what comes out if you use the leftover strip instead of the right one?
- In game B, make a point for each function and one for each of the other two lines with no spaces in front: the one that starts with `total =` and the one with `print`. Draw arrows to what each point needs in order to be carried out.
- Say whether each game allows only one order. If it allows more, write them all. In B, use the arrows to justify it.
- Test `notice` on its own with 60 and with 61.

**To pick up again:** stick down or copy the orders that worked.

## 4. Modify and split your plan (45 min)

**Modify.** In game B, the limit of 60 is fixed. Make `notice` receive it as a second parameter, `limit`. Change the call too so that the same as before comes out. Test `notice(60, 60)`, `notice(61, 60)` and `notice(61, 90)`.

**Split.** A school holds a raffle and notes each sale in a list. The program has to show three things:

- How much was collected.
- How many sales were of 1000 or more.
- The prize for the sellers: 500 for each of those sales. If less than 5000 was collected in total, the prize is 0.

1. **Plan.** Before writing Python, note each function on one line: name, what it receives and what it returns. Draw the arrows.
2. **Tests by hand.** For each function, two calls with the value you expect. Look for the boundaries: 1000 and 5000. For the one that counts, put a sale of 999 and one of 1000 in the same list. For the one that adds up, include a small sale.
3. **Each part on its own.** Write one function, test it and only then go on to the next. Start with one that needs no others. If a test gives something different, do not go on: redo that function in pencil, line by line, with the same value.
4. **All together.** Run the program with `[1000, 3001, 999]`, with `[1000, 3000, 999]` and with `[]`. Predict the nine outputs.
5. **In pencil.** How many times does your program go through the list? How many visits is that with 4 sales? And with 8?

Someone wants to add `is_big(sale)` to their plan, which returns `sale >= 1000`. Decide what you would do and why.

**To pick up again:** keep your plan, your arrows and your tests. Use a clean sheet for the last job.

## 5. The cabin (20 min)

A cabin charges 1000 per night and 200 per person, only once. With 7 nights or more, it takes off 500.

```python
def stay(nights, people):
    return nights * 1000 + people * 200
def discount(nights):
    if nights >= 7:
        return 500
    return 0
def to_pay(people, nights):
    return stay(people, nights) - discount(nights)
print(to_pay(3, 3))
```

The report says: “I tested `stay` on its own with 2 nights and 5 people, and `discount` on its own with 6 and with 7 nights. They came out right. Then I tested the whole program with 3 people and 3 nights: 3600 came out, which is what I expected. Each part works and so does the join. It is approved for any group.”

Approve, reject or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up again:** keep your ruling before opening the solutions. If you stop here, the next session starts with the planted error. Write down what you expect the solution to confirm or contradict.

What `append` and `+` between lists do is explained in our own words from [The Python Tutorial, section 3.1.3](https://docs.python.org/3.14/tutorial/introduction.html#lists), by the Python Software Foundation. Link only. The programs, data and jobs are our own. Of Python Tutor, by Philip Guo, only its use is described.
