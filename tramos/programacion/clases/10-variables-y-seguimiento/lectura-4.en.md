---
original: ae1fc4d710d3
---
# Draw it and shrink it before you write

So far the problem came already solved in a program. When you are the one writing the program, there are two things worth doing first, on paper.

## Draw what the question needs

Fictional case. Eva arrived 10 minutes before Raúl. Raúl arrived 4 minutes after Inés. Who arrived first?

I put Raúl at 0 on a line and place the other two against him:

```text
Eva            Inés     Raúl
-10             -4       0
```

Eva arrived first, and Inés 6 minutes later. The drawing keeps the order and the minutes between arrivals. It does not keep the time of day: with these facts it cannot be known.

Before you draw, ask yourself what the drawing has to be able to answer. Whatever is needed gets written down. What you did not write down cannot be read later: if I draw the line without the numbers, I still have the order, but I no longer know how long passed between two arrivals.

## Solve a smaller one first

Fictional case. A flower bed is 60 metres long. There is a pot every 5 metres, from one end to the other, with a pot at each end. How many pots are needed?

60 ÷ 5 gives 12. Before I believe it, I shrink the bed and leave the rule alone:

| Length | Drawing | Gaps | Pots |
| --- | --- | --- | --- |
| 5 m | `P---P` | 1 | 2 |
| 10 m | `P---P---P` | 2 | 3 |
| 15 m | `P---P---P---P` | 3 | 4 |

The division counts **gaps**. There is one more pot than gaps. **Why?** Each gap ends in a pot, and the first pot has no gap before it. That holds for any length that divides exactly into gaps of 5. With 60 metres there are 12 gaps and **13** pots.

These are the steps:

1. Shrink the amount and do not touch the rule.
2. Solve two or three sizes by hand. A single one fits many rules.
3. Look for the reason in the drawing. Matching on three sizes does not give it yet.
4. Go back to the size you were asked for.

The “plus one” belongs to this problem, not to all of them. If one of the ends had no pot, the drawing would give another calculation.

## To take away

- The drawing keeps what the question needs. What it does not keep, it does not answer.
- A smaller case has the same rule and a smaller amount.
- The reason comes from the drawing. Small cases help you find it.

The cases, the drawings and the table are our own.
