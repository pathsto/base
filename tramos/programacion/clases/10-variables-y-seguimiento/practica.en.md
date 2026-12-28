---
original: 6cb28d7fc72a
---
# From the prediction to your program

**Allowed help: documentation.** The four readings and the [Python tutorial](https://docs.python.org/3.14/tutorial/introduction.html). Predictions are done without help. All cases are fictional. Number the lines of each program on your sheet, starting from 1.

**Where to run it.** On [Python Tutor](https://pythontutor.com/visualize.html), a free page that shows the program step by step. It does not ask for an account or for installing anything. It is in English.

1. In *Write code in* leave Python 3.11. Type the program with no spaces at the beginning of the lines.
2. Make sure *show strings and numbers as objects* is ticked, to see the arrows. The page usually remembers it.
3. Press *Visualize Execution*. Each *Next* carries out one line. The green arrow marks the one that has just been carried out and the red one, the next. If the program stops with an error, the page opens on that step and *Next* is disabled: press *First* and go on from there. If it is a `SyntaxError`, there are no steps and the message appears below the program.
4. If the program has `input`, a box appears on reaching that line. Type the answer and press *Submit*. The question and your answer also stay in the output.
5. To change something or try another answer, press *Edit this code*.

The page has ads and sometimes opens a notice asking for donations: close it and go on. Your program is sent to its server, so do not type personal data.

**If it does not open**, use the console at [python.org/shell](https://www.python.org/shell/), which does not ask for an account either. Type one line, press *Enter* and only then the next one. It does not show arrows. If a line gives an error, stop there: a whole program would not go on. The line number in that message is not the one on your sheet. If three dots (`...`) appear, the line was left unfinished: press Ctrl+C and type it again. To start another program, type `exit()`, press *Enter* and reload the page. If you only reload it, the earlier names are still there. **If you cannot use either of them**, do everything on paper and compare with the solution, which has the tables and the outputs. Write down that you did not run it.

**Before running** write the complete table, what you expect to come out and what would make you change your mind. **When comparing**, stop at the first difference, write what you had understood and do not erase your prediction. Close each part with something your tests do not show.

**You can do the class in two sessions.** Stop when you finish part 2.

## 1. Predict and run (35 min)

A print shop keeps count of its sheets. The program was written by someone else.

```python
sheets = 120
used = 35
left = sheets - used
print("Left", left)
used = used + 50
print("Left", left)
left = sheets - used
print("Left", left)
```

Copy the table, fill in the blanks and go on until line 8.

| Line | `sheets` | `used` | `left` | Out |
| --- | --- | --- | --- | --- |
| 1 | 120 | — | — | |
| 2 | 120 | ____ | — | |
| 3 | 120 | 35 | ____ | |
| 4 | 120 | 35 | ____ | ____ |

- Run the program and compare after each *Next*. If two arrows reach the same number, that is not enough to say that one name follows the other: look at what happens on the lines that come next.
- Whoever wrote it expected to see 85, 35 and 35. What did they believe about line 5? Move a single line so that this comes out.
- Go back to the original program. On line 4, take the quotes off `"Left"`. Predict what happens and what gets to come out. Then check it.

**To pick up again:** keep the table and mark the row you doubted most.

## 2. Investigate what changes (30 min)

```python
start = 8
end = start
start = start + 4
end = end + start
start = "closed"
print(start, end)
```

- Draw the names, the objects and the arrows after each line, from 1 to 5. Write what comes out.
- Run the program and compare each drawing with the one in Python Tutor. It does not matter where each object appears. What matters is which one each arrow reaches.
- After line 2, how many 8 objects are there? How many 8s would there be in the machine if you did `LDA 20` and `STA 21`?
- Predict what comes out if you swap lines 2 and 3. Check it and go back to the original.
- Change only the number on line 1 so that `end` finishes at 30. Find it with a calculation, without trying one by one.
- Change line 1 to `start = "8"`. Predict which line it stops on and with which type of error.
- Someone says: “In the original, line 5 also changes `end`, because `end` was worked out with `start`.” Correct the sentence.

**To pick up again:** keep the drawing for line 2 and the one for line 3. If you stop here, the next session starts with the strips in part 3.

## 3. Mixed lines (30 min)

Copy each line onto a strip of paper. Put the strips in order before running anything.

**Set A.** The program asks for some minutes, adds 10 of waiting time and shows the total in seconds. With 5, `900` has to come out. **There is one strip too many.**

```text
print(seconds)
minutes = int(text)
seconds = minutes * 60
minutes = text + 10
text = input("Minutes: ")
minutes = minutes + 10
```

**Set B.** All of them are used. `Before 600 now 750` has to come out.

```text
price = 250
print("Before", total, "now", price * quantity)
quantity = 3
total = price * quantity
price = 200
```

- Write your order for each set and its table. Then run it.
- In set A, which strip is left over? What would happen if you put it in place of the one with `int`?
- In set A, look for an order of the same five strips that runs without errors and shows another number.
- Say whether each set allows a single order. If it allows more, write them all and explain which strips can change places and why.

**To pick up again:** stick or copy the orders that worked.

## 4. Draw, modify and create (50 min)

**Draw it and shrink it.** A hall puts square tables together in a single row. One table alone seats 4 people, one per side. Nobody sits where two tables touch. How many people fit with 25 tables?

1. On paper, draw 1, 2 and 3 tables and write down how many people fit each time.
2. Someone drew only 2 tables and says: “It is 3 people per table”. Which of your drawings contradicts it?
3. Write a rule and its reason, pointing to the seats in the drawing. Use it to predict 4 tables and then draw them. Answer for 25.
4. Write the program: it receives the number of tables and shows the people. Try it with 3 and with 25.
5. What does it show with 0? Is that right? Say from what number your rule holds.

If the rule does not appear, mark the seats along the long sides of the row in one colour and the ones at the two ends in another.

A box office takes a fixed discount of 500 off each purchase.

```python
price = 1200
people = int(input("People: "))
total = price * people
discount = 500
total = total - discount
print("To pay:", total)
```

- Work out the table with 3 people and check it.
- **Modify a single assignment** so that the discount is 300 per person. Predict what comes out with 3 and with 1. Check it.
- Predict what comes out with 0 people in the original and in your version. Which of the two results would you show the box office as a problem?
- Go back to the original. Add a single line so that it also shows the total before the discount, without making up another name. Say between which lines it can go.

**Create a variant.** In a game, the points from two rounds come in, one at a time. After each round it has to show how many points have been accumulated. Use only two names: `total` and `points`.

- Write the plan in words. Then the program and its table with 12 and 7.
- Run it with 12 and 7, with 0 and 5, and with a pair you choose.
- Work out the table with letters: *a* for the first round and *b* for the second. Use it to say with which inputs your program holds.

**To pick up again:** keep your program and its three tests. Use a clean sheet for the last job.

## 5. The takings (20 min)

A theater refunds the money for each returned ticket. The request is to show how many tickets stayed sold and how much money was left.

```python
tickets = int(input("Sold: "))
price = 800
revenue = tickets * price
returned = int(input("Returned: "))
tickets = tickets - returned
print("Tickets:", tickets)
print("Revenue:", revenue)
```

The report says: “I tested it with 10 sold, with 25 and with 3, and there were no returns. Both outputs were right all three times. Both values are converted with `int`. It is approved for any show.”

Authorize it, reject it or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up again:** keep the verdict before opening the solutions. Write down what you expect the solution to confirm or contradict.

The programs, data and jobs are our own. For Python Tutor, by Philip Guo, only its use is described.
