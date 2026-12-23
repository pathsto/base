---
original: c36c46bd69bb
---
# Debugging notebook

Fictional cases. The notebook has **four wrong notes**. The three programs have one bug each, and that is not the mistake you are looking for: you judge what each note says.

**Canoes.** Request: “Each hour of canoe costs 500. Each life jacket adds 100. The insurance adds 300, only once”. `canoes(2, 3)` has to give 1600 and gives 1900.

```python
def canoes(hours, jackets):
    amount = hours * 500
    amount = amount + jackets * 100
    return amount + hours * 300
```

**Steps.** Request: “You receive the steps of each day, in order. Return how many times a day beat the previous one. The first day has no previous one”. `improvements([300, 200, 400])` has to give 1 and gives 2.

```python
def improvements(steps):
    previous = 0
    times = 0
    for day in steps:
        if day > previous:
            times = times + 1
        previous = day
    return times
```

**Delivery.** Request: “Parcels over 20 kilos do not travel. Charge 10 for each kilo of the ones that travel”. `charge([20, 5, 30])` has to give 250 and gives 50.

```python
def accepted(weights):
    going = []
    for weight in weights:
        if weight < 20:
            going.append(weight)
    return going
def kilos(going):
    total = 0
    for weight in going:
        total = total + weight
    return total
def charge(weights):
    going = accepted(weights)
    return kilos(going) * 10
```

- **J.** In the canoes, a `print` between lines 2 and 3 shows `1000` when `canoes(2, 3)` is run. With that case, it is ruled out that the failure starts on line 2.
- **K.** In the canoes, if `- 300` is added at the end of line 4, `canoes(2, 3)` gives 1600. The bug is corrected.
- **L.** In the canoes, one person corrects line 4 with `return amount + 300`. Another leaves `return amount` there and writes `amount = 300 + hours * 500` on line 2. Both corrections meet the request.
- **M.** In the steps, the list `[300]` is enough to see the failure: 0 is expected and it returns 1.
- **N.** In the steps, with `[300, 200, 400]`, at the end of pass 2 you see `times` at 1 and 0 was expected. The failure starts on pass 2.
- **O.** In the steps, with `[0, 500]` the program returns 1, which is what is expected. So that list alone is no use for finding the bug.
- **P.** In the delivery, `kilos([20, 5])` returns 25. With that list the function does what it has to do, so it is worth looking at which list it receives when `charge` calls it.
- **Q.** In the delivery, with `[20, 5, 30]`, before line 11 you see `total` at 5 and 25 was expected. The failure starts in `kilos`.
- **R.** In the delivery, `charge([10, 5, 30])` gives 150, as expected. That rules out that the failure starts in `accepted`.

Write down your verdict for each note before running anything. Then check on Python Tutor, adding the `print` or the change the note mentions. If you cannot open it, follow the calls with a pencil. For each error, write the value or the test that refutes it and a note you would sign. For each correct one, point to what backs it. Keep your ruling before opening the solution.

The programs and the notes are our own.
