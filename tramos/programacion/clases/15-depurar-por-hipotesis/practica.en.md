---
original: deac13fc9ffb
---
# From the wrong result to the line

**Allowed help: documentation.** The three readings and [section 4 of the Python tutorial](https://docs.python.org/3.14/tutorial/controlflow.html). Hypotheses, expected values and predictions are done without help. All cases are fictional. Number the lines of each program on your sheet, starting from 1.

**Where to run it.** On [Python Tutor](https://pythontutor.com/visualize.html), free, with no account and nothing to install.

1. Leave Python 3.11 and type or paste the program with its tests. If you type it, the backspace key on an empty line goes back four spaces.
2. Press *Visualize Execution* and then *Last*, to go straight to the output. The page also lets you see the values step by step: in this class, do not look at them until you have written your hypothesis.
3. To add a `print` or correct something, press *Edit this code*.

Your program is sent to its server, so do not type personal data. If a notice asking for donations appears, close it and go on.

**If it does not open**, use the console at [python.org/shell](https://www.python.org/shell/). Type one function at a time and press *Enter* on an empty line to close it. Then type the tests, one by one. To change a function, type the whole of it again. **If you cannot use either of them**, follow each call with a pencil: when the instructions say “look”, work out what value the program has at that point. Compare with the solution, which has the values. Write down that you did not run it.

**If Python stops with an error**, read the last line. A `SyntaxError` or an `IndentationError` tells you that a sign is missing or that the spaces do not match. A `NameError` is usually a misspelled name. An `UnboundLocalError`, a `print` placed before the line that gives that name a value. None of the programs in this practice stops if it is copied properly.

**The log.** In each part keep this table. The first three columns are written **before** looking and are not erased.

| Hypothesis: where it starts | If it is true, you see | Ruled out by | You saw | What is left |
| --- | --- | --- | --- | --- |

**You can do the class in several sessions.** The best places to stop are three: before starting this practice, when you finish part 2 and when you finish part 5, before the planted error.

## 1. Three hypotheses and one look (25 min)

A book fair asks for this: **“You receive the price of each book a person takes. Prices are whole numbers greater than 0 and there is at least one. Add them up. If there are 3 books or more, take off 200. At the end add 50 for the bag”**.

```python
def add_up(prices):
    total = 0
    for price in prices:
        total = total + price
    return total
def count(prices):
    how_many = 0
    for price in prices:
        if price > 100:
            how_many = how_many + 1
    return how_many
def pay(prices):
    total = add_up(prices)
    how_many = count(prices)
    if how_many >= 3:
        total = total - 200
    return total + 50
print(pay([400, 300]), 750)
print(pay([400, 300, 100]), 650)
```

The second test gives `850 650`. There are three hypotheses:

- **A.** `add_up` gives a wrong total.
- **B.** `count` gives less than 3.
- **C.** `count` gives 3 and the discount is still not made.

1. Move them to the log. For each one, write what value you would see after line 14 and which one rules it out. If any of them needs another point, say which.
2. Choose **a single** `print` that lets you decide between the three. Between which lines does it go? Add it, run the test that fails and complete the log.
3. On which line does the failure show and on which one does it start?
4. Before correcting, use your explanation to announce another list that must also fail. Choose prices that add up to 200 or more, so that the payment does not go below 0. Check it.
5. Someone suggests changing line 15 to `if how_many >= 2:`. What happens with the two tests?
6. Correct it, repeat all the tests, take out the `print` and run once more.

**To pick up again:** keep the complete log.

## 2. Splitting a long calculation (35 min)

A catering house asks for this: **“The dish for each adult costs 300 and the one for each child, 200. Jugs cost 50 per adult and juices, 30 per child. Tableware costs 20 per person, whatever their age. With 30 people or more, 1000 is taken off”**.

```python
def party(adults, children):
    dishes = adults * 300
    kids_menus = children * 200
    food = dishes + kids_menus
    jugs = adults * 50
    juices = adults * 30
    drinks = jugs + juices
    subtotal = food + drinks
    people = adults + children
    tableware = people * 20
    total = subtotal + tableware
    if people >= 30:
        total = total - 1000
    return total
print(party(10, 10), 6200)
print(party(20, 10), 8900)
```

`6200 6200` and `9200 8900` come out. You may already see the mistake. Do the search all the same: what you are practicing is how to find it when you do not see it.

1. For `party(20, 10)`, work out from the request what is expected in `food`, `jugs`, `juices`, `drinks`, `subtotal`, `tableware` and `total`, the last one before and after the discount.
2. A look shows **a single** value. Choose the first one so that it rules out as much as possible, whatever it says. Write the hypothesis it puts to the test.
3. Look, write down what is left and choose the next one. Go on until you reach a line.
4. After your first look, what did you know about `tableware`? Had you ruled it out?
5. Why did the test with 10 and 10 show nothing?
6. Someone suggests `return total - 300`. Say which test rules it out and with what value.
7. Correct it. Before running, write what is expected for `party(5, 8)` and what the uncorrected program returned. Repeat all three tests and take out what you added.

**To pick up again:** keep the log. If you stop here, the next session starts with the loop in part 3.

## 3. On which pass (40 min)

A game asks for this: **“You receive the points of each hand. A hand of 10 or more is worth double. Hands with a minus sign subtract. The total never stays below 0: if a subtraction leaves it there, it becomes 0”**.

```python
def match(hands):
    total = 0
    for points in hands:
        if total < 0:
            total = 0
        if points > 10:
            points = points * 2
        total = total + points
    return total
print(match([12]), 24)
print(match([5, 3, 10, 4, -40, 6, 10, 2]), 28)
print(match([4, -5]), 0)
```

`24 24`, `18 28` and `-1 0` come out. Two tests fail. One failure at a time: start with the long list.

1. Copy the table and complete “Expected” from the request, without looking at the code.

| Pass | `points` | Expected at the end of the pass | You see |
| --- | --- | --- | --- |
| 1 | 5 | ____ | ____ |
| … | | | |
| 8 | 2 | ____ | ____ |

2. Choose a pass to look at first and write what you rule out in each case. Then add a `print` as the last line of the loop body, with eight spaces, and run only the test with the long list. It shows all eight passes at once, and with eight you could simply read them all. Cover the output with a sheet to practice what you would do with eight thousand: uncover only the pass you chose, write down what it rules out and choose the next one, until you are left with one. If covering the screen is awkward, work out with a pencil what the program gives on the pass you chose, before looking at the output. At the end look at everything, complete “You see” and check whether it was the first one that does not match.
3. Which line is wrong on that pass? Correct **only that** and repeat all three tests.
4. Iván had looked only at pass 6 of the original program. He saw `6`, expected 6 and wrote: “From 1 to 6 there are no mistakes. The failure starts in 7 or in 8”. Which part is true and which is not?
5. One test still fails. Write a new hypothesis, with its value, and repeat the search. Why did the long list not show this second bug in its result?
6. Look for **two** different corrections for the second bug. Do both meet the request with any list? Give a reason.

**To pick up again:** keep the table and the two logs.

## 4. Your complete log (40 min)

A mirror maze asks for this: **“You receive, in order, the wristband number of each person who came in today. Each one pays 200 the first time of the day and 50 each of the following times. If 1000 or more is collected in total, 100 is donated. Return what is left in the till”**.

`wristband in seen` asks whether that number is in the list, just as with the keys of a dictionary.

```python
def fee(wristband, seen):
    if wristband in seen:
        return 50
    return 200
def collect(entries):
    total = 0
    for wristband in entries:
        seen = []
        total = total + fee(wristband, seen)
        seen.append(wristband)
    return total
def donate(total):
    if total >= 1000:
        return total - 100
    return total
def till(entries):
    total = collect(entries)
    return donate(total)
print(till([4, 8]), 400)
print(till([1, 2, 3, 4, 5]), 900)
print(till([1, 2, 3, 4, 1]), 850)
```

The third one gives `900 850`. This time the search is yours. Hand in:

- A log with **three hypotheses or more**, written before looking. At least one has to end up ruled out.
- The looks you took, in order, and why you chose the first one.
- Where the failure shows and where it starts.
- Another list, announced by your explanation, that also failed.
- The correction and all the tests repeated, now without the `print` lines you added for looking. Add an empty list and one with a wristband that comes in three times.
- What you would answer to someone who suggests leaving everything as it is and writing `return donate(total) - 50`.

**If you get stuck** for more than ten minutes, test `fee` and `donate` alone, with values you choose, as in class 13. If both do what they should, look at what they receive. If it still does not appear, write down how far you got and what you ruled out: that is handed in too.

**To pick up again:** keep everything. Use a clean sheet for the last assignment.

## 5. A report to sign (20 min)

A bakery asks for this: **“Each croissant costs 100. Out of every 5 croissants, one is free: with 5 you pay for 4 and with 10 you pay for 8. You receive how many a person takes, 1 or more. Return how much they pay”**.

```python
def free_ones(croissants):
    free = 0
    if croissants >= 5:
        free = 1
    return free
def price(paid):
    return paid * 100
def bill(croissants):
    free = free_ones(croissants)
    return price(croissants - free)
print(bill(10), 800)
```

The report says: “`bill(10)` gave 900 and 800 was expected. Hypothesis 1: `price` is wrong with 9. Seeing 900 ruled it out, and I saw 900. Hypothesis 2: `free_ones` is wrong with 10. Seeing 2 ruled it out, and I saw 1. The failure starts in `free_ones`: with 10 croissants it counts only one. Correction: after line 4 I added `if croissants >= 10:` with `free = 2`. I took out the `print` lines and repeated the tests. 4 gives 400, 5 gives 400, 9 gives 800, 10 gives 800 and 14 gives 1200. All five match. It is now corrected for any number”.

Authorize it, reject it or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up again:** keep the ruling before opening the solutions. Leave in writing what you expect the solution to confirm or contradict. If you stop here, the next session starts with the planted error.

The programs, requests, data and assignments are our own. Of Python Tutor, by Philip Guo, only its use is described.
