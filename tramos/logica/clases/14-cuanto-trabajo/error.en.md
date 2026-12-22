---
original: 3240ad736cc7
---
# Would you sign these notes? (20 min)

**Allowed help:** no help. Read the fictional notes on the search's work. They contain **three wrong claims**. Before checking, mark which ones you would sign. For each one you reject, present a count, a small graph, a row from the domain's files or an output of `costo.py` that refutes it, and write a correction. Also defend the ones you keep, with an example or a reason from the class.

A classmate prepared these notes to study. They're about the search from Logic 13, which marks each node on entering and doesn't follow edges to marked nodes, on finite directed graphs and on the graph of the test domain.

## Study notes

1. With lists, the search from u calls buscar once for each node reachable from u, counting u.
2. With lists, the search from u looks at all the edges leaving the reachable nodes, also the ones that lead to an already marked node: in total, the sum of their out-degrees.
3. With a matrix, the search from ana looks at 12 rows of 13 cells: 156 cells, even though only 14 have a 1.
4. With a matrix, the search from diego looks at 9 cells: it reaches 3 nodes, and from each row it reads only the columns of those 3.
5. The full sweep of the domain, with the marks kept between searches, makes 13 calls and looks at 14 edges with lists, in any order of nodos.csv.
6. The 13 separate searches, one from each node and erasing the marks before each one, look in total at the same 14 edges as the full sweep.
7. A search with lists costs the same from any source, n calls and m edges, because its cost is O(n + m).
8. In the chain of n nodes, with lists, the search from node 1 makes n calls and looks at n − 1 edges: 2n − 1 = O(n), with c = 2 and n₀ = 1.

> **Source.** Our own application of the analysis of the search in Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, §5.5 and §5.6, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and of the definition of O in Wikipedia contributors, [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064) (in Spanish), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), to some fictional notes on the test domain.
