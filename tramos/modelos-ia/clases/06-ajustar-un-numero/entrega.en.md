---
original: fba9be910344
---
# The adjustment you defend

## Back to the dial (6 min)

Copy your first answer before touching it. It was a row of 4 “cold” and 1 “hot”, from 0.50, with clicks of 0.05. Run your program with those data. If you cannot, compare it with what is at the end of this page.

- My way of choosing the side was… Now I would measure…
- I said it would stop at… because… The run shows…
- The decision I changed was… The test that made me change it was… If I did not change any, what I now justify better is… and I would review it if…

## Present an adjustment and its limit (9 min)

Choose a row you make up, with two possible words and between 4 and 10 cases. Do not use one from the class.

- Write the row as a dictionary of dictionaries, where p starts and with which step.
- Make the first two moves by hand, with the surprise the program calculates rounded to three decimals. If it stops sooner, choose another start or a smaller step. Then run the whole adjustment.
- Say where it stopped, how much its two neighbors give or which one was left out, and how far it is from the counted proportion.
- Change the step, predict what will happen and run it again.

Mark each prediction as **confirmed**, **contradicted** or **without enough proof**. Close with something this adjustment does not show about a text the program did not see.

## Verification report (7 min)

- I did on my own… I consulted…
- I ran it with Python version… If I did not run it, I compared with…
- For each result I expected… I observed… I corrected… This is still not proved…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after running it

`adjust(0.5, 0.05, 4, 1)` gives `[0.8, 6]`. It goes up, because that suits the four “cold” cases. In six moves it reaches 0.80, which here matches the counted proportion, 4 out of 5. It matches because from 0.50, going 0.05 at a time, you pass exactly through that number. With step 0.2 it stops at 0.7: 0.9 gives more.

The average surprise at 0.80 is 0.722. At 0.75 it is 0.732 and at 0.85 it is 0.735.

Our own template, data and criteria.
