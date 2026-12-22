---
original: 1362feb94510
---
# Would you sign these notes? (20 min)

**Allowed help:** no help. Read the fictional notes on reachability and search. They contain **three wrong claims**. Before checking, mark which ones you would sign. For each one you reject, present a path, a set with no way out, a small graph or a row from the domain's files that refutes it, and write a correction. Also defend the ones you keep, with an example or a reason from the class.

A classmate prepared these notes to study. They're about finite directed graphs, with the definitions of the class, and about the graph of the test domain.

## Study notes

1. z is reachable from u if there's a walk from u to z; by the theorem of Logic 12, that happens if and only if z is u or there's a path from u to z.
2. From diego 3 nodes are reachable, counting diego: no edge leaves {diego, admins-dominio, dc-01} toward the outside.
3. From soporte you get to bruno and from bruno to soporte; so, in the test domain, reaching is a symmetric relation.
4. Reaching is transitive: if from u you get to b and from b you get to z, merging the two walks you get from u to z.
5. The search that marks each node on entering and doesn't follow edges to marked nodes terminates even if the graph has cycles: each call marks a new node, and there are finitely many.
6. The search that doesn't mark nodes also terminates in the test domain, because no path has more than 12 edges.
7. From pc-02 4 nodes are reachable, counting pc-02: pc-02, diego, admins-dominio and dc-01.
8. The search from ana doesn't mark pc-viejo. To justify it, it's enough to show that ana, ventas, pc-01, eli doesn't continue: no edge leaves eli.

> **Source.** Our own application of the search of Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), Chapter 6, introduction, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and of the definitions of Logic 12, to some fictional notes on the test domain.
