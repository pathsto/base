---
original: dc2f06e77621
---
# What you would have to show

This class closes the stage. There is no new Python: you will use what you already know on a problem you have not seen, and rehearse how to defend it.

**Where to stop.** There are four sessions:

1. From the beginning to the third check.
2. Parts 1 and 2 of the practice.
3. Parts 3 and 4, with the notes from the workshop.
4. The oral rehearsal, the new cases and the submission. If it gets long, stop after the rehearsal.

## Each sentence asks for its own proof

Before defending something, look at what you are saying. Each sentence asks for something different.

| What you say | What is enough to show it | What is not enough |
| --- | --- | --- |
| “It does not meet the request” | A single case: the input, what the request asks for and what came out | That the code looks odd to you |
| “It meets it in these cases” | Those cases, with the expected result written before running | Other similar cases |
| “It always meets it” | A reason that holds for any input, or all the inputs if there are few | Many cases that came out right |
| “It is the minimum” | Two things: **this is enough** and **one less is not enough** | That it was enough |

You have already used the first three. The last one is the one that slips by most: when something was enough, it seems that the missing half is there too.

## A solved case

Fictional case. A club travels in cars with 5 seats, counting the driver’s. It asks for this: **“Tell me how many cars are needed, at least”**. 17 people are going.

The four steps from class 1 are still useful:

- **Understand.** A whole number of people goes in, from 0 up. A number of cars comes out. It does not matter who goes in each one.
- **Plan.** Start with no cars. While seats are missing, add a car.
- **Carry out.** Before the code, on paper: with 17 I expect 4. It is enough, because 4 × 5 = 20. With 3 there are 15 seats and 2 people are left out.
- **Look back.** Does it hold for any number?

```python
def cars(people):
    seats = 0
    how_many = 0
    while seats < people:
        seats = seats + 5
        how_many = how_many + 1
    return how_many
print(cars(17), 4)
print(cars(5), 1)
print(cars(6), 2)
print(cars(0), 0)
```

Each `print` shows what the function returns and what I expect. `4 4`, `1 1`, `2 2` and `0 0` come out. With 17, `seats` goes through 5, 10, 15 and 20.

Those four tests speak about four numbers. To speak about all of them, I look at the loop condition:

- **It is enough.** The loop stops when `seats < people` is false. On the way out there are seats for everyone.
- **One less is not enough.** To add the last car, the condition had to be true: with one car less, seats were missing. With even fewer, they are missing too. If none was added, there is nothing less than zero.
- **It ends.** In each round there are 5 more seats, so at some point they reach the number of people.

Both halves of the minimum come from the same line. It is not always this easy: in the practice you will have to look for them.

> **Source:** the four steps are George Pólya’s, told from [Problem Solving Strategies](https://pressbooks.oer.hawaii.edu/mathforelementaryteachers/chapter/problem-solving-strategies/), by Michelle Manes, © 2018, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary. The table, the case and the program are our own.
