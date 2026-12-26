---
original: f6b71d26673b
---
# The model you choose and why

## Go back to Norte and Sur (8 min)

Copy your first answer before touching it. Then work out the averages with what you know now. Remember the counts: each row has a total of 10 and the list has 10 tokens. Norte had 5, 4, 0 and 5. Sur, 4, 3, 2 and 4.

- At first I chose… with this calculation… Now I would choose…
- With the word Norte took to be impossible I did… Now I would do…
- The test that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

Compare with the end of this page only when you finish.

## Present your comparison (10 min)

Use the short and long models from part 3.

- Show the four averages: skipping the zeros and adding 1, with the number of tokens measured in each one.
- Choose a model in one sentence that names the text you measured it on.
- Show a token where the chosen model was very wrong. Which count in its table explains it?
- Write what you decided before measuring: what is added, to which models and with which list of tokens.

Finish with two things your measurement does not let you claim.

## Verification report (7 min)

- On my own I did… I looked up…
- Before working out the averages I expected… I observed… The difference is explained by…
- I checked that each row added up to 1 like this…
- If I did part 4: I ran `measure.py` with Python version… If I did not run it, I compared with…
- If I got help, I asked for… I discarded this suggestion because… I checked what I accepted like this… Do not include conversations or personal data.

## To compare after writing yours

| What followed | Norte, count plus 1 | Surprise | Sur, count plus 1 | Surprise |
| --- | --- | --- | --- | --- |
| it | 6/20 = 0.30 | 1.74 | 5/20 = 1/4 | 2 |
| rains | 5/20 = 1/4 | 2 | 4/20 = 0.20 | 2.32 |
| here | 1/20 = 0.050 | 4.32 | 3/20 = 0.15 | 2.74 |
| today | 6/20 = 0.30 | 1.74 | 5/20 = 1/4 | 2 |
| **Sum** | | **9.80** | | **9.06** |
| **Average** | | **2.45** | | **2.27** |

With all four tokens **Sur** predicted slightly better. Skipping “here” in Norte, Norte looked better: 3.32/3 = 1.11 against 6.70/4 = 1.68. Norte gave more to three of the four, and the one it took to be impossible weighs more than that advantage.

The difference is almost 0.2 bits per token, over four tokens. It is enough to say what happened on this message. To choose a keyboard, I would measure many more.

If at first you averaged the probabilities, Norte and Sur gave you 0.35 and 0.325: Norte won. That average hardly notices that Norte took something that happened to be impossible.

Our own template, cases and criteria.
