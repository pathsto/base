---
original: b18a66fb3f8a
---
# What to keep from the notes

1. **Keep.** If there's a walk from u to z and u ≠ z, the shortest one is a path; if z is u, there's the path of length 0. And every path is a walk.
2. **Keep.** `diego,admins-dominio,miembro_de` and `admins-dominio,dc-01,admin_de` are the only edges leaving those nodes, and none leaves dc-01. The set contains diego and has no way out.
3. **Correct.** Two nodes reaching each other doesn't make the relation symmetric: it would have to happen with all pairs. From soporte you get to dc-01, by soporte, pc-02, diego, admins-dominio, dc-01, and from dc-01 you don't get to soporte: no edge leaves dc-01. The right version: reaching isn't symmetric in the domain; soporte and bruno reach each other because they're on the same cycle.
4. **Keep.** A walk from u to b and one from b to z merge into one from u to z, as in Logic 12.
5. **Keep.** Each call to buscar marks a node that wasn't marked, and none is ever unmarked: with 13 nodes there are at most 13 calls. Each call goes through a finite list of edges.
6. **Correct.** The search without marks doesn't build paths: it follows walks, and a walk can repeat nodes. From ana it enters bruno, ventas, pc-01, bruno and doesn't terminate; `sin_marcas.py` shows it with a `RecursionError`. The bound of 12 holds for paths, not for walks. The right version: without marks, the search terminates only if no cycle can be reached from the source, as from diego.
7. **Keep.** `pc-02,diego,sesion_de`, `diego,admins-dominio,miembro_de` and `admins-dominio,dc-01,admin_de`, and nothing leaves dc-01.
8. **Correct.** A sequence that stops doesn't prove there's no other one: from ana there are walks that don't go through eli. What justifies that pc-viejo isn't marked is that the 12 marked nodes have no way out, or, more briefly, that no edge ends at pc-viejo. The right version: a no is justified with a set that contains ana and that no edge leaves, and pc-viejo isn't in it.

Notice what separates 3 from 4: both are about properties of the relation, and 4 is proved for any triple, while 3 generalizes from a single pair. 5 and 6 are about termination: 5 counts calls, which mark different nodes; 6 counts edges of paths, which the search without marks doesn't respect. 2 and 7 count reachable nodes the same way and are right. 8 has the right conclusion and the wrong reason, like the sequences that fail in Logic 12.

> **Source.** Our own application of the search of Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), Chapter 6, introduction, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), to the fictional notes.
