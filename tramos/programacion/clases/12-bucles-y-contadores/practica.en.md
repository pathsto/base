---
original: 0379861fdbd4
---
# From someone else’s count to yours

**Allowed help: documentation.** The three readings and the Python tutorial, sections [4.2](https://docs.python.org/3.14/tutorial/controlflow.html#for-statements) and [5.5](https://docs.python.org/3.14/tutorial/datastructures.html#dictionaries). Predictions are done without help. All cases are fictional. Number the lines of each program on your sheet, starting from 1.

**Where to run it.** On [Python Tutor](https://pythontutor.com/visualize.html), free, with no account and nothing to install. It is in English.

1. Leave Python 3.11 and type the program. After a colon, the page shifts the next line by itself. **Each time you press the backspace key on an empty line, you go back four spaces.** To go from a line with eight spaces to the margin, press it twice.
2. Untick *show strings and numbers as objects*. Lists and dictionaries are still shown with arrows, and the drawing is clearer.
3. Press *Visualize Execution* and move on with *Next*. Watch how the red arrow goes back to the `for` line. If the output does not fit in its box, enlarge it from the corner.
4. If the program stops with an error, the page opens on that step: press *First* and go on from there. To change something, press *Edit this code*.

Your program is sent to its server, so do not type personal data. If a notice asking for donations appears, close it and go on.

**If it does not open**, use the console at [python.org/shell](https://www.python.org/shell/). It also shifts the line by itself and shows three dots (`...`) while the loop is still open. The backspace key goes back four spaces at a time. When you finish the body, press *Enter* on an empty line: the whole loop is carried out there. Then type what goes at the margin. To start another program, type `exit()`, press *Enter* and reload the page. If you only reload it, the earlier names are still there. **If you cannot use either of them**, do everything on paper and compare with the solution, which has the tables and the outputs. Write down that you did not run it.

**If Python gives an `IndentationError` or a `SyntaxError`**, check the colons and count the spaces of the line it marks and of the one above. **If a program does not end**, press Ctrl+C in the console. In this practice, the ones that do not end are decided on paper.

**Before running** write the table, what comes out and what would make you change your mind. **When comparing**, stop at the first difference and do not erase your prediction. Close each part with something your tests do not show.

**You can do the class in two sessions.** Stop when you finish part 2.

## 1. Predict and run (30 min)

A library writes down how many books it lent each day. The program was written by someone else.

```python
loans = [4, 0, 7, 2, 0]
days = 0
books = 0
for amount in loans:
    days = days + 1
    books = books + amount
print("Days:", days)
print("Books:", books)
```

Copy the table and complete it, with one row per round.

| Round | `amount` | `days` | `books` |
| --- | --- | --- | --- |
| before the loop | — | 0 | 0 |
| 1 | ____ | ____ | ____ |

- Run the program and compare at the end of each round. Which of the two variables is a counter? What does the other one gather?
- Move line 3 inside the loop, as the first line of the body. Predict both outputs and run it.
- With that same change, make up a list of five days, with at least one number other than 0, in which the fault does not show.
- Go back to the original. Add four spaces in front of lines 7 and 8. Predict how many lines come out and which are the last two.
- Go back to the original. Change the list to `[]`. Predict what comes out in the original and what comes out if line 3 is inside the loop.

**To pick up later:** keep the table and mark the prediction you doubted most.

## 2. Investigate why it works (30 min)

A plant nursery counts the plants that are 20 centimeters tall or more.

```python
heights = [12, 25, 20, 9]
tall = 0
for height in heights:
    if height >= 20:
        tall = tall + 1
print("Tall:", tall)
```

- Make the table with three columns: already visited, how many are left and `tall`. One row before starting and one after each round. Run it and compare.
- Write the invariant and defend it in three steps: at the start, in each round and on leaving.
- Someone proposes two other sentences. **Sentence 1:** “`tall` is the number of rounds done so far”. **Sentence 2:** “`tall` is not greater than the number of plants already visited”. For each one, say whether it holds in all the rows and whether it is enough to guarantee the final result.
- Which quantity decreases? Which line of the program makes it go down?

Now look at this other one. **Do not run it yet.**

```python
liters = 6
while liters != 0:
    liters = liters - 2
print("Empty")
```

- Make the table with 6. Does it end? Make it with 5 until you can decide.
- `liters` goes down in each round in both cases. Why is that not enough to guarantee that it ends?
- With which whole numbers in line 1 does it end? Change only the condition so that it ends with any whole number.
- Run the original with 6 and your version with 5.

**To pick up later:** keep the invariant and the list of numbers that end. If you stop here, the next session starts with the strips in part 3.

## 3. Mixed lines (30 min)

Copy each line onto a strip of paper, with its spaces. The spaces do not change. Put the strips in order before running anything.

**Set A.** A street market counts how many sales reached 1000 and how many there were in total. `Large: 2 of 4` has to come out. **One strip is left over.**

```text
    if amount >= 1000:
print("Large:", large, "of", total)
    large = 0
total = 0
        large = large + 1
sales = [300, 1500, 1000, 40]
    total = total + 1
large = 0
for amount in sales:
```

**Set B.** A bar counts how many times each drink was ordered. `{'tea': 2, 'coffee': 1}` has to come out. All of them are used.

```text
    else:
count = {}
        count[order] = 1
for order in orders:
print(count)
        count[order] = count[order] + 1
orders = ["tea", "coffee", "tea"]
    if order in count:
```

- Write your order for each set and its table, with one row per round. Then run it.
- In set A, which strip is left over? Predict what comes out if you use it, as the first line of the body, along with all the others.
- In set A several orders work. Which strips can be moved, and between which places? Count how many orders there are without writing them all.
- In set B, swap the two strips that have eight spaces. Predict in which round it stops and with which error.
- How many orders does set B allow? Explain why.

**To pick up later:** paste or copy one order that worked for each set.

## 4. Modify and make (40 min)

A neighborhood votes on where to hold a party. This program counts the votes.

```python
votes = ["square", "river", "square", "museum", "square"]
total = 0
for vote in votes:
    total = total + 1
print("Votes:", total)
```

- **First change.** Make it count only the votes for `"square"`. Predict, run it and also test with a list where nobody votes for the square.
- **Second change.** Make it count the votes for **each** place with a dictionary that starts empty. Make the table and run it. Also test with the empty list.
- At the end of that second program add `print("Club:", count["club"])`. Predict what gets to come out and how it finishes.
- The neighborhood asks to see the places without votes too: the possible ones are square, river, museum and club. Which line would you change? What happens now if a vote for `"bar"` appears?
- Go back to the second program. Between lines 1 and 2 add `draft = votes` and then `draft.append("river")`. Predict the output and draw the arrows. How many lists are there?

**Make a variant.** A community clothing bank receives garments and writes down the size of each one. It only sorts sizes S, M and L. The program has to show:

- how many garments there are of each of those three sizes, **even if there are 0**;
- how many garments are of any other size, in a single number.

With `sizes = ["M", "S", "XL", "M", "S", "M"]` this has to come out:

```text
{'S': 2, 'M': 3, 'L': 0}
Others: 1
```

- Write the plan in words, the program and its table.
- Test it with that list, with the empty list and with one you choose that has at least one L and two different sizes other than S, M and L. Predict before running.
- Write an invariant that relates the three values, `others` and the garments already visited.

**To pick up later:** keep your program and its three tests. Use a clean sheet for the last job.

## 5. Closing time at the grocery (20 min)

A grocery wants a slip with what there was at opening time and what was left at closing time.

```python
stock = {"bread": 9, "milk": 4}
opening = stock
sales = ["bread", "milk", "bread"]
for product in sales:
    stock[product] = stock[product] - 1
print("At opening:", opening)
print("At closing:", stock)
```

The report says: “I tested it with the sales list empty and both lines were right. With the three sales above, the closing gave 7 loaves of bread and 3 cartons of milk, which is correct. The loop ends, because the sales list does not change. There is no `KeyError`, because both products are in the dictionary. It is approved for any day”.

Authorize it, reject it or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up later:** keep your ruling before opening the solutions. Write down what you expect the solution to confirm or contradict.

The programs, data and jobs are our own. For Python Tutor, by Philip Guo, only its use is described.
