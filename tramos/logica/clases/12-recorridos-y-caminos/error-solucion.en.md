---
original: a1ef839d19e4
---
# What to keep from the notes

1. **Keep.** bruno, ventas, pc-01, bruno, ventas is a walk that repeats nodes and the edge from bruno to ventas; ana, ventas, pc-01 repeats nothing and is a path.
2. **Correct.** Length counts edges: ana, ventas, pc-01 follows `ana,ventas` and `ventas,pc-01`, so it has length 2. Correct version: the length is the number of edges, one less than the number of nodes in the sequence, counting each visit.
3. **Keep.** A node alone follows no edge and repeats nothing: it's a path of length 0. The program camino.py says the same about pc-viejo.
4. **Correct.** A cycle ends at the node it starts from, so it repeats that node: bruno, ventas, pc-01, bruno goes through bruno twice and isn't a path. Correct version: a cycle doesn't repeat nodes except the first, which comes back at the end; that's why it's a closed walk and not a path.
5. **Keep.** All three steps are in `aristas.csv`, it starts and ends at bruno, it has positive length and it doesn't repeat other nodes.
6. **Keep.** It's the theorem of the class: the shortest walk from u to z is a path, and it isn't longer than any other walk from u to z, including the given one.
7. **Correct.** The sequence backwards needs, at each step, the reciprocal edge: it's a walk only if each of those edges is also in the graph, and nothing guarantees that. In the domain, bruno, ventas, pc-01 is a path and pc-01, ventas, bruno isn't a walk, because `pc-01,ventas` is missing. And ana, ventas is a path from ana to ventas, and from ventas to ana there's none: no edge reaches ana. Correct version: a path from u to z doesn't guarantee a path from z to u; the same sequence backwards is one only if all the reciprocal edges are there.
8. **Keep.** `pc-02,diego,sesion_de` and `diego,admins-dominio,miembro_de` are in the file, in that order; three different nodes and two edges.

Notice what separates 4 from 5: both are about cycles, but 4 forgets that the cycle comes back to its first node. 3 and 8 are about how long a sequence is, like 2: they count edges and are right, and 2 counts nodes. 7 looks like the symmetry of an undirected graph, where each edge can be traveled both ways; in a directed graph, the direction is part of the data.

> **Source.** Our own application of the definitions in Mathematics for Computer Science, §9.2, which is only linked, to the fictional notes.
