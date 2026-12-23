---
original: a65687b008f2
---
# Would you sign these notes? (20 min)

**Allowed help:** no help. Read the fictional notes about the class's proofs. They contain **three wrong statements**. Before reviewing, mark which ones you would sign. For each one you reject, present the evidence that refutes it: a small graph, a row from the domain files, an output of `verificar.py` or the step of a proof that doesn't hold. Write a correction. Also defend the ones you keep, with a reason from the class.

A classmate prepared these notes to study. They're about the search from Logic 13, which marks each node on entering and doesn't follow edges to marked nodes, on finite directed graphs, with n nodes and m edges, and a search from u.

## Study notes

1. Termination doesn't need the graph to have no cycles: it uses that each call marks a node that wasn't marked, that marks aren't erased and that each adjacency list is finite.
2. Without marks, the search also terminates on any finite graph: each list has a finite number of rows, so each call finishes going through its own.
3. That padre(w) → w is an edge comes from the pseudocode: padre(w) ← v is written only inside the loop of buscar(v), which goes through the edges v → w.
4. Going up from parent to parent from a marked node, no node repeats: each parent was marked before its child, so the marking position goes down at each step.
5. Every node reachable from u ends up marked: from each marked node you go up through the parents to u, so there's a path from u to it, and that's what being reachable means.
6. In the proof by contradiction any walk from u to z works, even if it repeats nodes: it has a first position with an unmarked node, and it isn't u's.
7. The path the parents give is the shortest from the source: since it doesn't repeat nodes, it has no detours that could be shortened.
8. If the search marks when taking out of a stack and discards marked nodes, a node can go in several times, and termination is proved by counting the pairs that go in, at most 1 + m.

> **Source.** Our own application of the proofs in Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), to some fictional notes.
