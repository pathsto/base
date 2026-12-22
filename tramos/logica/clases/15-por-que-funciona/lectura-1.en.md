---
original: 7d4c2d39647b
---
# Why it terminates

In Logic 13 the search answered where you can get to, and in Logic 14 you counted how much work it takes. Both classes took for granted that it works. This class proves it. “It works” is three statements that have to hold for any finite directed graph and any source u:

- **it terminates**, even if the graph has cycles;
- **the parents give paths**: going up from parent to parent from a marked node builds a path from u to that node;
- **no reachable node gets away**: when it finishes, every node reachable from u is marked.

Testing the search on the domain, or on a thousand graphs, isn't enough: each test says what happened in one case. A proof holds for all of them. This block proves the first statement, termination, in a worked case, step by step.

## The search, again

It's the one from Logic 13, unchanged:

```text
buscar(v):
    mark v
    for each edge v → w, in the order of the rows of aristas.csv:
        if w isn't marked:
            padre(w) ← v
            buscar(w)
```

To search from u you call `buscar(u)`, with nothing marked. During the search, **no mark is ever erased**.

## The proof, step by step

**Statement.** In a directed graph with n nodes and m edges, `buscar(u)` terminates, after at most n calls to `buscar` and at most m edges looked at.

**Step 1. Each call marks a node that wasn't marked.** `buscar` is called in two places. One is the start, `buscar(u)`, when nothing is marked. The other is inside the loop, right after checking that w isn't marked. Between that check and the first line of `buscar(w)`, which marks w, only the parent is recorded: nothing can mark w in between.

**Step 2. No node gets two calls.** After w is marked, the mark isn't erased, so the question “isn't w marked?” is false from then on. By step 1, each call takes a different node. Since there are n nodes, there are **at most n calls**.

**Step 3. Each call takes finitely many steps of its own.** Not counting the calls it makes inside, `buscar(v)` goes through v's list once, and that list has as many rows as v's out-degree. Adding over the nodes that got a call, that's **at most m edges looked at**.

**Step 4. Conclusion.** In total the search starts at most n calls and looks at at most m edges. A procedure that takes a finite number of steps terminates. A call that waits for the ones it made inside doesn't get stuck forever: those calls are among the n, and each one takes finitely many steps.

Notice what was **not** used: that the graph has no cycles, the order of the rows or how many nodes are reached. Two things were used: that marks aren't erased and that each list is finite.

## A worked case: the cycles in the domain

Fictional case, on the files from Logic 11. The graph has 13 nodes, 14 edges and three cycles: bruno → ventas → pc-01 → bruno; soporte → srv-archivos → carla → soporte; and carla → pc-01 → bruno → soporte → srv-archivos → carla.

The statement says that, from any source, there are at most 13 calls and 14 edges looked at. From ana there are 12 calls and 14 edges are looked at, as you counted in Logic 14. The bound on calls holds without being exact, because pc-viejo isn't reached; the one on edges comes out exactly, because pc-viejo has no edges.

The cycles get cut where the proof says. In the trace from Logic 13, `buscar(bruno)` looks at bruno → ventas when ventas is already marked: by step 2, there's no other call to ventas, and the loop bruno → ventas → pc-01 → bruno doesn't repeat. The same happens with carla → soporte and with carla → pc-01.

## Without marks

If you change “if w isn't marked” to “always”, step 1 fails: from ana, `buscar(bruno)` calls `buscar(ventas)` again even though ventas is already marked. The calls follow the walk ana, ventas, pc-01, bruno, ventas, pc-01, bruno, … and never end. As you saw in Logic 12, walks have no maximum length when a cycle is reachable.

Without marks, the search from diego does terminate, because no cycle is reached from diego. So, without marks, terminating depends on the graph and the source; with marks, it doesn't.

**Follow the case in the file.** In `aristas.csv`, circle the edges skipped from ana. Choose one and trace the cycle it closes. Which mark prevents a repeat call?

> **Sources.** That the search marks each vertex at most once and goes through the list of each marked vertex only once is adapted from Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, the paragraph after the generic algorithm and “Analysis”, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, a step-by-step proof for the recursive version from Logic 13, the bound with n and m, and the domain case, which is our own. The domain, its names and its data are fictional.
