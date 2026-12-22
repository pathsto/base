---
original: bb470ef6b198
---
# How far you can get

In the video, the reachability problem asks which nodes can be reached from a source by following directed edges, and the red node, which isn't the source and has all its edges pointing outward, can't be reached. This block defines reaching with the words of Logic 12 and shows how a yes is justified and how a no is justified.

## Reaching

A node z is **reachable** from u if there's a walk from u to z. By the theorem of Logic 12, if u and z are different, that's the same as saying there's a path from u to z: the shortest walk is one. And every node is reachable from itself, through the path of length 0. That's why, in this class, **the list of nodes reachable from u includes u**.

Erickson's book, which the practice uses, also includes the source. Not all texts make it clear: before comparing a count with that of another source, check whether it counts the source.

## How a yes is justified

To claim that z is reachable from u, it's enough to show a path from u to z, with each step in `aristas.csv`. It's a short proof and anyone can check it with `camino.py`.

## How a no is justified

To claim that z is **not** reachable from u, a sequence that fails doesn't work: in Logic 12 you saw there could be another one. What works is a set of nodes R with two properties:

1. u is in R;
2. **no edge leaves R**: every edge that starts at a node of R ends at a node of R.

Then no walk from u leaves R: it starts inside, and each step follows an edge, which ends inside. If z isn't in R, z isn't reachable from u.

## Two worked cases

Fictional case, on the files from Logic 11.

**From diego.** One edge leaves diego, to admins-dominio; one leaves admins-dominio, to dc-01; and none leaves dc-01. The set R = {diego, admins-dominio, dc-01} contains diego and no edge leaves it. From diego those 3 nodes are reachable, counting diego. That's why diego doesn't get to srv-archivos, and the proof isn't having tried sequences, but that R has no way out.

**From soporte.** R is built one step at a time: you start with soporte and, while some edge leaves R, you add its target.

| added | through the edges |
|---|---|
| soporte | (the source) |
| pc-02, srv-archivos | soporte → pc-02, soporte → srv-archivos |
| diego, carla | pc-02 → diego, srv-archivos → carla |
| admins-dominio, pc-01 | diego → admins-dominio, carla → pc-01 |
| dc-01, bruno, eli | admins-dominio → dc-01, pc-01 → bruno, pc-01 → eli |
| ventas | bruno → ventas |

The edge carla → soporte, the one for bruno → soporte and the one for ventas → pc-01 lead to nodes that are already there, and nothing leaves dc-01 or eli. Now no edge leaves R: from soporte **11 nodes** are reachable. ana isn't reached, because no edge comes into her, nor is pc-viejo, which has none. And since carla → soporte is in the file, you come back to soporte by soporte, srv-archivos, carla, soporte.

Notice what each row does: it looks at every edge leaving what's already there. The set is finished when that adds nothing. Since each row adds at least one node and there are 13, there can't be more than 13 rows.

**Follow the table in the file.** Before the check, with your copy of `aristas.csv`, put a tick on each row whose edge starts at a node of R, and write next to it in which row of the table its end node came in, or “already there.” Then look at the rows left without a tick: which node does each one start at, and which does it end at? Write why none of them is an edge that leaves R.

> **Sources.** The definition of a reachable node in a directed graph, with a walk and, therefore, a path, is adapted from Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.2, and that the set of reachable nodes includes the source, from the same book, [Chapter 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), introduction, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, with the words of Logic 12. The set with no way out and the two cases are our own. The same idea of reaching, as a sequence of adjacent vertices, is in Wikipedia contributors, [Reachability](https://en.wikipedia.org/w/index.php?title=Reachability&oldid=1388564505), introduction, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The domain, its names and its data are fictional.
