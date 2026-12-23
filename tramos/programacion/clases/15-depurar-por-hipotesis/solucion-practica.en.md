---
original: ad5bc2447793
---
# What each look ruled out

Fictional cases. The outputs and values come from running each program with Python 3.9 to 3.14. All six versions gave the same.

Your hypotheses may be different. They work if they name a place, the value you would see and the one that rules them out.

## 1. Three hypotheses and one look

| Hypothesis, with `[400, 300, 100]` | If it is true, you see | Ruled out by | You saw | What is left |
| --- | --- | --- | --- | --- |
| A. `add_up` is wrong | `total` other than 800 | `total` at 800 | 800 | ruled out |
| B. `count` gives less than 3 | `how_many` less than 3 | `how_many` at 3 | 2 | still stands |
| C. `count` gives 3 and there is no discount | `how_many` at 3 and, after line 16, `total` at 800 | `how_many` other than 3 | 2 | ruled out |

**A single look** between lines 14 and 15 decides between the three:

```python
    print("total", total, "how_many", how_many)
```

`total 800 how_many 2` comes out. If `how_many` had been 3, C would have needed another look, after line 16.

**It shows** on line 17, which returns 850. **It starts** on line 9: it counts only the books over 100, and the request counts them all. The third one costs exactly 100.

**Another list that must fail:** any with 3 books or more in which fewer than 3 are over 100. With `[90, 80, 70]`, 240 − 200 + 50 = 90 is expected and it returns 290.

**With `how_many >= 2`** the second test gives 650, as expected. The first one, which worked, gives 550 instead of 750. It fixes the symptom.

**The correction.** These two work, and they meet the request with any list it allows:

- Take out line 9 and leave `how_many = how_many + 1` with eight spaces.
- Write `if price > 0:`. It holds because the request says that all prices are greater than 0.

With either of them 750, 650 and 90 come out. `if price >= 100:` fixes the test that failed and not the one with `[90, 80, 70]`.

It does not prove: what to do with a free book, with price 0. The request does not allow it.

## 2. Splitting a long calculation

| Value, with 20 and 10 | Expected | You see |
| --- | --- | --- |
| `food` | 6000 + 2000 = 8000 | 8000 |
| `drinks` | 1000 + 300 = 1300 | **1600** |
| `subtotal` | 9300 | **9600** |
| `tableware` | 600 | 600 |
| `total`, before the discount | 9900 | **10200** |
| `total`, after | 8900 | **9200** |

**A possible search:**

| Look | Hypothesis | Ruled out by | You saw | What is left |
| --- | --- | --- | --- | --- |
| `subtotal` | it starts on lines 2 to 6 | 9300 | 9600 | lines 2 to 6 |
| `food` | it starts on lines 2 to 4 | 8000 | 8000 | lines 5 and 6 |
| `drinks` | it starts on line 5 | 1300 | 1600 | line 5 |

`subtotal` is a good first look because it gathers half of the calculation. Starting with `drinks` is also valid if you read the code and suspected it. Being right first time depends on the suspicion. If you do not have one, splitting makes sure that each look rules out a good part.

**About `tableware`.** After seeing `subtotal` wrong, you knew nothing about it. `subtotal` does not use it. It was not ruled out: there was certainly a mistake before, and there could be another one after. It is only checked when you correct and the final result matches, or if you look at it.

**With 10 and 10** line 5 uses `adults` where `children` should go, and both are worth the same. The mistake changes no value.

**`return total - 300`** gives 8900 with 20 and 10. With 10 and 10 it gives 5900, and 6200 is expected. The difference of 300 came from charging 30 for ten people too many. With another group, the difference is another one.

**The correction** is `drinks = adults * 50 + children * 30`. For `party(5, 8)`, 1500 + 1600 + 250 + 240 + 260 = 3850 is expected. The uncorrected program returned 3760: with more children than adults, it charged too little. The three tests give 6200, 8900 and 3850.

It does not prove: what happens with groups with no adults, which the request does not mention.

## 3. On which pass

| Pass | `points` | Expected | You see | With line 6 corrected |
| --- | --- | --- | --- | --- |
| 1 | 5 | 5 | 5 | 5 |
| 2 | 3 | 8 | 8 | 8 |
| 3 | 10 | 28 | **18** | 28 |
| 4 | 4 | 32 | **22** | 32 |
| 5 | -40 | 0 | **-18** | **-8** |
| 6 | 6 | 6 | 6 | 6 |
| 7 | 10 | 26 | **16** | 26 |
| 8 | 2 | 28 | **18** | 28 |

**By halves:** on pass 4, 32 is expected and you see 22, so there is a mistake on 4 or before. On 2 it matches. On 3, 28 is expected and you see 18. On that pass `points` is 10 and line 6 asks `10 > 10`. The request says “10 or more”: it should be `points >= 10`. `points > 9` works too, because they are whole numbers. The tests give 24, 28 and **−1**.

