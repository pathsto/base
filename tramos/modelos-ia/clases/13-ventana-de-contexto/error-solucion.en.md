---
original: 24703edf1d76
---
# What was counted and what was sent

I would correct **K, L, M and O**.

**J is correct.** The four turns add up to 130 + 85 + 125 + 115 = 455. With the 20 of the question, 475.

**K is false.** The request is compared with 512 − 100 = 412, not with 512. Without question 1 there are 435 left and it does not fit. Without reply 1 there are 345 left and it fits. Minimal test: count the messages in the fifth request that was sent; there have to be seven. I would sign: “Question 1 and reply 1 were left out; the request measured 345”.

**L is false.** 545 counts each message only once. The requests were 40, 155, 245, 375 and 345: they add up to 1160. If you got 1290, you added 475 for the fifth: that is its size with nothing cut. Minimal test: add up the five requests that were sent. I would sign: “The chat measures 545 tokens; 1160 were sent across the five requests”.

**M is false.** The first half is true: the limit would be 924 and the 475 fit. The second takes for granted something that no data backs: the size being in the request does not guarantee that the reply respects it. Minimal test: send the full request several times, with the window of 1024, and count how many replies respect it. A single one that does not is enough to refute it. I would sign: “With 1024, the size reaches the model; whether it uses it still has to be measured”.

**N is correct.** The size was only in question 1, which was left out. The cut is enough to explain why it was missing. It does not prove that, with the fact, the reply would have been good.

**O is false.** When you double the tokens, the pairs go to almost four times as many: 690 × 691 / 2 = 238,395. The 119,370 is twice 59,685. Minimal test: repeat the calculation with 4 and 8 tokens, which give 10 and 36. I would sign: “From 345 to 690 tokens, the pairs go from 59,685 to 238,395”.

**P is correct.** It is 2 × 59,685 = 119,370. It is the same number O gives, but here it belongs: there are two separate texts. The 345 × 345 = 119,025 pairs that cross from one to the other are saved, and with them the chance of relating the two.

**Q is correct.** 2,600,000,000 × 2 = 5,200,000,000 bytes, which is 5.2 GB or 4.84 GiB. In the same unit as the machine, 4.84 is less than 5. The statement is only about the parameters: there are 0.16 GiB left for everything else, and it does not say that this is enough to reply.

**R is correct.** With twice the bytes per number, twice the memory: 10.4 GB, which is 9.69 GiB.

## What to look at

K forgets the reserve. L confuses what was written with what was sent. O doubles the pairs along with the tokens. M starts with a calculation done well and ends in something nobody tested. Before signing a number, say what it belongs to: a request, the sum or the chat.

The cases and the calculations are our own.
