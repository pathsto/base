---
original: 8221e8370866
---
# What to keep from the notes

1. **Keep.** buscar is called only for an unmarked node and marks it right away: one call per reachable node. From ana, 12.
2. **Keep.** Each call goes through its node's whole list: from ana, 14 edges are looked at, and 3 of them, bruno → ventas, carla → soporte and carla → pc-01, lead to a marked node and are skipped after being looked at.
3. **Keep.** Each of the 12 calls reads its full row, because the matrix doesn't say where the 1s are.
4. **Correct.** The search doesn't know in advance which columns matter: it reads the whole row of each node it marks. From diego that's 3 rows of 13 cells: 39. The correct version: with a matrix, the search looks at n cells per reachable node, even if the row is all zeros, like dc-01's.
5. **Keep.** With the marks kept, each node is marked once and each list is gone through once. With `nodos.csv` reversed, `costo.py --todo` starts at four nodes instead of two and again gives 13 calls and 14 edges.
6. **Correct.** The separate searches start from scratch each time and look at the same lists again: they add up to 90 calls and 98 edges. The correct version: the 13 separate searches look at 98 edges, and they answer a different question from the sweep, where each node gets to.
7. **Correct.** O(n + m) is an upper bound, not the count for each case. From dc-01 the search makes 1 call and looks at 0 edges; from ana, 12 and 14. The correct version: with lists, the search from u makes at most n calls and looks at at most m edges; the exact count depends on what can be reached from u.
8. **Keep.** n calls, one per node, and n − 1 edges, one per node except the last. 2n − 1 ≤ 2n for every n ≥ 1.

Notice what separates 3 from 4: both count rows of the matrix, but 4 assumes the search knows which columns to read. 5 and 6 count the same lists: 5 with the marks kept, 6 starting from scratch. 1 and 2 are both right. 7 is a mistake with no pair: it takes the bound O(n + m) as if it were the count for each source; 8, on the other hand, first gives the exact count and then its bound.

> **Source.** Our own application of the analysis in Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, §5.5 and §5.6, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), to the fictional notes.
