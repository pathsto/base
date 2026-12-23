---
original: e0a07457591f
---
# The split you defend

## Back to the T-shirts (7 min)

Copy your first answer before touching it. Write the functions you would use now: what each one receives and what it returns. Predict how much is charged for 9, 10 and 12 T-shirts. Then compare with the end of this page.

- At first I shared the calculation out among… Now I would split it into…
- I thought that to check one part you needed… Now I would say that…
- The test that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

## Present your split (10 min)

Use your raffle program. Attach the plan and the predictions you made **before** running it.

- Show the arrows: which function calls which and what each one needs.
- Choose a function. Show the tests you gave it on its own and which part of the request decides its boundary.
- Show a test of the join and say what fault it could find that the separate tests do not find.
- Name a function that you decided **not** to separate, or one that you merged, and why.

Mark each decision as **backed**, **contradicted** or **without enough proof**. Close with a limit on what you can claim.

## Verification report (8 min)

- I did on my own… I consulted…
- I ran it on… with Python version… If I did not run it, I compared with…
- For each result I expected… I observed… I corrected… This is still not proved…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after writing yours

```python
def tshirts(quantity):
    total = quantity * 3000
    if quantity >= 10:
        return total - 5000
    return total
def delivery(total):
    if total >= 30000:
        return 0
    return 2000
def to_charge(quantity):
    total = tshirts(quantity)
    return total + delivery(total)
print(to_charge(9), to_charge(10), to_charge(12))
```

| Quantity | `tshirts` | `delivery` | Charged |
| --- | --- | --- | --- |
| 9 | 27000 | 2000 | 29000 |
| 10 | 25000 | 2000 | 27000 |
| 12 | 31000 | 0 | 31000 |

`delivery` receives the total already discounted and does not need to know how many T-shirts there are. It is tested on its own with 29999 and with 30000. A different split is also valid if it gives the same three prices, each part receives everything it uses and each one can be tested without the others or after the ones it needs. If your delivery part receives the quantity, it has to find out the total by itself: it works, but it depends on more things.

Our own template, program and criteria.
