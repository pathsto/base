---
original: 7cbf25f4f163
---
# The same calculation in a program

Fictional case. A gym completes “Today we train ___”. It has six earlier messages and one rule: **what was trained yesterday is worth 0 today**.

```python
examples = ["legs", "arms", "legs", "back", "legs", "arms"]
options = ["legs", "arms", "back", "abs"]

def count(examples, option):
    times = 0
    for e in examples:
        if e == option:
            times = times + 1
    return times

def score(examples, yesterday, option):
    if option == yesterday:
        return 0
    return count(examples, option)

for option in options:
    print(option, count(examples, option), score(examples, "legs", option))
```

Each line shows the option, how many examples it has and its score. Yesterday was legs:

```text
legs 3 0
arms 2 2
back 1 1
abs 0 0
```

## What a person wrote

- The list of options. A word that is not there gets no score at all.
- The rule: the `if` in `score`, with its 0.
- The way of counting: one point per example.

The 2 for “arms” and the 1 for “back” are not written anywhere. They come from going through `examples`.

## Other examples, another table

I change only the first line:

```python
examples = ["abs", "back", "abs"]
```

Another table comes out:

```text
legs 0 0
arms 0 0
back 1 1
abs 2 2
```

I did not touch any function. With other examples, the same program gives other scores. That is what people mean when they say a model “learns from examples”: there is a calculation, and its result depends on the data. Large models do a much longer calculation than this one, and you are going to build it little by little in this stage.

To correct a number you have to know which of the two places it comes from. If “back” comes out low because there are few examples, touching the rule does not fix the data. If “legs” gives 0 because of the rule, gathering more examples does not move it.

## Decide before going on

Go back to the six examples from the beginning. Yesterday was “back”. On your sheet, without running anything:

- Write the four lines that come out.
- You will find two scores at 0. Do they have the same cause?
- Someone wants to delete the rule: “With more examples the program will figure out by itself not to repeat”. Will that happen with this calculation? What data is not in the list?

Keep your answers for the check.

## To take with you

- A language model gives a score to each possible continuation. Choosing one is another step.
- The shape of the table says how much doubt there is: several close together, or only one at the top.
- A score can come from a rule someone wrote, from a calculation over examples or from both.
- To find out whether it depends on the examples, add examples of that option, repeat the calculation and look at what moves. If it stays fixed, you still have to find out whether it is a rule or a copied number.

Program, cases and tables are our own. The outputs are from Python 3.14.3.
