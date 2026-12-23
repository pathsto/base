---
original: 2dde020ead39
---
**Allowed help:** none on your first attempt at each block, with paper and these instructions. When you close each block, documentation: the indicated sections of Levin’s *Discrete Mathematics* and of *Sets, Logic, Computation*, only after you write down what you expect to find.

# Does each input give a single image?

Before deciding, write down what you expect. Before opening one of the book’s checks or the worked solution, write down what you expect it to confirm. Keep your attempts even if you correct them. In each block, write down which row, which column or which preimage decides each answer.

## Functions in the book (35 min)

Open [Discrete Mathematics: An Open Introduction, §5.2](https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html), by Oscar Levin. Read from the beginning to Example 5.2.3 and then the subsection *Surjections, Injections, and Bijections*. The book writes a small function in *two-line notation*: each input on top and its image below it. It’s this class’s table read by rows. It uses *range* as this class does, and calls an injective function *one-to-one* and a surjective one *onto*.

1. In Example 5.2.2, the book shows that matching each person to their phone number isn’t a function, in either direction. For each direction, say which of the two conditions from reading 1 fails and with which case the book shows it. Is there another condition that could fail and the book doesn’t mention?
2. In Example 5.2.3, the rule h fails for two reasons. Say which one is existence and which one uniqueness.
3. Solve Reading Question 2 (*Reading Questions*) with a three-element example for each case you say is possible. The book doesn’t publish the answer: check it with the column argument from reading 2 and then with this class’s worked solution.
4. Solve Exercises 1, 2 and 3 (*Exercises*). For each function, write down on paper the preimage that refutes each property or say that you went through all the columns. Then press *Activate* and use the automatic check with *Check Responses*. If you press *Randomize*, the book changes the data; work with the ones it shows.

**To pick up again**, save your decisions with their row, their column or their preimage. When you come back, explain without looking why in Exercise 2 an injective function also has to be surjective.

## User numbers (45 min)

Imagine a test system. Each file stores its owner’s number, not their name. To show the owner’s name, the system looks the number up in a spreadsheet. The users are U = {lucas, mía, nahuel, olivia, pablo} and the numbers, N = {1000, 1001, 1002, 1003}.

| user | number |
|---|---|
| lucas | 1000 |
| mía | 1001 |
| nahuel | 1002 |
| olivia | 1001 |
| pablo | (none yet) |

Before calculating, predict whether the spreadsheet can be read backwards, from number to name, and how many changes it will need.

1. Write the spreadsheet as a set of pairs u. Is u a function from U to N? Name the element that decides it.
2. pablo is assigned 1003. Build the table of u, with one row per user and one column per number. Write u⁻¹(y) for each y in N and decide whether u is injective and whether it’s surjective.
3. A file has 1001 as its owner. Which name should the system show? Which condition fails for the inverse relation to be a function from N to U?
4. Look for the smallest change that makes the inverse relation a function. Before looking, write down whether you think changing a number within N is enough. Write the inverse as a set of pairs and check with its table that each row has a single ✓.
5. With N of four numbers, can there be any injective function from U to N? Justify it without trying cases.

**To pick up again**, save the table and the inverse from step 4. When you come back, explain without looking why step 4 can’t be solved by changing olivia’s number to another one in N.

## Chaining functions (40 min)

If f: A → B and g: B → C are functions, their **composition** is the function g ∘ f: A → C with (g ∘ f)(x) = g(f(x)): first f is applied and then g. The one applied first goes on the right. As pairs, (x, z) is in g ∘ f if there is a y with (x, y) in f and (y, z) in g. They’re the two-step pairs of class 05, now with one arrow from each relation.

**Worked example.** With f(1) = b and g(b) = 5, (g ∘ f)(1) = g(f(1)) = g(b) = 5: the pair (1, b) of f and the pair (b, 5) of g give the pair (1, 5) of g ∘ f.
It reads from right to left: first f, which is on the right, and then g, even though g is written first.

Keep going with the test system. After the fix, the numbers are N' = {1000, 1001, 1002, 1003, 1004} and the function that gives the name for each number is

name = {(1000, lucas), (1001, mía), (1002, nahuel), (1003, pablo), (1004, olivia)}.

There are four files, K = {a1, a2, a3, a4}, and the function owner: K → N' is owner = {(a1, 1000), (a2, 1004), (a3, 1001), (a4, 1000)}.

1. Before calculating, predict whether name ∘ owner will be injective. Work it out as a set of pairs and say in words what it does.
2. Decide whether name ∘ owner is injective and whether it’s surjective onto U, with the preimage that decides each one. name is bijective: why isn’t the composition?
3. Does owner ∘ name make sense? Explain what would be needed.
4. Solve Exercise 20 of [Levin, §5.2](https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html). In the first two questions, if the answer is yes, prove it by following an arbitrary element, as in class 04. In the last two, give a small example for what can’t be guaranteed.

The first two questions of Exercise 20 are Problems 3.5 and 3.6 of [Sets, Logic, Computation](https://slc.openlogicproject.org/), Chapter 3: “Show that if f : A → B and g : B → C are both injective, then g ∘ f : A → C is injective,” and the same with “surjective.” Neither Levin nor that book publish solutions: check each example by going through its pairs and then compare with this class’s worked solution.

**To pick up again**, save the composition and the examples from item 4. When you come back, redo the example for the third question without looking.

## A verdict on the download codes (45 min)

Imagine a test download server that stores 250 files. For each one, a program works out from its content a two-digit checksum, from 00 to 99. The person in charge has this sample of six files.

| file | code |
|---|---|
| report.pdf | 41 |
| report-v2.pdf | 17 |
| photos.zip | 41 |
| backup.tar | 08 |
| key.txt | 17 |
| notes.md | 63 |

A colleague prepared these claims for the person in charge.

- (i) “That report.pdf and photos.zip have the same code doesn’t stop the table from being a function: each file has a single code.”
- (ii) “The function isn’t injective, because there are codes, like 00, that don’t belong to any file in the sample.”
- (iii) “If I download key.txt and its code is 17, I have exactly the key.txt on the server.”
- (iv) “With three-digit codes, from 000 to 999, each code would identify a single file, because there would be more codes than files.”

Write a verdict. For each claim, decide whether the conclusion is true and whether the reason it gives supports it. Justify it with rows, columns and preimages from the table. Write the preimage of each code that appears in the sample and decide whether the function from the six files to {00, …, 99} is injective and whether it’s surjective. Say how many codes in the sample, at least, would have to change for it to be injective. Also say whether you can be sure that two of the 250 files share a code even if the sample had no collision. Someone else has to be able to check each answer with the table. Close with what the table doesn’t prove: what you’d need to check outside it to trust that a matching code guarantees the file.

**To pick up again**, save the verdict and the predictions from all four blocks. Copy your results into the practice submission. After comparing with the worked solution, mark the first difference and redo that reasoning. If everything matches, add a seventh file to the sample without breaking the injectivity you achieved and explain why with 101 files it would no longer be possible.

> **Sources for all four blocks.** The first and item 4 of the third point to Oscar Levin, [Discrete Mathematics: An Open Introduction, 4th ed., §5.2](https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): it’s only linked, and its examples and exercises aren’t copied. The definition of composition in the third is adapted from Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), §3.5 (Definition 3.21), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with its link to the two-step pairs, which the book raises in Problem 3.7; Problems 3.5 and 3.6 are quoted. The second block, items 1 to 3 of the third and the fourth block are our own fictional cases.
