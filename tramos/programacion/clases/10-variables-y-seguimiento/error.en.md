---
original: 01aae495ed01
---
# Notes on three programs

Fictional cases. The notebook has **four wrong notes**.

**Pool.** It keeps the capacity and the free places.

```python
capacity = 50
free = capacity
capacity = capacity + 20
free = free - 15
print(capacity, free)
```

**Sign.** It puts together the sign for an apartment.

```python
floor = "4"
door = 4
print(floor, door)
floor = floor + "B"
print(floor)
```

**Scale.** It adds the 2 kilos of the box. Someone types `30`, unless the note says otherwise.

```python
reading = input("Kilos: ")
weight = int(reading)
print("Reading:", reading)
weight = weight + 2
print("With box:", weight)
```

- **J.** In the pool, after line 2, `capacity` and `free` refer to the same 50.
- **K.** In the sign, line 3 shows `4 4`. From that output alone you cannot tell which of the two is a string.
- **L.** In the scale, after line 2, `reading` and `weight` refer to a number.
- **M.** In the pool `70 55` comes out, because line 3 also adds 20 to `free`.
- **N.** In the sign, if line 4 says `floor = floor + door`, line 5 shows `44`.
- **O.** In the scale, if `30 kg` is typed, “Reading: 30 kg” never comes out, because the program stops on line 2.
- **P.** In the pool, if lines 3 and 4 are swapped, the output does not change.
- **Q.** In the sign, adding `floor = 7` at the end stops the program, because `floor` was already a string.
- **R.** In the pool, if lines 2 and 3 are swapped, `70 55` comes out, because `free` takes the capacity later.

Write down your verdict on each note before working out the tables. Then work them out and check in Python Tutor. If you cannot open it, the tables are enough. For each mistake, quote the row, the arrow or the message that refutes it and write a note you would sign. For each correct note, point to what backs it. Keep your verdict before opening the solution.

The programs and the notes are our own.
