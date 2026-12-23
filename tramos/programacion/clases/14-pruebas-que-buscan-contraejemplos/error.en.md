---
original: 6ccb15fe008e
---
# Notes on three functions

Fictional cases. The notebook has **four wrong notes**.

**Elevator.** Request: “It goes up with 6 people at most”.

```python
def goes_up(people):
    return people < 6
```

**Till.** Request: “Add up all the amounts in the list. Refunds come with a minus sign and are added too”.

```python
def till(amounts):
    total = 0
    for amount in amounts:
        if amount > 0:
            total = total + amount
    return total
```

**Shifts.** Request: “Return `True` if the same person appears twice in a row. If not, `False`”.

```python
def repeats(shifts):
    previous = None
    for person in shifts:
        if person == previous:
            return True
        previous = person
    return False
```

- **J.** In the elevator, with 5 and with 7 people it returns what is asked. The 6 is in the middle, so it is covered too.
- **K.** In the elevator, if line 2 said `people <= 7`, a test with 6 would pass and would not show that there is a mistake.
- **L.** In the elevator, `goes_up(6)` is enough to say that the function does not meet the request, even if twenty other tests pass.
- **M.** In the till, the test with the empty list passes. On its own it shows no fault.
- **N.** In the till, there are counterexamples with a single amount.
- **O.** In the till, for the list `[100, -30]` you have to write down 100 as the expected result.
- **P.** In the shifts, `["Ana", "Ana"]` and `["Luz", "Ana", "Ana"]` give `True`. A function that always returns `True` passes those two tests as well.
- **Q.** In the shifts, `["Ana", "Luz", "Ana"]` is a counterexample: Ana is there twice and the function returns `False`.
- **R.** In the shifts, if the last line were `return None`, the test with the empty list would still pass.

Write down your verdict for each note before running anything. Then check on Python Tutor. If you cannot open it, follow the calls with a pencil. For each error, quote the sentence from the request or the call that refutes it, and write a note you would sign. For each correct one, point to what backs it. Keep your ruling before opening the solution.

The programs and the notes are our own.
