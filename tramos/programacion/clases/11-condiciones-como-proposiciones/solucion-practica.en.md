---
original: ce951790b93f
---
# Which branch and why

Fictional cases. The outputs come from running each program with Python 3.14.3. With 3.11.11, 3.12.8 and 3.13.12 the same came out.

## 1. Predict and run

| In | `copies < 10` | `copies < 100` | `price` | Out |
| --- | --- | --- | --- | --- |
| 9 | `True` | not looked at | 50 | `Total: 450` |
| 10 | `False` | `True` | 40 | `Total: 400` |
| 99 | `False` | `True` | 40 | `Total: 3960` |
| 100 | `False` | `False` | 30 | `Total: 3000` |

The total for 10 is lower than the one for 9. It is not a fault in the program: the request lowers the price of all the copies.

**The sign:** you can tell only with 10. “Up to 10” includes 10, and the program charges 40 each. Line 2 becomes `if copies <= 10:`. With 10, `Total: 500` comes out. `if copies < 11:` also works, because copies are whole.

**With `if` instead of `elif`,** it changes from 1 to 9. With 5, for example, the first question leaves `price` at 50, the second one also holds and turns it into 40. `Total: 200` comes out instead of `Total: 250`. From 10 up the first condition is false, so it makes no difference.

**With 0** `Total: 0` comes out of both programs, although `price` ends at 40 instead of 50. The output is not enough. In Python Tutor you can see the value.

It does not show: that those prices are the ones the shop wants between one boundary and the next. The request says that, not the program.

## 2. Investigate a negation

| `valid` | `fine` | original | correct negation | `not valid and fine` | `not valid and not fine` |
| --- | --- | --- | --- | --- | --- |
| `True` | `True` | `False` | `True` | `False` | `False` |
| `True` | `False` | `True` | `False` | `False` | `False` |
| `False` | `True` | `False` | `True` | `True` | `False` |
| `False` | `False` | `False` | `True` | `False` | `True` |

The original lends in a single case: valid and with no fine.

**The negation** can be written `not (valid and not fine)`. With De Morgan it becomes `not valid or fine`: `not fine` is flipped and becomes `fine`. `not valid or not not fine` is also right; it says the same in a way that is harder to read.

**The proposals.** `not valid and fine` is wrong in the first row and in the fourth. `not valid and not fine`, in the first and in the third. In those rows they give `False`, so the program would lend when it should not. Both fail with a valid card and a fine, and that case alone rules both out.

**The other library:** `debt != 0 or books >= 3`. With debt 0 and 2 books it gives `False`: it lends. With debt 0 and 3 books it gives `True`: it does not lend. The 3 is the boundary. Writing `books > 3` would lend a fourth book. Since books are whole, `books > 2` also works. In the first part `debt > 0` is fine if the debt is never negative. The task does not say so: write it down as an assumption.

It does not show: that the rule is the one the library wants. The four rows guarantee that two conditions give the same, not that the request is well written.

## 3. Mixed lines

**Set A.** It allows a single order:

```python
age = int(input("Age: "))
if age < 6:
    fee = 0
elif age < 18:
    fee = 700
else:
    fee = 1400
print("Fee:", fee)
```

With 5, `Fee: 0` comes out; with 6 and with 17, `Fee: 700`; with 18, `Fee: 1400`.

`elif age <= 18:` is left over. If you use it instead of the other one, the only age charged wrongly is 18: it pays 700. Testing with 17 and with 30 does not find it.

**Set B.** It allows three. This is one:

```python
total = int(input("Purchase: "))
shipping = 300
if total >= 4000:
    total = total - 500
if total >= 5000:
    shipping = 0
print("To pay:", total + shipping)
```

| In | `total >= 4000` | `total` afterwards | `total >= 5000` | `shipping` | Out |
| --- | --- | --- | --- | --- | --- |
| 3999 | `False` | 3999 | `False` | 300 | `To pay: 4299` |
| 4000 | `True` | 3500 | `False` | 300 | `To pay: 3800` |
| 5000 | `True` | 4500 | `False` | 300 | `To pay: 4800` |
| 5500 | `True` | 5000 | `True` | 0 | `To pay: 5000` |

The strip that moves is `shipping = 300`. It can go first, second or between the two blocks, right before `if total >= 5000:`. Nobody uses `shipping` until then. What it cannot do is go after that branch, because it would erase the 0, or get between an `if` and its moved-in line.

**With shipping before the discount** it changes from 5000 to 5499. The question about shipping uses the total before the discount. With 5000, `To pay: 4500` comes out instead of 4800. With 5500 or more shipping is free in both orders, and with less than 5000 it is not free in either.

