---
original: e5d9886b9863
---
# What a search counts

In Logic 13, depth-first search answered where you can get to. This class asks something else: how much work it takes to get there. It isn't measured in seconds, which depend on the computer, but by counting the steps it takes. This block fixes what gets counted and counts it in a worked case.

## What gets counted

The search from Logic 13 stores the graph as an **adjacency list**, just like in Logic 11: for each node, the list of the targets of its edges, in the order of the rows of `aristas.csv`. The length of a node's list is its out-degree.

```text
buscar(v):
    mark v
    for each edge v → w, in the order of the rows of aristas.csv:
        if w isn't marked:
            padre(w) ← v
            buscar(w)
```

`buscar` (search) and `padre` (parent) keep the names from Logic 13. Two things are counted:

- **Calls**: how many times `buscar` starts.
- **Edges looked at**: how many times the line “for each edge” takes an edge and asks whether its target is marked. It also counts when the target was already marked and the edge is skipped: looking at it was work.

## Why each edge is looked at only once

`buscar(v)` is called only if v wasn't marked, and the first thing it does is mark it. So each reachable node gets **one call**, and the ones that can't be reached, none. The list of v is gone through once, whole, inside that single call. That's why:

- calls = number of nodes reachable from the source, counting it;
- edges looked at = sum of the out-degrees of the reachable nodes.

The edges leaving nodes that weren't reached are never looked at. The cost of searching from a source depends on **what is reached**, not on the size of the whole graph.

## A worked case: from ana

A fictional case, on the files from Logic 11. From ana, 12 nodes can be reached, all but pc-viejo. This is the list of each one, in the order in which the search marks them:

| order | node | its list | edges looked at |
|---|---|---|---|
| 1 | ana | ventas | 1 |
| 2 | ventas | pc-01 | 1 |
| 3 | pc-01 | bruno, eli | 2 |
| 4 | bruno | ventas, soporte | 2 |
| 5 | soporte | pc-02, srv-archivos | 2 |
| 6 | pc-02 | diego | 1 |
| 7 | diego | admins-dominio | 1 |
| 8 | admins-dominio | dc-01 | 1 |
| 9 | dc-01 | (empty) | 0 |
| 10 | srv-archivos | carla | 1 |
| 11 | carla | soporte, pc-01 | 2 |
| 12 | eli | (empty) | 0 |

That's **12 calls** and **14 edges looked at**. Of the 14, 11 discover a node and 3 are skipped: bruno → ventas, carla → soporte and carla → pc-01. That it comes to exactly 14, the number of rows in `aristas.csv`, happens because the only missing node, pc-viejo, has no edges.

**From diego**, 3 nodes can be reached: diego, admins-dominio and dc-01. Their lists have 1, 1 and 0 edges: that's **3 calls** and **2 edges looked at**. The search from diego doesn't look at any of the other 12 rows of the file.

## What the count doesn't say

The count says how many steps the search takes on this graph, not how long it takes. Two different computers take different times with the same 12 + 14 steps. What you can compare is how the count grows when the graph grows: the last block does that.

**Follow the case in the file.** Before the check, with your copy of `aristas.csv`, write next to each row the order number, in the table above, of the node it starts at. Count how many rows got a number. Then do the same for the search from diego, with another mark: how many rows have that mark, and which nodes do they start at? How many rows of the file have no mark for diego?

> **Sources.** That a node's list is gone through in time proportional to its degree, and that the search goes through the list of each marked node only once, is adapted from Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, “Adjacency Lists,” and §5.5, “Analysis,” [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, exact counts instead of bounds and the case from the domain, which is our own. The pseudocode is the one from Logic 13. The domain, its names and its data are fictional.
