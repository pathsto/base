---
original: 24c35ee32e84
---
# Which condition decided

Fictional cases. I would correct **K, N, P and R**. The outputs are from Python 3.14.3, and with 3.11.11 they were the same.

## Belt

| In | `weight >= 10` | `weight >= 20` | Out |
| --- | --- | --- | --- |
| 9 | `False` | `False` | `small` |
| 10 | `True` | not looked at | `medium` |
| 25 | `True` | not looked at | `medium` |

**J is correct.** `10 >= 10` gives `True`. With `>`, the 10 would go to the small box.

**K is false.** It is true that 25 is greater than 20, but line 4 is not looked at: line 2 already gave `True`. I would sign: “With 25 `medium` comes out, because the first condition that holds wins.”

**O is correct.** Line 4 is only reached with less than 10, and no weight under 10 reaches 20. To fix it, the condition with 20 has to go first. K and O talk about the same branch and say opposite things: they cannot both hold.

## Watering

| `dry` | `night` | `dry and night` | Out | `dry or night` | `not dry or not night` |
| --- | --- | --- | --- | --- | --- |
| `True` | `True` | `True` | `Water` | `True` | `False` |
| `True` | `False` | `False` | `Wait` | `True` | `True` |
| `False` | `True` | `False` | `Wait` | `True` | `True` |
| `False` | `False` | `False` | `Wait` | `False` | `True` |

**L is correct.** `and` and `or` part ways in the second row and in the third, when only one of them holds.

**N is false.** The second row and the third also give `Wait`. The program, as it is written, is the third: the soil is not dry and it is night. I would sign: “`Wait` comes out when the soil is not dry, or it is not night, or both.”

**Q is correct.** `not dry or not night` is the negation of `dry and night`, by De Morgan. If you negate the condition and swap the branches, each case ends up at the same text. Changing only one of the two things would always give the opposite.

## Coupon

| In | `coupon == 5` | Line 3 | `price` | Out |
| --- | --- | --- | --- | --- |
| 5 | `True` | it holds | 800 | `Discounted` and `800` |
| 8 | `False` | it holds | 800 | `Discounted` and `800` |
| 3 | `False` | it holds | 800 | `Discounted` and `800` |

**M is correct.** With 8 the output is the one requested. The fault shows with a coupon that should not get a discount.

**P is false.** The `or` has an 8 on its own on the right, which always counts as true. With 3, `Discounted` and `800` come out. I would sign: “With 3 it still takes the discount off, because line 3 does not compare the coupon with 8.” The correction is `if coupon == 5 or coupon == 8:`, and then only `1000` does come out. The note tells what the program should do, not what it does.

**R is false.** With `elif`, line 5 is looked at only if line 3 did not hold. With 8 it held, so only `800` comes out. I would sign: “With `elif`, `Discounted` disappears.” They are two questions that both have to be asked: the second one looks at the price the first one left.

## What to look at

K and P give a reason that sounds good. The question that finds them out is the same: which conditions were worked out, in which order, and what did each one give? A condition that is true, but was never looked at, decides nothing.

The programs, tables and notes are our own.
