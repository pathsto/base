---
original: 04b1bfecb187
---
# From a source or the whole graph

So far each search started at a source and looked only at what can be reached from there. Sometimes you need to go through **the whole graph**. In the video, the lecturer does it with a loop over all the nodes and wonders whether the cost multiplies. This block gives the criteria; you decide the cases at the end without help.

## The full sweep

The **full sweep** goes through the nodes in the order of `nodos.csv` and starts a search at each one that isn't marked yet. The marks **aren't erased** between one search and the next:

```text
sweep():
    for each node v, in the order of nodos.csv:
        if v isn't marked:
            buscar(v)
```

In the domain, the first search starts at ana and marks 12 nodes. The loop goes past the others, already marked, and at pc-viejo the second one starts, which marks only pc-viejo.

How much does it cost? The outer loop checks the 13 nodes. Inside, each node is marked only once in the whole sweep, because the marks are kept: that's **13 calls** in total, not 13 per search. And each node's list is gone through once, in its single call: that's **14 edges looked at**, the sum of all the out-degrees. With the matrix, each node reads its row once: 13 · 13 = **169 cells**, the whole matrix.

It's tempting to think “a loop of 13 rounds with a search inside costs 13 searches.” It fails because the searches inside don't start from scratch: they stop at what the earlier ones already marked.

## A full sweep isn't searching from each node

To know **where each one** of the 13 nodes gets to, the sweep isn't enough: in the given order of `nodos.csv`, bruno, for example, is never the source of one of its searches, and each search marks only what the earlier ones left unmarked. One way that does answer it is to start a search from each source, 13 separate searches, erasing the marks before each one. Those 13 searches add up what each source reaches, 12 from ana, 11 from bruno, and so on: 90 calls and 98 edges looked at, against 13 and 14 for the sweep.

## Two test graphs

To see how each count grows you need graphs of different sizes. These two are our own, with nodes 1 to n:

- **The chain**: an edge from each k to k + 1, for k from 1 to n − 1. It has n − 1 edges.
- **All-to-all**: an edge from each node to each of the others. It has n(n − 1) edges.

From node 1 of the chain, with lists, the search makes n calls and looks at n − 1 edges: with n = 100, 100 and 99. With a matrix, n rows of n cells: 10,000. From node n, with lists, it costs 1 call and 0 edges.

## How to say how much it grows

To compare counts that depend on n you use big O notation. A count f(n) is **O(g(n))** if there are a constant c > 0 and a threshold n₀ such that f(n) ≤ c · g(n) for every n ≥ n₀. For example, the count with lists from node 1 of the chain, n + (n − 1) = 2n − 1, is O(n): with c = 2 and n₀ = 1, 2n − 1 ≤ 2n. O(n) is an upper bound, not the exact count.

## Decide without a model

Our own fictional cases.

**Case A.** In the all-to-all graph with n = 100, how many edges does the search with lists look at from node 1? How many cells, with a matrix? Which one is better, and why isn't the answer the same as in the chain?

**Case B.** A classmate says: “In the chain of n nodes, the full sweep runs a loop of n rounds and each search can make up to n calls, so it makes n · n calls.” How many calls does the sweep make? And how many do the n separate searches add up to, one from each node?

On paper, decide each case. Save your answers before the check.

## Takeaways

- With lists, a search from u makes one call per reachable node and looks at the edges leaving them. With a matrix, it looks at n cells per reachable node.
- The full sweep keeps the marks: it costs n calls and m edges in total, with m the number of edges, or n · n cells with a matrix. Searching from each node separately answers another question and can cost much more: in the domain, 90 calls against 13. They only cost the same if no search reaches another node, as in a graph with no edges.
- f(n) = O(g(n)) says that, from some n₀ on, f doesn't go above a constant times g. A case that finishes fast doesn't say how the count grows.

> **Sources.** The full sweep is adapted from the function *WFSAll* in Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.6, “Disconnected Graphs,” and from *DFSAll*, [Chapter 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), Figure 6.2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, the order fixed by `nodos.csv` and the exact counts for the domain. The definition of O, with a constant and a threshold, is adapted from Wikipedia contributors, [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064) (in Spanish), introduction, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), with n instead of x. The same definition is in Mathematics for Computer Science, Definition 13.7.9, which is only linked in the practice. The test graphs, the cases and the domain are our own and fictional.