**With `elif`**, if the purchase reaches 4000 the first branch is carried out and the second one is not even looked at. Shipping would never be free: with 5500, `To pay: 5300` would come out. They are two decisions that can happen together, and that is why they use two `if`s.

It does not show: what happens with a negative purchase or with cents. The request does not say.

## 4. Modify and create

**With “Do not get on” first:**

```python
height = int(input("Height: "))
if height < 100 or height > 140:
    print("Do not get on")
else:
    print("Get on")
```

With 99, `Do not get on`. With 100 and with 140, `Get on`. With 141, `Do not get on`. The `and` became `or`, `>=` became `<` and `<=` became `>`.

**With `and`** it never says so. No number is less than 100 and greater than 140 at the same time. With 90 and with 150, `Get on` comes out.

**With an adult:**

```python
height = int(input("Height: "))
adult = input("With an adult? (yes/no): ")
if (height >= 100 or adult == "yes") and height <= 140:
    print("Get on")
else:
    print("Do not get on")
```

| `height` | `adult` | Out | Without the parentheses |
| --- | --- | --- | --- |
| 90 | `yes` | `Get on` | `Get on` |
| 90 | `no` | `Do not get on` | `Do not get on` |
| 120 | `no` | `Get on` | `Get on` |
| 150 | `yes` | `Do not get on` | `Get on` |
| 150 | `no` | `Do not get on` | `Get on` |

The row for 120 rules out `adult == "yes" and height <= 140`, which gets the other four right.

Without the parentheses, Python joins the `and` first: `height >= 100 or (adult == "yes" and height <= 140)`. Then 150 gets in through the left side. Repeating the maximum also works: `height >= 100 and height <= 140 or adult == "yes" and height <= 140`.

**A possible variant for the park:**

```python
wind = int(input("Wind: "))
rain = input("Is it raining? (yes/no): ")
if wind >= 60:
    print("Closed")
elif wind >= 40 or rain == "yes":
    print("Take care")
else:
    print("Open")
```

| Wind | Rain | Out |
| --- | --- | --- |
| 39 | `no` | `Open` |
| 39 | `yes` | `Take care` |
| 40 | `no` | `Take care` |
| 59 | `no` | `Take care` |
| 60 | `no` | `Closed` |
| 60 | `yes` | `Closed` |

The two rows for 39 show what the rain changes: without the second one, a program that does not look at it would seem correct. The row for 60 with rain matters too. If you asked about “take care” first, that notice would come out and the park would stay open. With `elif`, the order is part of the answer.

A program that asks in another order also complies, if each condition says everything it needs. For example, starting with `wind < 40 and rain == "no"` for `Open`, going on with `elif wind < 60` for `Take care` and leaving `Closed` in the `else`. Compare it with the table, not with the text of this solution.

**A single notice:** in an `if`, `elif`, `else` chain a single branch is carried out, and the `else` receives everything that was left. With three separate `if`s you would have to guarantee both things another way.

It does not show: what to do if someone answers `Yes` or `YES`. For Python they are different strings from `"yes"`, and this program treats them as if it were not raining.

## 5. The reserved table

I would not sign the report as it is. On a Tuesday, with 1 person:

| Condition | With 1 person and day 2 |
| --- | --- |
| `people < 2` | `True` |
| `people > 8` | `False` |
| `people < 2 and people > 8` | `False` |
| `day == 1` | `False` |
| the complete condition | `False` |

`Booking` comes out, and no bookings are taken for 1 person. On a Tuesday with 9 the same happens. No number is less than 2 and greater than 8 at the same time, so the first part never holds. The program only rejects Mondays.

**What the tests had in common:** all the groups were from 2 to 8. The 2 and the 8 are well chosen, but they are half of each boundary. Their neighbors on the outside, 1 and 9, were missing. Going through both branches was not enough either: “No booking” was reached only because of the Monday.

You can sign any of these three, or another one that says the same:

- “Rejected. On a Tuesday with 1 person it gives `Booking`.”
- “Authorized only if someone checks beforehand that the group is from 2 to 8.”
- “Authorized when line 3 says `people < 2 or people > 8 or day == 1` and it is tested with 1 and with 9 on a day that is not Monday.” The program handed in is still not authorized.

Rejecting it because parentheses are missing does not hold up. Python joins the `and` first, and with parentheses around that part it fails just the same. Nor because of Mondays: that side works.

It does not show: what happens with a day 0 or 8. The job says they are not typed, and the program does not check it.

The programs, tables and verdicts are our own.
