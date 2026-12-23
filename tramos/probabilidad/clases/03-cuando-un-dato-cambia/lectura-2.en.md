---
original: e128e7f1de97
---
# Turning the question around (9 min)

We're still with the **fictional** office of 200 people. A is "bikes to work" and B is "lives nearby."

| | Bikes to work | Doesn't bike | Total |
|---|---|---|---|
| **Lives nearby** | 36 | 24 | 60 |
| **Lives far away** | 4 | 136 | 140 |
| **Total** | 40 | 160 | 200 |

## Same data, two questions

- **P(A | B)**: of those who live nearby, how many bike to work? The given fact is the "Lives nearby" row: 36 out of 60, **60%**.
- **P(B | A)**: of those who bike to work, how many live nearby? The given fact is the "Bikes to work" column: 36 out of 40, **90%**.

The 36 people are the same. The results differ because one divides by those who live nearby and the other by those who bike to work, and those two groups aren't the same size.

In everyday language the two sentences look very similar: "90% of those who bike to work live nearby" and "90% of those who live nearby bike to work." The first is true in this table. The second is false. To keep them apart, look for **who** the percentage is about: what comes after "of those who" is the total.

Two warnings about the word "given":

- It doesn't say what happened first. You can ask about something earlier while knowing something later.
- It doesn't say that one thing brings about the other. The table shows how many cases are in each cell, not why.

## Multiplying comes from the table

Go through the table in two steps. First, what share of the 200 people lives nearby? 60 out of 200. Then, of those, what share bikes to work? 36 out of 60. If you multiply the two fractions, the 60 cancels:

$$
\frac{60}{200} \times \frac{36}{60} = \frac{36}{200}
$$

The result is the probability that both things happen: 0.30 × 0.60 = 0.18. You can also go in through the column: 40 out of 200 bike to work and, of those, 36 out of 40 live nearby. That gives 0.20 × 0.90 = 0.18. It's the **multiplication rule**:

$$
P(A \text{ and } B) = P(B) \times P(A \mid B) = P(A) \times P(B \mid A)
$$

The second number is always a conditional, and its given fact is what you already used in the first. The rule is useful when you don't have the table and you're given exactly those two things: "30% live nearby and, of those people, 60% bike to work."

## Complete the case

**Fictional** case. A club played 120 matches. W is "won" and H is "played at home."

| | Won | Didn't win | Total |
|---|---|---|---|
| **At home** | 24 | 36 | 60 |
| **Away** | 6 | 54 | 60 |
| **Total** | 30 | 90 | 120 |

One of the two routes is already done: P(H) × P(W | H) = 60/120 × 24/60 = 0.50 × 0.40 = 0.20.

On your sheet, complete the other: start with P(W), continue with the matching conditional and multiply. Write the fractions before the decimals. You have to reach the same cell.

> **Source:** the multiplication rule is adapted from Wikipedia contributors, [Conditional probability](https://en.wikipedia.org/w/index.php?title=Conditional_probability&oldid=1384913535), "As an axiom of probability," version of November 10, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: derivation with a table and our own examples. The office and the club are fictional.
