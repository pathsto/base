---
original: 5771522181cc
---
# The plant nursery report

Fictional case. A plant nursery tested an assistant in a five-turn chat. In question 1, the person gave the size of their balcony. No other message repeats it. Reply 5 recommended pots that do not fit there. The report below has **four wrong statements**.

| Turn | Question (tokens) | Reply (tokens) |
| --- | --- | --- |
| 1 | 40 | 90 |
| 2 | 25 | 60 |
| 3 | 30 | 95 |
| 4 | 35 | 80 |
| 5 | 20 | 70 |

- The program resends all the earlier messages and the new question.
- The window is 512 tokens and the reserve for the reply is 100.
- If the request does not fit, the program removes whole messages, starting with the oldest, until it does.
- The model has 2600 million parameters, stored with 2 bytes per number. The machine has 5 GiB free.
- Attention compares each token with the earlier ones and with itself.

The report says:

- **J.** With nothing cut, the fifth request would have 475 tokens: 455 from the four earlier turns and 20 from the new question.
- **K.** In the fifth turn a single message was left out, question 1. Without it the request measures 435 tokens, which is less than 512.
- **L.** Adding up the five requests, the model was sent 545 tokens, the same as the size of the whole chat.
- **M.** With a window of 1024 and the same reserve, the fifth request fits in full. Since the size reaches the model, reply 5 respects the size of the balcony.
- **N.** With the window of 512, the fifth request did not carry the size of the balcony. To explain the failure there is no need to suppose that the model received it and did not use it.
- **O.** If a request goes from 345 to 690 tokens, the pairs in each attention go from 59,685 to 119,370.
- **P.** If those 690 tokens are sent in two separate requests of 345, there are 119,370 pairs in total, but no token in the second is compared with those in the first.
- **Q.** The parameters take up 5.2 GB. Even so they fit in the machine’s 5 GiB free, because they are 4.84 GiB.
- **R.** With 4 bytes per number, the same parameters would take up about 9.69 GiB and would not fit on that machine.

You can use a calculator. Write your verdict for each statement before going back to the readings. For each error, quote the figure or the calculation that refutes it, say what minimal test would show it and write a sentence you would sign. For each correct one, point to what backs it. Keep your ruling before opening the solution.

The chat and the report are our own.
