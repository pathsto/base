---
original: f905cf4c000f
---
# The party at the hall

**Help allowed: documentation.** The four readings and the [Python tutorial](https://docs.python.org/3.14/tutorial/index.html). The calculations by hand and the predictions are done without help. The chat, the programs and the models are fictional.

**Where it runs.** On your computer, with Python 3 and without installing libraries. Save the program in a file called `window.py`. In a terminal open in that folder, run `python3 window.py`, or `py window.py` on Windows. **If you cannot run it**, do sections 1, 2 and 6 on paper; in sections 3, 4 and 5 predict, do the calculations with a calculator and compare with the outputs in the solution. Write down that you did not run it.

**Rounding.** Two decimals for memory and three for the number of times. A difference in the last one is fine. The program may show fewer decimals: `3.98` is 3.980 and `28.0` is 28.00.

**You can do it in several sessions.** The best breaks are at the end of section 2 and at the end of section 4.

## 1. Five turns by hand (20 min)

Each word is a token. In each request the chat program sends all the earlier messages and the new question.

| Turn | Question | Reply |
| --- | --- | --- |
| 1 | the party is saturday and we are twenty people with two babies | remember that the hall closes at ten sharp |
| 2 | we want music and cold food | speakers are in the closet and there is fridge space |
| 3 | who is going to open the door | marta has the key and she lives next door |
| 4 | can we use the patio | yes but if it rains bring in the tables and chairs |
| 5 | make the shopping list for all of us | buy food for thirty people and juice for the children |

Before counting, write down an estimate: will the sum of the five requests be similar to the last request, twice as much or more?

1. Count the tokens in each message.
2. Work out the five requests.
3. Write separately the last request, the sum of the five and the whole chat with reply 5.
4. Redo the sum the other way: how many requests each message goes in.
5. Compare with your estimate.

**If the two sums do not match**, redo the requests: each one is the previous one plus the reply that came back and the new question. If they still differ, count the words in each message again.

**To pick up again:** keep the table with the tokens in each message. It is used in sections 2 and 3.

## 2. The window fills up (20 min)

Now the window is 70 tokens and the reserve for the reply is 12.

1. What is the limit? Which requests fit in full?
2. **Program A: cuts the old part.** It removes whole messages, starting with the oldest, until the request fits. Which messages are left out in turn 5? How big is the request? And the sum of the five?
3. **Program B: summarizes.** It replaces turns 1 and 2 with this text: `saturday party with music and cold food that ends at ten`. Does it fit? Name two facts that are no longer there.
4. **Program C: gives an error.** What does the model receive in turn 5?
5. With program A, reply 5 talks about thirty people. What can you state by looking at the request? What do you not know? Propose a test and check that the request fits.

**If you are not sure where to stop**, after removing each message compare what is left with the limit, not with the window.

**To pick up again:** keep the numbers from program A. Python has to give the same.

## 3. The same calculation with a program (30 min)

These are the pieces it uses. Try the ones you do not remember.

| Piece | What it gives |
| --- | --- |
| `"open the door".split()` | the list `["open", "the", "door"]` |
| `len(["open", "the", "door"])` | `3` |
| `range(len(["open", "the", "door"]))` | the numbers 0, 1 and 2: one place in the list per pass |
| `messages[2][0]` | who is speaking in the third message: places are counted from 0 |
| `round(2.3456, 2)` | `2.35`: rounds to two decimals (used in sections 4 and 5) |
| `messages[2:]` | the list without the first two |
| `messages[:2]` | only the first two |
| `message[0]` and `message[1]` | who is speaking and what they say |

Copy the program and replace the three `____`.

```python
CHAT = [
    ["person", "the party is saturday and we are twenty people with two babies"],
    ["assistant", "remember that the hall closes at ten sharp"],
    ["person", "we want music and cold food"],
    ["assistant", "speakers are in the closet and there is fridge space"],
    ["person", "who is going to open the door"],
    ["assistant", "marta has the key and she lives next door"],
    ["person", "can we use the patio"],
    ["assistant", "yes but if it rains bring in the tables and chairs"],
    ["person", "make the shopping list for all of us"],
    ["assistant", "buy food for thirty people and juice for the children"],
]

def count(messages):
    total = 0
    for message in messages:
        total = total + len(message[1].split())
    return total

def trim(messages, limit):
    while count(messages) > limit:
        messages = messages[____:]
    return messages

def follow(window, reserve):
    print("window:", window, "reserve:", reserve)
    total = 0
    for i in range(len(CHAT)):
        if CHAT[i][0] == "person":
            full = CHAT[:i + 1]
            request = trim(full, ____)
            total = total + ____
            print("request:", count(request), "messages left out:", len(full) - len(request))
    print("sum of the requests:", total)

follow(1000, 12)
follow(70, 12)
```

Before running it:

- Why does `full` go up to `i + 1` and not up to `i`?
- Which five requests do you expect in each call?

Run it and compare with sections 1 and 2.

- **`NameError` with `____`**: there is still a blank to complete.
- **It does not finish**: stop it with Ctrl+C and look at `trim`. If it removes no message, the `while` goes round forever.
- **Turn 5 gives 64**: you compared with the window, without the reserve.
- **Another request does not match yours**: count the messages in that turn again. `print(count([CHAT[0]]))` shows how many tokens the first one has; change the 0 to see the others.

Then add a line at the end, `print(trim(CHAT[:9], 5))`. Predict what it shows. What should a chat program do in that case?

**To pick up again:** keep `window.py`. The sections that follow are added at the end.

## 4. Pairs in attention (20 min)

1. Draw a grid of 5 rows by 5 columns. Each row is a token; mark the ones it is compared with if it looks at the earlier ones and at itself. How many marks are there?
2. Without drawing, work out the pairs with 10 tokens. How many times as many as with 5?
3. Predict whether, with longer texts, that number of times goes up, goes down or stays the same.

Add this, complete the blank and run:

```python
def pairs(n):
    tally = 0
    for token in range(1, n + 1):
        tally = tally + ____
    return tally

for n in [5, 10, 100, 200, 400]:
    print(n, pairs(n), round(pairs(2 * n) / pairs(n), 3))
```

- `range(1, n + 1)` goes through the numbers from 1 to n. How many is token number 3 compared with?
- Compare the first two rows with your grid and your calculation, and the others with `n * (n + 1) / 2`.
- Someone wants to bring the pairs down to half and suggests sending half the tokens. Is it necessary to remove that many? Answer with the numbers for 200 and 100.

**If a row does not match**, look at the first one: if 5 does not give 15, check the blank you completed. If it does, redo your calculation.

**To pick up again:** keep the output with your prediction next to it.

## 5. Memory to store the parameters (25 min)

A machine has **12 GiB** free. There are two models:

| Model | Parameters |
| --- | --- |
| North | 7000 million |
| South | 6200 million |

1. With a calculator, work out the GB and the GiB of each one with 4, 2 and 1 byte per number. Use 1 GiB = 1,073,741,824 bytes.
2. Mark in which cases the parameters fit. In which one does the answer change if you compare the model’s GB with the machine’s 12 GiB?

Add this, complete it and compare. `2 ** 30` is 2 to the power of 30.

```python
def memory(millions, bytes_per_number):
    total = millions * 10 ** 6 * bytes_per_number
    return [round(total / 10 ** 9, 2), round(total / ____, 2)]

for model in [["North", 7000], ["South", 6200]]:
    for b in [4, 2, 1]:
        print(model[0], b, memory(model[1], b))
```

If a number differs by more than the last decimal, look first at what you divided by: 10⁹ for GB and 2³⁰ for GiB.

3. Choose a model and its bytes per number to try on that machine. What is left to find out before saying that it is any use?
4. The last request of the chat goes from 76 to 152 tokens. Which of these numbers change: the parameters, their memory, the pairs in each attention?

**To pick up again:** keep the table and your choice before opening the next case.

## 6. The rules that got lost (20 min)

Fictional case. A cooperative built an assistant for its members. The first message of each chat is the rules: 1800 tokens. After that, each question has 100 tokens and each reply, 400. The window is 4000 and the reserve is 500. The program resends everything and, if it does not fit, removes whole messages starting with the oldest.

Up to the fourth question, the replies follow the rules. From the fifth on, they give deadlines that are not in them. This report arrives:

> “Five questions of 100 tokens are 500: we are miles away from 4000. It is not a window problem. The model gets tired of the rules. We ask to change to one with twice the parameters”.

Authorize it, reject it or set a condition. Hand in what you would sign: your calculations, one concrete change, the test that would cast doubt on it and its limit.

The chat, the programs and the cases are our own.