**Iván.** It is true that the difference you see at the end starts after pass 6, and his path leads to pass 7, where the same line fails. It is not true that there are no mistakes from 1 to 6: 3 was already wrong. On 5 both calculations went below 0, and 6 started from 0 in both. One value that matches does not approve all the earlier passes.

**The second bug.** A hypothesis: “the floor of 0 is applied at the start of the next pass and not at the end of this one. If it is true, with `[4, -5]` you see 4 and then −1. Seeing 0 on pass 2 rules it out”. You see −1. It starts in the place that lines 4 and 5 take up: they ask before adding. After the last hand there is no other pass to fix it.

The long list goes through −8 on pass 5, but 6 takes it to 0. For the result to show this bug, the last hand has to leave the total below 0.

**Two corrections that meet the request:**

- Move the `if total < 0:` with its line to the end of the body, after adding.
- Leave it where it is and repeat it after the loop, with four spaces, before the `return`.

With the first one, the total is never below 0 at the end of a pass. With the second it can be, but it is corrected before it is used: at the start of the next pass or on the way out. The result is the same with any list. The first one reads better and makes the values in the middle match the request.

The three tests give 24, 28 and 0. It does not prove: that there is no third mistake. The tests you ran match and you have a reason for each correction.

## 4. Your complete log

With `[1, 2, 3, 4, 1]`, 200 × 4 + 50 = 850 is expected. It does not reach 1000, so nothing is donated.

| Hypothesis | If it is true, you see | Ruled out by | You saw | What is left |
| --- | --- | --- | --- | --- |
| `donate` takes money off when it should not | `donate(850)` other than 850 | 850 | 850 | ruled out for that value |
| `collect` gathers too much | in `till`, `total` other than 850 | 850 | 1000 | still stands |
| `fee` does not recognize someone who already came | `fee(1, [1])` other than 50 | 50 | 50 | ruled out for that case |
| `collect` passes `fee` an incomplete list | on pass 5, before line 9, `seen` other than `[1, 2, 3, 4]` | `[1, 2, 3, 4]` | `[]` | still stands |

A good first look is `total` in `till`, between lines 17 and 18. It separates what is collected from what is donated.

**It shows** in `donate`, which takes off 100 when nothing should be donated. It does its calculation properly: it received 1000. **It starts** on line 8. `seen = []` is inside the loop, so on every pass the list is empty again and no wristband appears as already seen.

**Another list that failed:** any with a repeated wristband. With `[7, 7]`, 250 is expected and it returned 400.

**The correction:** move `seen = []` above the `for`, with four spaces. Another way of writing it that remembers the wristbands during the whole loop is also valid, for example with a dictionary. Compare it with this table:

| List | Expected | Uncorrected |
| --- | --- | --- |
| `[4, 8]` | 400 | 400 |
| `[1, 2, 3, 4, 5]` | 900 | 900 |
| `[1, 2, 3, 4, 1]` | 850 | **900** |
| `[]` | 0 | 0 |
| `[7, 7, 7]` | 300 | **600** |
| `[7, 9, 7]` | 450 | **600** |
| `[1, 2, 3, 4, 5, 1]` | 950 | **1100** |

**To whoever suggests `return donate(total) - 50`:** it gives 850 with the list that failed. With `[4, 8]` it gives 350 and with `[1, 2, 3, 4, 5]` it gives 850, and both of them worked. With `[7, 7, 7]` it gives 550. It subtracts a number that only works for one case.

**To check your work:**

1. The hypotheses are written before looking, each with its value.
2. At least one ended up ruled out, and the value you wrote down really contradicts it.
3. You tell where it shows from where it starts.
4. Your correction gives the seven results in the table.
5. None of the `print` lines you added for looking is left.

## 5. A report to sign

I would not sign “corrected for any list”. With `[-60, -55]`, 5 is expected and the corrected program returns −50 − (−60) = 10.

**What the report did well.** Each hypothesis says what value rules it out. It found the place: `high` starts with a number that is not in the list. It changed a single thing, took out the `print` lines and repeated the tests. Its four results are true.

**What does not hold.** The correction changes one made-up number for another. The cause is still there: it fails with any list in which all the temperatures are below −50. The repeated tests could not show it, because none of them goes that low. It did not look for the same cause on another line either. `lowest` starts at 50: with `[60, 70]`, 10 is expected and it returns 20.

You can sign either of these two, or another that says the same:

- “Rejected. With `[-60, -55]` it returns 10 and the request expects 5”.
- “Authorized only if every list has at least one temperature of −50 or more and at least one of 50 or less. The request does not guarantee it: we have to ask”.

In reading 3, starting at 10 was right because the request said that the points went from 0 to 10. Here the request sets no limits.

**A correction that does not depend on a chosen number:**

```python
def highest(degrees):
    high = None
    for d in degrees:
        if high == None:
            high = d
        if d > high:
            high = d
    return high
```

On the first pass, `high` becomes the first temperature. From then on it is always one from the list. `lowest` is corrected in the same way, with `<`.

It does not prove: that the sensor measures properly.

The programs, logs, reports and rulings are our own.
