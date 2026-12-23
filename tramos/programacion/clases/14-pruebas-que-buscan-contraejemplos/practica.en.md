---
original: b3391cdb5fbf
---
# From suspicion to report

**Allowed help: documentation.** The three readings and [section 4 of the Python tutorial](https://docs.python.org/3.14/tutorial/controlflow.html). Expected results and predictions are done without help. No assistant is needed: the “suggested” code is already written here. All cases are fictional. Number the lines of each program on your sheet, starting from 1.

**Where to run it.** On [Python Tutor](https://pythontutor.com/visualize.html), free, with no account and nothing to install.

1. Leave Python 3.11 and type or paste the program. If you type it, the backspace key on an empty line goes back four spaces. At the end add one line per test, with the call and the expected result: `print(total(20), 800)`.
2. Press *Visualize Execution* and then *Last*, to go straight to the output. If the output does not fit in its box, enlarge it from the corner.
3. Compare the two numbers on each line. To change something, press *Edit this code*.

Your program is sent to its server, so do not type personal data. If a notice asking for donations appears, close it and go on.

**If it does not open**, use the console at [python.org/shell](https://www.python.org/shell/). Type one function at a time and press *Enter* on an empty line to close it. Then type the tests, one by one. **If you cannot use either of them**, follow each call with a pencil and compare with the solution, which has the outputs. Write down that you did not run it.

**If Python stops with an error**, read the last line. A `SyntaxError` or an `IndentationError` tells you that a sign is missing or that the spaces do not match: check the line it marks and the one above. A `NameError` is usually a misspelled name. If you copied it properly and the error is still there, that is a result too: write it down.

**Before running** complete two columns: the **expected result**, which comes from the request, and your **prediction**, which comes from reading the code. Do not erase them afterwards. Close each part with something your tests do not show.

**You can do the class in several sessions.** The best places to stop are three: before starting this practice, when you finish part 2 and when you finish part 5, before the planted error.

## 1. The boundary and each side (25 min)

A mail service asks for this: **“Parcels are weighed in whole kilos, from 1 up. Up to 2 kilos they cost 300. From 3 to 10 kilos they cost 500. More than 10 is not accepted: return `None`”**. Someone sends this function with its three tests.

```python
def shipping(kilos):
    if kilos <= 2:
        return 300
    if kilos < 10:
        return 500
    return None
print(shipping(1), 300)
print(shipping(5), 500)
print(shipping(12), None)
```

Copy the table and complete it with six cases: the values where the request changes its rule and the ones right next to them.

| Kilos | Sentence of the request that decides | Expected | Prediction | Returns |
| --- | --- | --- | --- | --- |
| ____ | ____ | ____ | ____ | ____ |

- Run the three tests from the message and your six cases. Which one is the counterexample?
- The correction takes one line. Make it and run everything again.
- With the corrected function, make these changes one at a time. Before running, say which single case of your table uncovers it. Go back to the corrected function between one and the next.
  - Line 2 says `kilos < 2`.
  - Line 2 says `kilos <= 3`.
  - Line 4 says `kilos <= 11`.
- How many of those three changes do the tests in the original message uncover?

**To pick up again:** keep the table with its two columns from before running.

## 2. Which of the four? (35 min)

A plant nursery asks for this: **“You receive the temperature of each day, in order. Return the number of the first day under 10 degrees. The first day is 1. If there was none, return 0”**. Four versions arrived.

```python
def cold_a(degrees):
    day = 0
    cold = 0
    for d in degrees:
        day = day + 1
        if d < 10:
            cold = day
    return cold
def cold_b(degrees):
    day = 0
    for d in degrees:
        day = day + 1
        if d < 10:
            return day
    return 0
def cold_c(degrees):
    day = 0
    for d in degrees:
        day = day + 1
        if d < 10:
            return day
    return day
def cold_d(degrees):
    day = 0
    for d in degrees:
        day = day + 1
        if d <= 10:
            return day
    return 0
d = [15, 8, 12]
print(cold_a(d), cold_b(d), cold_c(d), cold_d(d))
```

- Write the expected result for `[15, 8, 12]`, `[8, 15, 7]`, `[15, 12]`, `[10, 9]` and `[]`.
- Make a table with one row per list and one column per version. Fill it in with your predictions. Then run, changing the second-to-last line, and mark what does not match the request.
- Which list uncovers each wrong version? Which lists uncover none?
- One list can uncover two versions at once. Look for one. What is the smallest number of lists that uncovers all three wrong versions? Explain why it cannot be done with fewer.
- One version passed everything. Write what you can claim with your tests. Then look for a reason that holds for any list: what is known about the days already visited each time the loop is about to do another round?

**To pick up again:** keep the table and your reason. If you stop here, the next session starts with the suggested code in part 3.

## 3. Two suggestions with an explanation (30 min)

**First.** A neighborhood asks for this: **“People vote between the square and the river. Return the place with more votes. If they have the same number, also if nobody voted, return `"tie"`”**. An assistant answered:

```python
def winner(votes):
    count = {"square": 0, "river": 0}
    for vote in votes:
        count[vote] = count[vote] + 1
    if count["square"] >= count["river"]:
        return "square"
    return "river"
```

“It counts the votes in a dictionary and compares. I tested it with `["square", "square", "river"]`, with `["river"]` and with `["square", "river", "river"]`. It works in all cases”.

- Check its three tests. Are they true?
- What is the boundary here? Write three lists: one right on the boundary and one on each side. Run and write down.
- Look for the shortest counterexample there is.
- What happens with a vote for `"museum"`? Is it a counterexample?
- Write the report in three lines. Do not fix the function.

**Second.** A workshop asks for this: **“The first 8 hours carry no surcharge. Each hour after the eighth adds 100”**. The assistant sent the function and the tests as well:

```python
def surcharge(hours):
    if hours <= 8:
        return 0
    return (hours - 8) * 100
print(surcharge(7), 0)
print(surcharge(8), 100)
print(surcharge(10), 200)
```

- Predict and run. One test does not match. Who is right? Quote the sentence from the request.
- Someone proposes changing line 2 to `if hours < 8:` and line 4 to `return (hours - 7) * 100`. Which tests pass now? And what happens with the request?
- Write the set of tests you would leave, with the boundary and each side.

**To pick up again:** keep the two reports.

## 4. Tests first (50 min)

A library asks for this: **“You receive a list with the days late of each return. Up to 3 days there is no fine. After that it is 50 for each day over 3, with a cap of 400 per return. Return the total fine. If there were no returns, it is 0”**.

1. **Tests.** Before writing any Python, put together two sets. One for `fine_one(days)`, which returns the fine for a single return. Another for `fine_total(delays)`. For each test, write down the input, the expected result and why you chose it. Look for the **two** boundaries in the request.
2. **Wrong programs.** Five people misunderstood or wrote it differently. For each one, use a pencil to look for **one** of your tests in which it returns something different from the expected result, and write down what it would return. If you have none, try adding one. For one of the five you will not find any: when you think you have reached that one, stop looking and go on.
   - Person 1: if there are more than 3 days, charges 50 for **all** the days, with the cap of 400.
   - Person 2: forgets the cap.
   - Person 3: applies the cap of 400 only once, to the sum.
   - Person 4: counts only the first return in the list.
   - Person 5: with fewer than 3 days returns 0. With 3 or more does the sum `(days - 3) * 50`, with the cap per return.
3. **The one you could not separate.** Which one is it? Explain with a sum why no correct test separates it. If you did not find the reason, write down which cases you tried.
4. **Your program.** Write the two functions and run your tests. If one does not match, reread the request first. If the request confirms the expected result, write down the counterexample and follow that call with a pencil, line by line, before touching anything. If it does not turn up in ten minutes, leave it written down and look at the solution.
5. **What is left.** Write two things you did not test and one question for whoever made the request.

**To pick up again:** keep the tests with the date or time when you wrote them. Use a clean sheet for the last job.

## 5. The medal (20 min)

A gym asks for this: **“You receive the minutes a person trained each day, in order. Return `True` if they trained three days in a row or more. If not, `False`”**.

```python
def medal(minutes):
    in_a_row = 0
    for m in minutes:
        if m > 0:
            in_a_row = in_a_row + 1
        else:
            in_a_row = 0
    return in_a_row >= 3
```

The report says: “I ran six tests and wrote the expected results first. Typical: `[20, 0, 30, 40]`, `False`. Empty: `[]`, `False`. Boundary and each side: `[0, 20, 30]`, `False`; `[20, 30, 40]`, `True`; `[20, 30, 40, 50]`, `True`. Repeats: `[20, 20, 20]`, `True`. All six match. I used every kind of case. It is approved for any list”.

Authorize, reject or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up again:** keep the ruling before opening the solutions. If you stop here, the next session starts with the planted error. Leave in writing what you expect the solution to confirm or contradict.

The programs, requests, data and jobs are our own. Of Python Tutor, by Philip Guo, only the use is described.
