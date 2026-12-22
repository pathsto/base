---
original: 7bde5a66f453
---
# Which direction to search in

The search in the previous block answers one question: where you get to from a node. A report on attack paths also raises the reverse question, who can get to a node, and the two are easy to mix up. This block gives the criteria; you decide the cases at the end without help.

## Two questions, two directions

- **Where does u get to?** You search from u, following the arrows in their direction. That's what you did from ana.
- **Who gets to z?** You search from z, following the arrows **backwards**: in the reversed graph of Logic 11, where each edge (x, y) becomes (y, x). A walk from x to z in the given graph, read from back to front, is a walk from z to x in the reversed one, and vice versa.

The two lists don't have to look alike. From diego you get to 3 nodes. 9 get to diego: diego and everyone who gets to pc-02, because the only edge that comes into diego leaves pc-02.

**Follow that example in the reversed graph.** With your copy of `aristas.csv`, do the first four calls of the search from diego in the reversed graph. The reversed edges that leave a node are the rows where that node is the **destination**: take their origins in the order of the rows. Write down each node that gets marked, its parent, and the row of the given graph that goes with that parent; diego, the source, has no parent and no row. Notice which way each of those rows points in the file.

## An isolated node

pc-viejo has no edges. From pc-viejo a single node is reachable, pc-viejo, and no search starting at another node marks it. To claim this you don't need to search from the other twelve nodes: the set of all nodes except pc-viejo has no edge leaving toward pc-viejo, because none comes into pc-viejo.

## What the result says and what it doesn't

- **A marked node** has a path from the source, which is built with the parents and can be checked with `camino.py`.
- **An unmarked node isn't reachable.** When the search finishes, it has looked at all the edges of each marked node, and each target ended up marked, because it already was or because it was marked right there. So no edge leaves the marked nodes: they're a set with no way out, like the ones in the first block.
- **About the domain**, the result holds for the graph, not for the network. A node that isn't reachable in the graph may be reachable in the domain, if the inventory didn't record some relation; and a reachable node is reachable in the graph, with edges that, as in Logic 12, are recorded possibilities.

## Decide without a model

Our own fictional cases, on the files of the test domain.

**Case A.** A report says: “To know who can get to dc-01 we ran the search from dc-01. It marked only dc-01: nobody else can get to dc-01.” Which search should have been run? How many nodes get to dc-01, counting it?

**Case B.** Another report says: “The search from bruno didn't mark ana. So from ana you don't get to bruno either.” Is the conclusion true? What does the reasoning mix up?

On paper, decide each case. Save your answers before the check.

## Takeaways

- z is reachable from u if there's a walk, and then a path, from u to z. In this class, u is reachable from u.
- A yes is justified with a path; a no, with a set that contains the source, doesn't contain the target and that no edge leaves. A sequence that fails justifies nothing.
- The search marks each node only once and doesn't follow edges to marked nodes. That's why it terminates even if there are cycles, and the parents it records give a path.
- “Where does u get to?” is searched in the given graph, from u; “who gets to z?”, in the reversed one, from z.

> **Source.** Our own application of the search of Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), Chapter 6, introduction, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), to the reversed graph of Logic 11. The criteria and the two cases are our own; the files and their data, fictional.
