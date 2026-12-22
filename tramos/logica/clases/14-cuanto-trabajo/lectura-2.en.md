---
original: 023a53fdab2e
---
# With a matrix

In the previous block the search read lists. In Logic 11 you saw another way of storing the same graph: the **adjacency matrix**, with a row and a column per node and a 1 in the cell of row u and column z if u → z is an edge. This block counts what changes in the search's work if it reads the matrix. Part of the count is yours to complete.

## The same search, another way of reading

With the matrix, the search is the same, except for the line that goes through the edges of v:

```text
buscar(v):
    mark v
    for each node w, in the order of nodos.csv:
        if cell (v, w) has a 1 and w isn't marked:
            padre(w) ← v
            buscar(w)
```

The matrix doesn't say where the 1s of a row are: to find them you have to **look at the whole row**, cell by cell. Here what gets counted is **cells looked at**: each time the search reads a cell, whether it has a 1 or a 0.

## A case to complete: from ana

A fictional case, on the files from Logic 11. The domain has 13 nodes, so each row has 13 cells. The search calls `buscar` once per reachable node, just like with lists, and in each call it reads that node's row:

- `buscar(ana)` reads ana's row: 13 cells, with a single 1, in ventas's column.
- `buscar(ventas)` reads ventas's row: 13 cells, with a 1, in pc-01's.
- `buscar(dc-01)` reads dc-01's row: 13 cells, all 0. With lists, dc-01 cost one call and no edges; with the matrix, it costs 13 cells, the same as any other node.

From ana, 12 nodes can be reached: that's 12 rows of 13 cells, **12 · 13 = 156 cells looked at**, of which only 14 have a 1. pc-viejo's row isn't looked at, because pc-viejo can't be reached. The whole matrix has 13 · 13 = 169 cells.

**Follow the case in your matrix.** Before completing, find the domain's matrix in your notes from Logic 11, or build it with the 13 rows in the order of `nodos.csv`. Cross out the row of each node reachable from ana and count the 1s in the crossed-out rows. Do they match the 14 edges looked at in the previous block? Then circle the only row left uncrossed.

**To complete.** Do the same count from soporte, which reaches 11 nodes, and from diego, which reaches 3. In a table with three columns, source, calls and cells looked at, write down ana, soporte and diego. Next to it, write the edges looked at with lists, which you already know: 14 from ana, 13 from soporte and 2 from diego. Which count depends on the degree of the reached nodes and which doesn't?

## What the matrix does better

The matrix doesn't always lose. To know whether an edge **u → z** exists, the matrix answers with one cell. With lists you have to go through u's list until you find z or reach the end: to know whether bruno → soporte exists you look at bruno's two edges. And to store the graph, the matrix takes 169 cells, whether there are 14 edges or 150; the lists store one entry per row of `aristas.csv`.

| operation | with lists | with a matrix |
|---|---|---|
| go through the edges leaving v | as many as v's out-degree | n cells, the whole row |
| know whether u → z is an edge | up to u's out-degree | 1 cell |
| store the graph | one entry per node and one per edge | n · n cells |

Here n is the number of nodes. The search does the first operation many times and never the second. Before comparing two counts of work, check which structure each one reads.

Save your table before the check.

> **Sources.** The table is adapted from Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, “Adjacency Matrices” and Table 5.1, and from the cost of the search with a matrix in §5.5, “Analysis,” [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, only three operations, in words instead of notation, and the pseudocode with a matrix is our own, based on the one from Logic 13. The same comparison is in Wikipedia contributors, [Adjacency list](https://en.wikipedia.org/w/index.php?title=Adjacency_list&oldid=1366823976), section *Trade-offs*, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The domain is fictional.
