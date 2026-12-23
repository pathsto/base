---
original: b6fe79a98e25
---
# Who showed and who returned

Fictional cases. I would correct **J, K, M and P**. The outputs are from Python 3.14.3, and with 3.11.11 they were the same.

## Oven

| Call | `kilos > 2` | Carried out | Returns |
| --- | --- | --- | --- |
| `minutes(2)` | `False` | line 4 | 60 |
| `minutes(3)` | `True` | line 3 | 90 |

**J is false.** With 2 the condition gives `False`, but line 4 returns 60 and ends the call. The only output is `60`. I would sign: “`Ready` does not come out with any weight, because both paths return something before it.”

**K is false.** Line 4 is outside the `if`, but with 3 the call had already ended on line 3. I would sign: “`minutes(3)` returns 90, because `return` ends the call.” In a program without `return`, a line that is not moved in after an `if` is always carried out. Not here.

## Fair

Two lines come out:

```text
12
10 None
```

**L is correct.** The `12` comes out during line 7, while the call is being carried out. The `print` on line 8 comes later.

**M is false.** The function showed the 12, but did not return it. Without `return`, the call returns `None`. I would sign: “`result` refers to `None`; the 12 was only seen on the screen.”

**N is correct.** Inside, `total` goes from 0 to 5, to 10 and to 12. Outside it is still 10. The last line shows it.

**O is correct.** With `return`, the function shows nothing and `result` refers to the 12. `10 12` comes out.

## Scoreboard

| Line | Inside | `points` outside | Out |
| --- | --- | --- | --- |
| 6 | | 10 | |
| 7 | `final` receives 10 and calls `bonus` | 10 | |
| 2 | in `bonus`, `points` goes from 10 to 15 | 10 | |
| 3 | `bonus` returns 15 | 10 | |
| 5 | `final` returns 30 | 10 | |
| 7 | | 10 | `30` |
| 8 | | 10 | `10` |

**P is false.** Line 2 moves the `points` in `bonus`. The one outside is still at the 10. I would sign: “The last output is `10`. The 15 came back through `return` and `final` used it.”

**Q is correct.** When defining `final`, Python does not carry out its body. `bonus` is only looked for when `final` is called, on line 7, and by then both functions exist. `30` and `10` come out.

**R is correct.** `final` calls `bonus`, so there is an arrow from `final` to `bonus`. There is none the other way: `bonus` receives a number and does not care who calls it. Q and R talk about the same arrow. The arrow says what has to exist to **carry out** `final`, not to **define** it.

## What to look at

All four are found with the same question: at what moment is this line carried out, and for whom does this name exist? A number coming out on the screen does not mean that the program has it.

The programs, tables and notes are our own.
