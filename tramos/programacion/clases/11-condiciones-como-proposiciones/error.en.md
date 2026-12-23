---
original: 6c9aad737c7b
---
# Notes on three decisions

Fictional cases. The notebook has **four wrong notes**.

**Belt.** It chooses the box for a parcel according to its weight.

```python
weight = int(input("Weight: "))
if weight >= 10:
    box = "medium"
elif weight >= 20:
    box = "large"
else:
    box = "small"
print(box)
```

**Watering.** It waters if the soil is dry and it is night.

```python
dry = False
night = True
if dry and night:
    print("Water")
else:
    print("Wait")
```

**Coupon.** It takes 200 off with coupons 5 and 8.

```python
coupon = int(input("Coupon: "))
price = 1000
if coupon == 5 or 8:
    price = price - 200
if price < 1000:
    print("Discounted")
print(price)
```

- **J.** On the belt, with a parcel of exactly 10 `medium` comes out, because the boundary is included on line 2.
- **K.** On the belt, with a parcel of 25 `large` comes out, because 25 also meets line 4.
- **L.** In the watering, if line 3 said `or` instead of `and`, the output would change in two of the four cases.
- **M.** In the coupon, with 8 `Discounted` and `800` come out. That test alone does not show any fault.
- **N.** In the watering, `Wait` comes out only when the soil is not dry and it is not night.
- **O.** On the belt, there is no weight for which `large` comes out, even though the word is written in the program.
- **P.** In the coupon, with 3 only `1000` comes out, because 3 is neither 5 nor 8.
- **Q.** In the watering, if line 3 said `if not dry or not night:` and the two texts were swapped, the same would come out in all four cases.
- **R.** In the coupon, if line 5 said `elif`, with 8 the same would come out as now.

Write down your verdict for each note before making the tables. Then make them and check in Python Tutor. If you cannot open it, the tables are enough. For each mistake, quote the condition and the value that refute it, and write a note you would sign. For each correct note, point to what backs it. Keep your verdict before opening the solution.

The programs and the notes are our own.
