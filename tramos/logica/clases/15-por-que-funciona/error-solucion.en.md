---
original: 1e78fb662f4b
---
# What to keep from the notes

1. **Keep.** These are the three things the proof in the first block uses. The domain's cycles don't change it: from ana, the edges that close cycles, like bruno → ventas, lead to a marked node and are skipped.
2. **Correct.** Each list being finite bounds what each call does, not how many calls there are. Without marks, from ana, `buscar(bruno)` calls `buscar(ventas)` again, and the loop ventas, pc-01, bruno repeats endlessly: in Logic 13, `sin_marcas.py ana` ended with a recursion error. The correct version: without marks, the search from u terminates if and only if no cycle is reached from u, as from diego.
3. **Keep.** It's step (i) of the second block: the only line that records a parent is inside the loop “for each edge v → w.”
4. **Keep.** It's step (ii) of the second block: a sequence of positions that goes strictly down doesn't repeat values. From ana, the way up from dc-01 goes through positions 9, 8, 7, 6, 5, 4, 3, 2 and 1.
5. **Correct.** The reason proves the opposite of what it claims: that every **marked** node is reachable. That every reachable node ends up marked is the converse, and it needs another proof, the one in the third block, with the first unmarked node of a walk. The difference shows in a search that stops early: the one in the practice's verdict gives valid paths and yet, from ana, leaves carla unmarked, and carla is reachable. The correct version: every marked node is reachable, by the parents; every reachable node ends up marked, by the proof in the third block, which uses that each call goes through its whole list.
6. **Keep.** The proof doesn't use that the walk is a path: the well-ordering principle gives a first unmarked position in any finite list, and it isn't the first, because u is there, marked.
7. **Correct.** Not repeating nodes doesn't make it the shortest. In a copy of `aristas.csv` with the row `ana,soporte,miembro_de` at the end, the parents give ana, ventas, pc-01, bruno, soporte, of length 4, and the shortest is ana, soporte, of length 1: the search got to soporte through bruno before looking at ana → soporte. The correct version: the parents give a path, not necessarily the shortest; for the shortest you need a search with a queue.
8. **Keep.** From ana, 15 pairs go in, 1 + 14, even though 12 nodes are marked: ventas, pc-01 and soporte go in twice. Each turn takes out a pair, so there are at most 15 turns.

Notice what separates 1 from 2: both are about termination, but 1 names the marks and 2 relies only on the lists. 3 and 4 are both right: they're the two facts in the inductive step. 5 and 6 are about the same statement, the one in the third block: 6 describes its proof correctly, and 5 replaces it with the converse. 7 is an error with no pair: it takes for granted a property that no proof promises.

> **Source.** Our own application of the proofs in Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), to the fictional notes.
