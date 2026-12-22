---
original: 9f7a11aa5066
---
# Why no reachable node gets away

The statement that makes the search useful is still missing: if a node didn't end up marked, it isn't reachable. In Logic 13 you justified it case by case, with a set with no way out. This block proves it for any graph, and then you decide the cases at the end without help.

## The statement and how to tackle it

**Statement.** If z is reachable from u, when `buscar(u)` finishes, z is marked.

The proof is by contradiction: you assume the opposite and arrive at something impossible. The opposite of “every reachable node ends up marked” is, as in Logic 03, “**there is** a reachable node that doesn't end up marked”.

## The proof

Suppose there is a node z reachable from u that, when the search finishes, isn't marked.

1. Since z is reachable, there is a walk from u to z: a list of nodes that starts at u, ends at z and in which each consecutive pair is an edge.
2. The first node of the list, u, is marked, and the last one, z, isn't. So there are positions in the list with an unmarked node, and among them there is **a first one**. This is the well-ordering principle: if some natural number has a property, there is a first one that has it. Call w the node at that position.
3. w isn't at the first position, because u is there, and u is marked. Call v the node right before w in the list. Since w is at the first unmarked position, v is marked, and v → w is an edge.
4. Since v is marked, `buscar(v)` was called. The search finished, by the first block, so that call went through its whole list, and the edge v → w is in it.
5. When it looked at it, either w was already marked, or it wasn't and `buscar(w)` marked it. In both cases w ended up marked, and marks aren't erased: when the search finishes, w is marked.

Step 5 contradicts step 2, where w was unmarked when the search finished. So there is no such z: every reachable node ends up marked.

Two details. The walk doesn't have to be a path: even if it repeats nodes, the first unmarked position still exists. And step 4 uses termination: if the search were cut short before going through all the lists, the proof wouldn't hold.

## The three together

With the previous block, the marked nodes are **exactly** the reachable ones: every marked node is reachable, by the parents, and every reachable node ends up marked, by this proof. The set with no way out from Logic 13 is the same argument: if a reachable node were left outside, the walk to it would leave the set of marked nodes along an edge v → w.

**Follow the case in the file.** Fictional case, on the files from Logic 11. From soporte, 11 nodes are marked and ana and pc-viejo are left out. In your copy of `aristas.csv`, cross out the rows whose source is ana or pc-viejo and, in the rest, look at the target. Is there any row with the source marked and the target unmarked? It would be an edge v → w like the one in step 3, and the proof says it can't exist.

## Decide without a model

Our own fictional cases.

**Case A.** In §5.5, Erickson stores (parent, node) pairs in a bag. Use a stack as the bag. Pop a pair and discard it if the node is marked. Otherwise mark the node, record its parent and push one pair per outgoing edge. In this directed graph each edge contributes once from its marked tail. The book’s undirected analysis counts each edge once per endpoint. From ana there are 15 pushes for 12 marks. What do you count to prove termination?

**Case B.** Imagine appending `ana,soporte,miembro_de` to `aristas.csv`. Does avoiding repeated nodes guarantee that the parents give a shortest path from ana to soporte?

On paper, decide each case. Save your answers before the check.

## Takeaways

- The search terminates because each call marks a new node and marks aren't erased: at most n calls, each with a finite list. Without marks, one reachable cycle is enough for it not to terminate.
- The parents give a path: each parent → child is an edge and each parent was marked before its child. It's proved by strong induction on the marking order.
- Every reachable node ends up marked: otherwise, the first unmarked node of a walk would have a marked node before it whose call would have seen it.
- The proofs promise a path, not the shortest one. A variant of the search forces you to review each proof, not to run more cases.

> **Sources.** Case A follows Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, the algorithm with pairs and “Analysis”, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); changes: translation and the domain. In the same section, Erickson proves that every reachable node ends up marked by induction on the distance; the proof by contradiction with the first unmarked node is our own and is compared with his in the practice. The well-ordering principle is adapted from Wikipedia contributors, [Principio de buena ordenación](https://es.wikipedia.org/w/index.php?title=Principio_de_buena_ordenaci%C3%B3n&oldid=154065808) (in Spanish), introduction and “Enunciado”, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The cases and the domain are our own and fictional.
