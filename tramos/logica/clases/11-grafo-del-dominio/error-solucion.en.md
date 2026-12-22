---
original: ac67f80462cb
---
# What to keep from the notes

1. **Keep.** Edges are ordered pairs. In the domain, (bruno, ventas) is there and (ventas, bruno) isn't: being a member of ventas gives its privileges, and having the privileges of ventas doesn't give bruno's account.
2. **Correct.** With loops, each of the n nodes can have an edge to each of the n nodes, itself included: there are n · n possible ordered pairs. With n = 2 and the nodes 0 and 1, the edges (0, 0), (0, 1), (1, 0) and (1, 1) are 4, and 2 · (2 − 1) = 2. The correct version: at most n² edges if loops are allowed, and n(n − 1) if not.
3. **Keep.** Each edge adds 1 to the in-degree of its destination and of no other node. In the domain, the in column adds up to 14, the lines of aristas.csv.
4. **Correct.** With the row as the origin, the ones in a node's row are the edges that leave it: the sum of the row is its out-degree. In the matrix in reading 2, the row of ventas has a single 1, for (ventas, pc-01), and two edges arrive at ventas. The correct version: the sum of the row is the out-degree and the sum of the column, the in-degree. With the opposite convention, the other way round.
5. **Correct.** No edge leaves eli, but one arrives: (pc-01, eli). She has out-degree 0 and isn't an isolated node. The correct version: a node with out-degree 0 is a sink; it is isolated if it also has in-degree 0, like pc-viejo.
6. **Keep.** A loop is a single edge whose origin and destination are the same node: it adds 1 to each degree, and the count of the two sums still adds up.
7. **Keep.** One cell for each ordered pair of nodes: 13 · 13 = 169. Since aristas.csv has no repeated lines, each line puts a 1 in a different cell, and there are 14.
8. **Keep.** The session goes from the computer to the user, because the question is what you get by controlling the origin, not in which order the sentence is said.

Notice what separates 5 from 6: both talk about the degrees of a single node, but 5 draws a conclusion about the edges that arrive by looking only at the ones that leave. 3 and 4 add up the same thing in two ways, by columns and by rows: 3 is right because it groups by destination, and 4 confuses what a row groups. 2 looks like a known rule, and it is, but for graphs without loops: before using a bound, check which definition it relies on.

> **Source.** Our own application of Wikipedia contributors, [Grafo dirigido](https://es.wikipedia.org/w/index.php?title=Grafo_dirigido&oldid=161341339) (in Spanish), section “Propiedades,” and [Directed graph](https://en.wikipedia.org/w/index.php?title=Directed_graph&oldid=1351816889), section *Indegree and outdegree*, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), to the fictional notes. The direction of the session edge follows SpecterOps, [HasSession](https://bloodhound.specterops.io/resources/edges/has-session), documentation under the Apache 2.0 license that is linked.
