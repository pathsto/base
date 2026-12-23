---
original: 2a8f64824bea
---
# Notes on three loops

Fictional cases. The notebook has **four wrong notes**.

**Rain.** It counts the dry days and adds up the millimeters.

```python
rain = [12, 0, 5, 0]
dry = 0
total = 0
for millimeters in rain:
    total = total + millimeters
    if millimeters == 0:
        dry = dry + 1
print(dry, total)
```

**Tank.** It takes out three liters at a time while more than one is left.

```python
liters = 7
while liters > 1:
    liters = liters - 3
    print(liters)
print("End")
```

**Pets.** It counts the appointments at a vet’s.

```python
appointments = ["cat", "dog", "cat"]
count = {}
for pet in appointments:
    if pet in count:
        count[pet] = count[pet] + 1
    else:
        count[pet] = 1
summary = count
print(summary)
```

- **J.** In the rain program, every time the loop is about to decide whether to do another round, `total` is the sum of the millimeters already visited.
- **K.** In the rain program, if line 3 becomes the first line of the body, the output does not change, because `total` still starts at 0.
- **L.** In the rain program, with the empty list `0 0` comes out, and lines 5, 6 and 7 are never carried out.
- **M.** In the tank program, the number 1 comes out on the screen, even though with 1 liter the condition in line 2 is false.
- **N.** In the tank program, if line 2 says `while liters != 1:`, it ends with any number greater than 1, because `liters` always goes down.
- **O.** In the tank program, if line 4 loses its four spaces, only `1` and `End` come out, because the `print` is left outside the loop.
- **P.** In the pets program, the first round carries out line 5, because a new key starts at 0.
- **Q.** In the pets program, if `print(count["parrot"])` is added at the end, first the dictionary comes out and then the program stops with a `KeyError`.
- **R.** In the pets program, if `count["parrot"] = 1` is added between lines 8 and 9, the last line shows the same as before.

Write down your verdict for each note before making the tables. Then make them and check on Python Tutor. If a note is about a program that might not end, decide it on paper. If you cannot open the page, the tables are enough. For each error, cite the round, the value or the message that refutes it and write a note you would sign. For each correct one, point to what backs it. Keep your ruling before opening the solution.

The programs and the notes are our own.
