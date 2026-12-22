---
original: c46c2bce2735
---
# Would you sign these notes? (20 min)

**Allowed help:** none. Read the fictional notes on directed graphs. They contain **three wrong claims**. Before reviewing, mark which ones you would sign. For each one you reject, give a graph, a node or a line from the domain files that refutes it and write a correction. Also defend the ones you keep, with an example or a reason from the class.

A classmate prepared these notes to study. They're about finite directed graphs and the test domain graph from the practice.

## Study notes

1. In a directed graph, (u, z) and (z, u) are different edges: one can be there without the other.
2. A directed graph with n nodes has at most n(n − 1) edges, even if loops are allowed.
3. The sum of the in-degrees of all the nodes is equal to the number of edges, because each edge has a single destination.
4. In the adjacency matrix, with the row as the origin and the column as the destination, the sum of a node's row is its in-degree.
5. A node with out-degree 0 is an isolated node, like pc-viejo: in the graph it isn't connected to anything.
6. A loop (u, u) adds 1 to the in-degree of u and 1 to its out-degree.
7. The adjacency matrix of the test domain has 13 · 13 = 169 cells, and 14 of them have a 1, one per line of aristas.csv.
8. “bruno has an open session on pc-01” is stored as (pc-01, bruno), because whoever controls pc-01 can take bruno's credentials.

> **Source.** Our own application of Wikipedia contributors, [Grafo dirigido](https://es.wikipedia.org/w/index.php?title=Grafo_dirigido&oldid=161341339) (in Spanish), section “Propiedades,” and [Directed graph](https://en.wikipedia.org/w/index.php?title=Directed_graph&oldid=1351816889), section *Indegree and outdegree*, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), to some fictional notes. The direction of the session edge follows SpecterOps, [HasSession](https://bloodhound.specterops.io/resources/edges/has-session), documentation under the Apache 2.0 license that is linked.
