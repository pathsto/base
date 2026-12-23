---
original: 6fdaab71bed9
---
# Notes on three measurements

Fictional cases. The notebook has **four wrong notes**. You can use the surprise table and a calculator.

**Measurement 1.** A model read “the” and shared it out like this: table 1/2, chair 1/4, door 1/8, window 1/8. “Chair” followed.

**Measurement 2.** Two models read the same four tokens. This is what they gave to each of the ones that followed:

| Token | Model R | Model T |
| --- | --- | --- |
| 1 | 1/2 | 1/4 |
| 2 | 1/2 | 1/4 |
| 3 | 1/8 | 1/2 |
| 4 | 1/2 | 1/2 |

**Measurement 3.** A pair table uses a list of 4 tokens: sun, rain, wind and `<end>`. Its row after “some” has these counts: sun 3, rain 1, wind 0, `<end>` 0. In the test text, after “some” came “wind”.

- **A.** In measurement 1, the surprise was 2 bits. It would have been the same if the model gave the remaining 3/4 to a single option or if it shared them among many.
- **B.** In measurement 1, if “door” had followed, the surprise would have been 1 bit more than with “chair”.
- **C.** In measurement 1, with 1/2 for “chair” the surprise would have dropped from 2 to 1: doubling the probability leaves the surprise at half.
- **D.** In measurement 2, R predicted the text better: it gave more than T to two tokens and less to only one.
- **E.** In measurement 2, the two models gave the same probability to the whole text: 1/64.
- **F.** In measurement 2, if there were a fifth token and both gave it 1, both averages would go down to 1.2 bits.
- **G.** In measurement 3, if 1 is added to each count in the row, “wind” goes to 1/8.
- **H.** In measurement 3, when 1 is added to each count, “sun” goes down from 3/4 to 1/2. Where “sun” follows, the surprise increases.
- **I.** In measurement 3, without touching the counts, “wind” has probability 0. Nothing is cut, so its surprise is 0 bits.
- **J.** In measurement 3, to measure properly it is enough to add 1 to the count for “wind”, which is the token that followed.

Write down your verdict for each note before doing any calculation. Then check. For each error, write the calculation or the case that refutes it and a note you would sign. For each correct one, point out what supports it. Keep your verdict before opening the solution.

The cases and the notes are our own.
