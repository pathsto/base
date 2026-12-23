---
original: ddb5a22579b2
---
**Allowed help:** none on your first attempt at each block, with paper and these instructions. When you close each block, documentation: the indicated sections of Levin’s *Discrete Mathematics* and of *Sets, Logic, Computation*, only after you write down what you expect to find.

# Which pairs does each relation have?

Before deciding, write down what you expect. Before opening one of the book’s checks or the worked solution, write down what you expect it to confirm. Keep your attempts even if you correct them. In each block, write down which pair or which path decides each answer.

## The properties in the book (35 min)

Open [Discrete Mathematics: An Open Introduction, §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html), by Oscar Levin, and read the subsection *Properties of Relations*. The book writes pairs with parentheses, like this class, and calls the relation R. After the examples it uses two more words. A relation is **irreflexive** if no element has a loop. It’s **antisymmetric** if the way there and the way back appear together only when x = y.

1. In Example 2.6.13, the book shows that “sums to zero” isn’t transitive with a = 5, b = −5 and c = 5. Which case from reading 2 is it? Write it as a path of two arrows.
2. Solve Reading Question 1 of §2.6 (*Reading Questions*). For each property, write down on paper whether it holds and with which pair or which argument. Only then mark it in the book and read the feedback.
3. Solve Practice Problems 2 and 3 (*Practice Problems*). For each relation, write down on paper a pair that refutes the property or a reason why it holds for all of them. Then press *Activate* and use the automatic check. If you press *Randomize*, the book changes the data; work with the ones it shows.
4. In Practice Problem 4, draw the graph of each relation before activating it and mark on paper the statements you think are correct.

**To pick up again**, save your decisions with their pair or their argument. When you come back, explain without looking why “not symmetric” and “antisymmetric” aren’t the same thing.

## Prerequisites in a workshop plan (45 min)

Imagine a cultural center that puts together a plan of five workshops: terminal, networks, scripts, web and crypto. The relation P, “is a direct prerequisite of,” has these pairs.

- (terminal, networks) and (terminal, scripts): terminal is a prerequisite of networks and of scripts.
- (networks, web) and (scripts, web): web requires networks and scripts.
- (networks, crypto): crypto requires networks.

Before calculating, predict which properties P will have and how many pairs you’ll have to add for it to be transitive.

1. How many pairs does the product of the set of workshops with itself have? How many does P have?
2. Build the table of P and its directed graph.
3. Decide whether P is reflexive, symmetric, antisymmetric and transitive. For each one, name the element, the pair or the path that decides it, or explain how you checked them all.
4. Write P⁻¹ and say in words which relation it is.
5. Work out P ∘ P and (P ∘ P) \ P. Add those pairs to P and work out again the two-step pairs of the new relation. Repeat until no new pair appears. How many rounds did it take? What does the final relation say about the workshops?
6. Because of a data entry error, someone adds the pair (web, terminal). Before calculating, write down what you expect. Repeat step 5 with that relation. Which pairs of the final relation show that the plan can’t be taken? Why?

**To pick up again**, save the table, the graph and the final relations from steps 5 and 6. When you come back, explain without looking why a loop in the final relation of step 6 is a problem for the plan.

## Relations to order (40 min)

Now there’s no case: you choose the relation. Before each item, write down whether you think it can be done.

1. Solve Additional Exercises 4, 5 and 6 of [Levin, §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html) (*Additional Exercises*). In each one, list the pairs, draw the graph and name the pair or the path that shows the property that fails.
2. In Additional Exercise 7, the book gives a wrong argument. Point out the step that fails and show it with the smallest relation you can find.
3. Correct the statement and prove it: if Q is symmetric and transitive, and every element is related to some element, then Q is reflexive. Say in which step you use each hypothesis.
4. Give an example of a relation that is reflexive and symmetric but not transitive, and another of an equivalence relation. Don’t use numbers or sets: use people, places or objects you know. In the first one, name the path without a shortcut.

Item 4 takes parts (a) and (d) of Problem 2.2 of [Sets, Logic, Computation](https://slc.openlogicproject.org/), Chapter 2. Zach asks: “Give examples of relations that are (a) reflexive and symmetric but not transitive, […] and (d) reflexive, symmetric, and transitive. Do not use relations on numbers or sets.” Neither that book nor Levin’s additional exercises publish solutions: check each example by going through its pairs and then compare with this class’s worked solution.

**To pick up again**, save the examples and the proof. When you come back, redo the example from exercise 6 without looking.

## A verdict on the network’s keys (45 min)

The fictional test network from reading 2 added two servers, dev and backup. Now another relation matters, K: “holds a key to log in without a password to.” Whoever takes control of a server can use its keys.

| K | web | vpn | wiki | dev | db | backup |
|---|---|---|---|---|---|---|
| **web** | | ✓ | | | | |
| **vpn** | ✓ | | ✓ | ✓ | | |
| **wiki** | | | | | ✓ | |
| **dev** | | | | | ✓ | |
| **db** | | | | | | ✓ |
| **backup** | | | | | ✓ | |

A colleague prepared these claims for the security manager.

- (i) “K isn’t symmetric, and one pair is enough to show it.”
- (ii) “Since no server has a key for itself, K can’t be transitive.”
- (iii) “From web, an intruder reaches only vpn, which is the only server web has a key for.”
- (iv) “For whoever controls web not to reach db, it’s enough to delete the key (wiki, db).”

The manager proposes deleting the key (web, vpn). But web needs to keep logging in to vpn for its backups.

Write a verdict. For each claim, decide whether the conclusion is true and whether the reason it gives supports it. Justify it with pairs and paths from the table. List all the servers that whoever controls web reaches. Include your opinion on the proposal and the smallest number of keys you’d delete so that web doesn’t reach db without losing its access to vpn. Someone else has to be able to reproduce each path you give with the table. Close with what the key table doesn’t prove: what you’d need to check outside it to claim that web doesn’t reach db.

**To pick up again**, save the verdict and the predictions from all four blocks. Copy your results into the practice submission. After comparing with the worked solution, mark the first difference and redo that calculation. If everything matches, delete a single pair from the table so that (iv) becomes true and explain what changes in the list of servers web reaches.

> **Sources for all four blocks.** The first and the third point to Oscar Levin, [Discrete Mathematics: An Open Introduction, 4th ed., §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): it’s only linked, and its examples and exercises aren’t copied. Item 4 of the third adapts Problem 2.2 of Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), Chapter 2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): it’s cut down to two parts, and Zach’s wording is quoted. Step 5 of the second follows the idea of transitive closure in SLC, §2.7, Definition 2.40. The second block, item 3 of the third and the fourth block are our own fictional cases.
