---
original: 7c240ceb33bd
---
# A search that remembers

In the previous block you built by hand, row by row, the set of nodes reachable from soporte. This block writes that work as a procedure that can be followed without thinking: depth-first search. Part of the trace is yours to complete.

## The procedure

The search keeps two things: which nodes are already **marked** and, for each marked node, its **parent**, the node from whose list it was discovered. At the start nothing is marked, and the source has no parent.

```text
buscar(v):
    mark v
    for each edge v → w, in the order of the rows of aristas.csv:
        if w isn't marked:
            padre(w) ← v
            buscar(w)
```

`buscar` (search) and `padre` (parent) keep the names of the program in the practice. To search from u, you call `buscar(u)`. When it finishes, the marked nodes are exactly the ones reachable from u, u among them.

Three decisions are fixed, so that everyone does the same trace:

- **A node is marked on entering**, before going through its list of edges.
- **Before following an edge, you check whether the target is marked.** If it is, the edge is skipped.
- **The edges leaving a node are looked at in the order of the rows** of `aristas.csv`. With another order, the trace changes; the set of marked nodes doesn't.

When `buscar(v)` finishes going through its list, it goes back to the node that called it, which continues with its next edge. That going back is what makes the search first get as far as possible along one branch and then try the others.

## A trace to complete

Fictional case, on the files from Logic 11. The search from ana starts like this:

1. `buscar(ana)`: marks ana. Its only edge is ana → ventas; ventas isn't marked: padre(ventas) = ana.
2. `buscar(ventas)`: marks ventas. ventas → pc-01: padre(pc-01) = ventas.
3. `buscar(pc-01)`: marks pc-01. Its first edge is pc-01 → bruno: padre(bruno) = pc-01.
4. `buscar(bruno)`: marks bruno. Its first edge, bruno → ventas, leads to a **marked** node: it's skipped. The second, bruno → soporte: padre(soporte) = bruno.
5. `buscar(soporte)`: marks soporte. Its first edge is soporte → pc-02…

**Follow the four steps in the file.** Before completing, underline in your copy of `aristas.csv` the rows that each of steps 1 to 4 uses and write the step number next to them. Step 4 uses two: the row for the edge that's skipped and the one for the edge that's followed. After each step, also write down the calls that are left open waiting to go back, from first to last: after step 2 they're `buscar(ana)` and `buscar(ventas)`. That list tells you who to go back to when a node runs out of edges.

**To complete.** Continue yourself from step 5, with your copy of `aristas.csv`, until `buscar(ana)` finishes. Write down in a table, in order, each node that gets marked and its parent. When a node has no more edges, go back to the one that called it and continue with that one's next edge. Also write down each edge that's skipped, like bruno → ventas. Count how many nodes ended up marked.

Then answer on your sheet: in step 4, what would have happened if the search didn't check whether ventas was marked? Write the five calls that would follow.

## The path the parents give

With the table of parents you can build a path from the source to any marked node: you start at that node, go up to its parent, then to the parent's parent, and so on until you reach the source, which has no parent. Reversed, that list is a path: each consecutive pair is an edge, because the parent discovered the child from its own list, and no node repeats, because each parent was marked before its child.

Save your table before the check.

> **Sources.** The procedure is adapted from the second version of DFS in Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), Chapter 6, introduction, which checks whether the target is marked before following it and records the parent, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: the pseudocode is translated, with the names of the program, without the preprocessing and postprocessing subroutines, with the order of the edges fixed by the file; the trace and the case are our own. The same array of parents is in Wikipedia contributors, [Búsqueda en profundidad](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_en_profundidad&oldid=167680009) (in Spanish), section “Pseudocódigo,” [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The domain is fictional.
