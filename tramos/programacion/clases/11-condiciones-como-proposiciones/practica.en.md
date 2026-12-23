---
original: dff040da7739
---
# From someone else’s condition to yours

**Allowed help: documentation.** The three readings and [section 4.1 of the Python tutorial](https://docs.python.org/3.14/tutorial/controlflow.html#if-statements). Predictions are done without help. All cases and their numbers are fictional. Number the lines of each program on your sheet, starting from 1.

**Where to run it.** On [Python Tutor](https://pythontutor.com/visualize.html), free, with no account and nothing to install. It is in English.

1. Leave Python 3.11 and type the program. After a line that ends with a colon, the page moves the next line in by itself. **Before typing `elif`, `else` or a line that no longer depends on the condition, press the backspace key once** to go back to the margin.
2. Press *Visualize Execution* and move on with *Next*. The red arrow marks the next line: look at which branch it goes to.
3. If there is an `input`, type the answer in the box and press *Submit*.
4. To try another answer press *Edit this code*. The page keeps the previous one in *Edit user inputs*: change it there and run again.

Your program is sent to its server, so do not type personal data. If a notice asking for donations appears, close it and go on.

**If it does not open**, use the console at [python.org/shell](https://www.python.org/shell/). Type the lines in order. After a colon it also moves the line in by itself, and three dots (`...`) appear while the `if` is still open. Before typing `elif` or `else`, press the backspace key once, as in Python Tutor. To close it, press *Enter* on an empty line before the first line that no longer belongs to that `if`. That is when it is carried out. To start another program, type `exit()`, press *Enter* and reload the page. If you only reload it, the earlier names are still there. **If you cannot use either**, do everything on paper and compare with the solution, which has the tables and the outputs. Write down that you did not run it.

**If Python gives a `SyntaxError` or an `IndentationError`**, check three things on the line it marks and on the one above: the colon, the four spaces, and that `elif` and `else` start in the same column as their `if`. In Python Tutor, the message appears below the program.

**Before running** write what each condition gives, what comes out and what would make you change your mind. **When comparing**, stop at the first difference and do not erase your prediction. Close each part with something your tests do not show.

**You can do the class in two sessions.** Stop when you finish part 2.

## 1. Predict and run (30 min)

A copy shop lowers the price of each copy if there are many.

```python
copies = int(input("Copies: "))
if copies < 10:
    price = 50
elif copies < 100:
    price = 40
else:
    price = 30
print("Total:", copies * price)
```

Copy the table and complete it. If a condition does not get to be worked out, write “not looked at”.

| In | `copies < 10` | `copies < 100` | `price` | Out |
| --- | --- | --- | --- | --- |
| 9 | ____ | ____ | ____ | ____ |
| 10 | ____ | ____ | ____ | ____ |
| 99 | ____ | ____ | ____ | ____ |
| 100 | ____ | ____ | ____ | ____ |

- Run the four cases and compare.
- The sign in the shop says: “Up to 10 copies, 50 each”. With which quantity can you tell that the program does not comply? Correct line 2.
- Go back to the original. Change `elif` to `if`. Predict with which quantities, from 1 up, the total changes. Test one that changes and one that does not.
- With that same change, what happens if 0 comes in? Is the output enough to know whether `price` changed?

**To pick up again:** keep the table and mark the boundary you doubted most.

## 2. Investigate a negation (30 min)

A library lends if the card is valid and there are no fines.

```python
valid = True
fine = False
if valid and not fine:
    print("Lend")
else:
    print("Do not lend")
```

- Build the truth table of `valid and not fine`, with its four rows. Run the four cases by changing lines 1 and 2.
- Someone wants the “Do not lend” branch to go first. Write the condition in two ways: one with `not` in front of a parenthesis and another with De Morgan, without that parenthesis.
- One classmate proposes `not valid and fine`. Another, `not valid and not fine`. Add a column for each proposal and mark in which rows each one is wrong.
- Run, for each proposal, a case that rules it out.
- Another library lends if the debt is 0 and there are fewer than 3 books on loan: `debt == 0 and books < 3`. Write the condition **not** to lend, without `not`. Say what it gives with debt 0 and 2 books, and with debt 0 and 3 books.

**To pick up again:** keep the table with all its columns. If you stop here, the next session starts with the strips in part 3.

## 3. Mixed lines (30 min)

Copy each line onto a strip of paper, with its spaces. The spaces do not change. Put the strips in order before running anything.

**Set A.** In a museum, children under 6 do not pay. From 6 to 17 they pay 700. From 18 up, 1400. **There is one strip too many.**

```text
    fee = 1400
elif age < 18:
print("Fee:", fee)
if age < 6:
    fee = 700
elif age <= 18:
age = int(input("Age: "))
    fee = 0
else:
```

**Set B.** A store takes 500 off if the purchase reaches 4000. Shipping costs 300, but it is free if the total, **already discounted**, reaches 5000. All of them are used.

```text
    shipping = 0
if total >= 4000:
print("To pay:", total + shipping)
shipping = 300
if total >= 5000:
total = int(input("Purchase: "))
    total = total - 500
```

- Write your order for each set. Predict what comes out of A with 5, 6, 17 and 18, and of B with 3999, 4000, 5000 and 5500. Then run it.
- In set A, which strip is left over? Which ages are charged wrongly if you use it instead of the other one?
- In set B, put the shipping block before the discount block. With which purchases, counted in whole units of money, does the output change?
- In set B there are two `if`s and not an `elif`. What would break with `elif`?
- Say whether each set allows a single order. If it allows more, write them all and explain which strip can move and why.

**To pick up again:** stick or copy the orders that worked.

## 4. Modify and create (40 min)

To get on a ride in a square you have to be from 100 to 140 centimeters tall, both included. These are made-up numbers: they are no use as a safety rule.

```python
height = int(input("Height: "))
if height >= 100 and height <= 140:
    print("Get on")
else:
    print("Do not get on")
```

- Rewrite it so that the first branch is the “Do not get on” one, without using `not`. Predict and run 99, 100, 140 and 141.
- Someone did it with `height < 100 and height > 140`. With which heights does it say “Do not get on”?
- Now anyone under 100 can get on with an adult. The maximum of 140 still holds for everyone. Add after line 1 `adult = input("With an adult? (yes/no): ")`, where the answer is `yes` or `no`, in lowercase. Change the condition of the original program. Test 90 with `yes`, 90 with `no`, 120 with `no`, 150 with `yes` and 150 with `no`.

**Create a variant.** The sign at a park shows **a single** notice:

- `Closed`, with a wind of 60 or more.
- `Take care`, if it is not closed and at least one of these two things happens: the wind is 40 or more, or it is raining.
- `Open`, in all other cases.

The program receives the wind, a whole number, and then whether it is raining, with `yes` or `no`.

- Write the plan in words and the program.
- Choose at least six tests. They have to go through all the branches and through both wind boundaries, with the exact value and the one next to it. At least one has to give a different notice only because it is raining. Predict them all before running.
- Explain why more than one notice cannot come out and why the sign cannot stay empty.

**To pick up again:** keep your program and its tests. Use a clean sheet for the last job.

## 5. The reserved table (20 min)

A diner takes bookings for 2 to 8 people, both numbers included. On Mondays it takes none. Whoever is in charge always types whole numbers, and the day goes from 1, Monday, to 7, Sunday.

```python
people = int(input("People: "))
day = int(input("Day: "))
if people < 2 and people > 8 or day == 1:
    print("No booking")
else:
    print("Booking")
```

The report says: “I tested it on a Tuesday with 2, with 5 and with 8, and on a Monday with 4. All four outputs were right. I went through both branches and both boundaries. It is approved for any group and any day.”

Authorize it, reject it or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up again:** keep the verdict before opening the solutions. Write down what you expect the solution to confirm or contradict.

The programs, data and jobs are our own. For Python Tutor, by Philip Guo, only its use is described.
