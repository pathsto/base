---
original: 99535a30c243
---
# Go back to your first prediction

## Two sentences about Jean

In 25, P triggers the requirement Q. In 26, *only if* introduces P as the requirement for being in France.

| P | Q | 25, $P \to Q$ | 26, $Q \to P$ |
|---|---|---|---|
| T | T | T | T |
| T | F | F | T |
| F | T | T | F |
| F | F | T | T |

Lyon realizes the third row. It disproves 26. The second row would disprove 25, but the map in the example rules it out. The table considers valuations without taking that geographical fact into account. That’s why the map can guarantee 25 even though its column contains an F.

## When a letter repeats

| A | $A \to A$ |
|---|---|
| T | T |
| F | T |

Failing would require two different values of A in the same row.

| C | $\neg C$ | $C \to \neg C$ |
|---|---|---|
| T | F | F |
| F | T | T |

With C true, its negation already gives the false value we needed on the right.

Let $X$ be $D \land \neg D$ and $Y$ be $D \lor \neg D$.

| DG | $\neg D$ | X | Y | $X \to G$ | $Y \to G$ |
|---|---|---|---|---|---|
| TT | F | F | T | T | T |
| TF | F | F | T | T | F |
| FT | T | F | T | T | T |
| FF | T | F | T | T | F |

X never holds, so the first arrow always gives T. Y always holds, and the second arrow copies G. TF and FF change.

## Rules in both directions

With $X=A \land B$ and $Y=B \lor A$: if both are present, at least one is present. Going back, one alone is enough to demand both.

| AB | X | Y | $X \to Y$ | $Y \to X$ |
|---|---|---|---|---|
| TT | T | T | T | T |
| TF | F | T | T | F |
| FT | F | T | T | F |
| FF | F | F | T | T |

Now let $Z=(A \land B) \land C$. If all three are present, B is already present. With B alone you can’t guarantee the other two.

| ABC | $A \land B$ | Z | $Z \to B$ | $B \to Z$ | $Z \land \neg B$ |
|---|---|---|---|---|---|
| TTT | T | T | T | T | F |
| TTF | T | F | T | F | F |
| TFT | F | F | T | T | F |
| TFF | F | F | T | T | F |
| FTT | F | F | T | F | F |
| FTF | F | F | T | F | F |
| FFT | F | F | T | T | F |
| FFF | F | F | T | T | F |

The negation asks for Z without B, which is impossible. In FTF it gives F, just like the converse. In TTT the converse gives T, and that tells them apart.

## A verdict on two ways of writing

I reject the replacement. Let $I$ be $A \to B$ and $J$ be $B \to C$. The first way of writing uses I as the antecedent. The second uses J as the consequent.

| ABC | I | J | $I \to C$ | $A \to J$ |
|---|---|---|---|---|
| TTT | T | T | T | T |
| TTF | T | F | F | F |
| TFT | F | T | T | T |
| TFF | F | T | T | T |
| FTT | T | T | T | T |
| FTF | T | F | F | T |
| FFT | T | T | T | T |
| FFF | T | T | F | T |

In FFF the inner arrow of the first expression gives T. That requires C, which is missing. The second expression is satisfied as soon as A is F.

If A is T, I copies B and both expressions give the value of $B \to C$. If A is F, the first copies C and the second is T. They differ exactly when A and C are false, whatever B is. Changing B in FFF leads to FTF and keeps the difference. Changing C leads to FFT and removes it.

> **Source of the tables.** Our own solution to the adaptations of P. D. Magnus, Tim Button, Robert Trueman and Richard Zach, [forall x: Calgary, §5.4](https://forallx.openlogicproject.org/html/Ch5.html) and [Chapter 11](https://forallx.openlogicproject.org/html/Ch11.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Intermediate columns and arguments by cases were added.
