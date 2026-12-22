---
original: ec3136e586b6
---
# Why the parents give a path

In Logic 13 you built paths by going up from parent to parent and ran them through `camino.py`. That checked some paths in one graph. This block proves that **all** the ones the parents give are paths, in any graph. The proof is by strong induction, as in Logic 08, and three of its reasons are yours to complete.

## What is known about the parent

In the pseudocode, `padre(w) ← v` is written in a single place: inside the loop of `buscar(v)`, which goes through the edges v → w, and only if w wasn't marked. Right after, `buscar(w)` marks w, and from then on the condition “if w isn't marked” is false. So each marked node other than u has **a single parent**, which doesn't change anymore, and u has no parent.

## The statement

Number the marked nodes in the order in which they get marked: u is the 1st, the next one is the 2nd, and so on. Call P(k) this statement:

> If v is the k-th marked node, going up from parent to parent from v you get to u, and that list, turned around, is a path from u to v in which every node was marked at position k or earlier.

You have to prove P(k) for each k from 1 up to the number of marked nodes.

## The proof, with three reasons to complete

**Base case, k = 1.** The first marked node is u, because `buscar(u)` is the first call and starts by marking. The list is just u: a path of length 0.

**Inductive step.** Suppose P(1), P(2), …, P(k − 1) hold, and let v be the k-th marked node, with k ≥ 2. Since v isn't u, `buscar(v)` was called from the loop of some call `buscar(p)`, and there padre(v) = p was recorded.

- **(i)** p → v is an edge in `aristas.csv`. *To complete: why?*
- **(ii)** p was marked before v. *To complete: why?*
- **(iii)** By (ii), p is the j-th marked node for some j < k. By the hypothesis P(j), going up from p you get to u, and the list turned around, u, …, p, is a path in which every node was marked at position j or earlier.
- **(iv)** v doesn't appear in the path u, …, p. *To complete: why?*

With (i), adding v at the end of u, …, p gives a walk from u to v; with (iv), it doesn't repeat nodes: it's a path. Its nodes were marked at position j or earlier, and v at k: P(k) holds.

**Why strong induction.** The parent of the k-th doesn't have to be the (k − 1)-th. From ana, eli is the 12th marked node and its parent, pc-01, the 3rd. That's why the step assumes P(j) for any j < k, not just P(k − 1).

## A case from the domain

Fictional case, on the files from Logic 11. In the search from ana, dc-01 is the 9th marked node. Going up from parent to parent: dc-01 (9th), admins-dominio (8th), diego (7th), pc-02 (6th), soporte (5th), bruno (4th), pc-01 (3rd), ventas (2nd), ana (1st). The positions go down at each step, as (ii) says, and that's why no node repeats. Turned around, the list is a path of length 8; each consecutive pair is a row of `aristas.csv`, as (i) says.

## What it says and what it doesn't

The statement has a consequence: **every marked node is reachable from u**, because it has a path from u. It doesn't say the opposite, that every reachable node ends up marked: that's another statement and it's the topic of the next block. Nor does it say that the path is the shortest or the only one.

**Follow the case in the file.** With the table of parents you built in Logic 13 from ana, go up from parent to parent from srv-archivos and write down the marking position of each node. For each parent → child pair, find its row in your copy of `aristas.csv` and write the letter (i) next to it. How many rows did you mark? What position does srv-archivos's parent have, and why isn't it the 9th?

**To complete.** Write on your sheet the reasons for (i), (ii) and (iv). Each one comes from looking at the pseudocode or at what has already been proved in this block. Save them before the check.

> **Sources.** The proof is adapted from Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, second paragraph of the proof of the lemma, “by induction on the order in which vertices are marked”, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, the parent of the recursive version from Logic 13, the step split into four parts with three to complete, and the part that shows no nodes repeat, which Erickson settles by counting edges. The domain case is our own and fictional.
