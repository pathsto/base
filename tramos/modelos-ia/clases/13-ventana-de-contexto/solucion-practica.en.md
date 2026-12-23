---
original: 98f4370ac931
---
# What was sent in each request

The outputs are from Python 3.14.3; 3.9.6 gave the same.

## 1. Five turns by hand

| Turn | Question | Reply | Request |
| --- | --- | --- | --- |
| 1 | 12 | 8 | 12 |
| 2 | 6 | 10 | 12 + 8 + 6 = 26 |
| 3 | 7 | 9 | 26 + 10 + 7 = 43 |
| 4 | 5 | 11 | 43 + 9 + 5 = 57 |
| 5 | 8 | 10 | 57 + 11 + 8 = 76 |

- **Last request:** 76.
- **Sum of the five:** 12 + 26 + 43 + 57 + 76 = 214.
- **Whole chat:** 76 + 10 = 86.

Per message: 12 × 5 + 8 × 4 + 6 × 4 + 10 × 3 + 7 × 3 + 9 × 2 + 5 × 2 + 11 + 8 = 214. Reply 5 does not go in any of the five.

The sum is almost three times the last request. It is not a rule: it depends on how many turns there are and on the size of each message.

## 2. The window fills up

1. The limit is 70 − 12 = 58. The first four fit in full. The fourth measures 57. The fifth, 76, does not fit.
2. **Program A.** Without question 1 there are 64 left: still more than 58. Without reply 1 there are 56 left and it fits. Question 1 and reply 1 are left out. The sum goes down to 12 + 26 + 43 + 57 + 56 = 194.
3. **Program B.** Turns 1 and 2 measure 36 and the summary, 11: 76 − 36 + 11 = 51. It fits. The twenty people, the two babies, the speakers in the closet and the fridge space are no longer there. Two of them are enough.
4. **Program C.** Nothing: the fifth request is not sent. The person sees the error and knows they have to do something.
5. The request in turn 5 starts at “we want music”. “Twenty people” is not there, so the model could not take it from there. It is not known where “thirty” comes from. A test: add only “twenty people”, which is 2 tokens, to the request of 56. That gives 58, exactly the limit. Send the request with and without those two words several times, and count in how many replies twenty appears. Adding the whole of question 1 does not work: 56 + 12 = 68, and the program removes it again. Using a larger window, the same for both requests, is also fine. If it does not appear with the fact present either, the cut is not enough as an explanation.

## 3. The same calculation with a program

The three blanks:

```python
        messages = messages[1:]
            request = trim(full, window - reserve)
            total = total + count(request)
```

`CHAT[:i + 1]` includes message `i`, which is the new question. With `CHAT[:i]` it would be left out.

```text
window: 1000 reserve: 12
request: 12 messages left out: 0
request: 26 messages left out: 0
request: 43 messages left out: 0
request: 57 messages left out: 0
request: 76 messages left out: 0
sum of the requests: 214
window: 70 reserve: 12
request: 12 messages left out: 0
request: 26 messages left out: 0
request: 43 messages left out: 0
request: 57 messages left out: 0
request: 56 messages left out: 2
sum of the requests: 194
```

**The case with limit 5.** It shows `[]`. Question 5 on its own measures 8, so the program removes it too and sends an empty request. A chat program should say that the question does not fit. Asking for a shorter one is also fine. Sending the empty request without saying so is not.

## 4. Pairs in attention

The grid has 1 + 2 + 3 + 4 + 5 = 15 marks. With 10 tokens, 10 × 11 / 2 = 55: 3.667 times as many. The blank is `token`: number 3 is compared with 3, the two earlier ones and itself.

```text
5 15 3.667
10 55 3.818
100 5050 3.98
200 20100 3.99
400 80200 3.995
```

The number of times goes up and gets close to 4, without reaching it. If you marked all 25 boxes, you also counted the tokens that come later: the mask covers them.

**For half the pairs** you do not need half the tokens. From 200 to 100, the pairs go from 20,100 to 5050: about a quarter is left. With 141 tokens there are already 10,011, slightly less than half. You did not need to find the 141.

## 5. Memory to store the parameters

The blank is `2 ** 30`. Each list gives the GB first and then the GiB.

```text
North 4 [28.0, 26.08]
North 2 [14.0, 13.04]
North 1 [7.0, 6.52]
South 4 [24.8, 23.1]
South 2 [12.4, 11.55]
South 1 [6.2, 5.77]
```

**The ones that fit** are North with 1 byte, South with 2 and South with 1.

**South with 2 bytes changes.** 12.4 is more than 12, and it looks as if it does not fit. But 12.4 is GB and 12 is GiB. In the same unit, 11.55 GiB is less than 12 GiB. You can also turn the machine into GB: 12 GiB is 12.88 GB.

**The choice.** Any of the three is fine if you say what is missing. South with 2 bytes leaves 0.45 GiB for everything else: it may not be enough. With 1 byte there is more room to spare, but the numbers are rounded more. In all three cases you still have to measure how much memory it asks for when replying, with the longest request you expect, and what the replies are like. North with 2 bytes is not an option: 13.04 GiB does not fit.

**With 152 tokens** only the pairs change: from 76 × 77 / 2 = 2926 to 152 × 153 / 2 = 11,628. The parameters and their memory are the same. What can grow is the memory for the intermediate results, which is not in this calculation.

## 6. The rules that got lost

**I would reject the change of model.** The report counts only the questions. The limit is 4000 − 500 = 3500, and each request carries the rules and the earlier questions and replies:

| Question | Full request | Up to 3500? |
| --- | --- | --- |
| 1 | 1900 | yes |
| 2 | 2400 | yes |
| 3 | 2900 | yes |
| 4 | 3400 | yes |
| 5 | 3900 | no |

On the fifth, the program removes the oldest message, which is the rules. The request is left at 2100. It matches the moment when the made-up deadlines appear. More parameters do not change what is sent.

**One concrete change:** have the program always keep the rules and cut from the first question on. On the fifth it removes question 1 and reply 1: 3900 − 100 − 400 = 3400. It fits.

These are also fine, with their calculation: shortening the rules or using a larger window. Both only delay the problem if the cutting rule does not change. With a window of 8000 and the same reserve, the rules get lost on question 13, when the full request reaches 7900 and the limit is 7500.

**The test:** read the fifth request that was sent and confirm that the rules are missing. Then repeat the same questions with the rules pinned. If the made-up deadlines are still there, there is another cause.

**Authorizing with a condition is also fine:** change the model only if the made-up deadlines are still there once the rules are confirmed to be in the request, and if the new model reduces them on the same questions.

**The limit:** the rules being in the request does not guarantee that the reply follows them. And with the rules pinned, old questions are lost: some other fact may be missing.

The chat, the programs and the calculations are our own.
