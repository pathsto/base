---
original: 87776931c527
---
# What each round did

Fictional cases. I would correct **K, N, P and R**. The outputs are from Python 3.14.3, and with 3.11.11 they were the same.

## Rain

| Round | `millimeters` | `total` | `dry` |
| --- | --- | --- | --- |
| before the loop | — | 0 | 0 |
| 1 | 12 | 12 | 0 |
| 2 | 0 | 12 | 1 |
| 3 | 5 | 17 | 1 |
| 4 | 0 | 17 | 2 |

`2 17` comes out.

**J is correct.** It holds in all five rows. Before starting, nothing has been visited and the sum is 0. After that, each round adds exactly the new element.

**K is false.** With that change `2 0` comes out. `total` goes back to 0 in every round, not only at the beginning, and it is left with the millimeters of the last day. I would sign: “The output becomes `2 0`, because each round erases the earlier sum”.

**L is correct.** With no elements there are no rounds. The two zeros are the right answer: there were no dry days and no rain written down. K and L are about the same thing, where each variable starts, and only one of them uses it well.

## Tank

| Round | `liters` | Out |
| --- | --- | --- |
| before the loop | 7 | |
| 1 | 4 | `4` |
| 2 | 1 | `1` |

Then `End` comes out.

**M is correct.** The condition is looked at before each round, not after each line. In the second one, `liters` was worth 4 and the whole body was carried out: it went down to 1 and showed it. Only then did Python ask again.

**N is false.** With 8, `liters` goes through 5, 2 and −1. It is never worth 1 and the loop does not end. Going down is not enough if the loop stops at a single number and that number can be skipped. With 7 it does end, and that is why a test with the original does not show it. I would sign: “It ends with 4, 7, 10 and so on, three at a time. With `liters > 1` it ends with any number”.

**O is correct.** The body is left with a single line, the one that subtracts. The `print` is carried out once, on leaving, when `liters` is already worth 1.

## Pets

| Round | `pet` | Is it there? | Line carried out | `count` |
| --- | --- | --- | --- | --- |
| before the loop | — | | | `{}` |
| 1 | `"cat"` | no | 7 | `{'cat': 1}` |
| 2 | `"dog"` | no | 7 | `{'cat': 1, 'dog': 1}` |
| 3 | `"cat"` | yes | 5 | `{'cat': 2, 'dog': 1}` |

`{'cat': 2, 'dog': 1}` comes out.

**P is false.** In the first round `"cat"` is not there, so line 7 is carried out. A key that is not there does not start at anything: it does not exist. If line 5 were carried out, the program would stop with `KeyError: 'cat'`. I would sign: “The first round carries out line 7, which creates the key with 1”.

**Q is correct.** Line 9 has already been carried out when the problem appears. The message is `KeyError: 'parrot'`.

**R is false.** `summary` and `count` refer to the same dictionary. The change is made on the inside and is seen through both names: `{'cat': 2, 'dog': 1, 'parrot': 1}` comes out. I would sign: “The last line also shows the parrot”. It would be different if `count = {}` were added: that moves the name `count`, and `summary` stays with the earlier dictionary.

## What to look at

K and N give a reason that is partly true: `total` starts at 0 and `liters` always goes down. What is missing is looking at **all** the rounds, not just the first. P and R are confused about what exists: a key that nobody created and a copy that nobody made.

The programs, tables and notes are our own.
