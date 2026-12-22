---
original: 001f7d4c3c0f
---
# Go back to your first prediction

## The search in Erickson's book

1. In §5.2, a vertex v is reachable from u in a directed graph if and only if the graph has a directed walk from u to v, “and therefore a directed path.” The parenthesis is justified by the theorem of Logic 12: if there's a walk between two different nodes, the shortest one is a path; and if the nodes are the same, the path of length 0. Erickson uses *walk* and *path* like Mathematics for Computer Science and like this class.
2. The first version calls DFS(w) for each edge v → w and checks inside whether w is already marked; the second checks before calling, so it calls DFS only once per node, and it also records parent(w) ← v. The one in reading 2 is the second, without the subroutines before and after visiting. reach(v) is the set of vertices reachable from v, and Erickson makes clear that it includes v: when DFS(v) finishes, with everything unmarked at the start, the marked vertices are exactly reach(v).
3. With a stack:

   | round | comes out | what happens | bag afterwards (the last one, on top) |
   |---|---|---|---|
   | 1 | (none, 1) | marks 1, parent none; puts (1, 2) and (1, 3) | (1, 2), (1, 3) |
   | 2 | (1, 3) | marks 3, parent 1; puts (3, 1) and (3, 4) | (1, 2), (3, 1), (3, 4) |
   | 3 | (3, 4) | marks 4, parent 3; puts nothing | (1, 2), (3, 1) |
   | 4 | (3, 1) | 1 is already marked: discarded | (1, 2) |
   | 5 | (1, 2) | marks 2, parent 1; puts (2, 3) | (2, 3) |
   | 6 | (2, 3) | 3 is already marked: discarded | empty |

   1, 3, 4, 2 are marked. 3 goes in twice, from 1 and from 2. 6 pairs go in: the initial one and one for each of the 5 edges, because each marked node puts in all its edges.
4. The recursive one marks 1, 2, 3, 4: from 1 it first follows 1 → 2; from 2, 2 → 3; from 3 it skips 3 → 1, because 1 is marked, and follows 3 → 4. The order doesn't match the stack's: the stack first takes out the last edge it put in, (1, 3), and the recursive one first follows the first one on the list. The set does match: the four nodes. In this graph, if each node's edges were put on the stack in reverse order, the stack's order would match the recursive one's.
5. With a queue, out come (none, 1), (1, 2), (1, 3), (2, 3), (3, 1) and (3, 4): it marks 1, 2 and 3, discards (2, 3) and (3, 1), and marks 4. The order is 1, 2, 3, 4 and again 6 pairs go in. Compared with the stack, only the order changes: both give padre(2) = 1, padre(3) = 1 and padre(4) = 3. Compared with the recursive one, which marks in the same order 1, 2, 3, 4, one parent changes: the recursive one gives padre(3) = 2. The set doesn't change in any case. Erickson adds that with a queue the tree of parents gives shortest paths from the source.

## The words of *Algorithms* and of Wikipedia

1. *Algorithms* says that w is reachable from v if there's a *directed path* from v to w. In that book, a *directed path* is a sequence that follows edges without repeating edges, and *simple*, one that doesn't repeat nodes either. It's the second row of the table from Logic 12, the one that has no name of its own in this class.
2. No. If there's a walk from u to z, by the theorem of Logic 12 there's a path, and a path doesn't repeat nodes, so it doesn't repeat edges either: it's a *directed path* of *Algorithms*. And a *directed path* is a walk. The three definitions ask for different things, but each one exists if and only if the others exist. The difference shows up if the source is counted: you have to look at what each text does with u and u.
3. It asks, if the answer is yes, to find a path. In the search of reading 2, the parents give that.
4. Without remembering the visited nodes, the search in the example goes around a cycle forever, A, B, D, F, E, A, B, …, and never gets to C or G. That's the correct answer to the decision: with a reachable cycle, a procedure without marks doesn't terminate.

## Traces and a program on the domain

1. The trace from ana:

   | order | gets marked | parent | edges skipped while going through its list |
   |---|---|---|---|
   | 1 | ana | none | |
   | 2 | ventas | ana | |
   | 3 | pc-01 | ventas | |
   | 4 | bruno | pc-01 | bruno → ventas |
   | 5 | soporte | bruno | |
   | 6 | pc-02 | soporte | |
   | 7 | diego | pc-02 | |
   | 8 | admins-dominio | diego | |
   | 9 | dc-01 | admins-dominio | |
   | 10 | srv-archivos | soporte | |
   | 11 | carla | srv-archivos | carla → soporte, carla → pc-01 |
   | 12 | eli | pc-01 | |

   12 nodes get marked and all 14 edges are looked at: 11 discover a node and 3 are skipped. pc-viejo isn't marked. After carla, the search goes back to srv-archivos, to soporte, to bruno and to pc-01, which continues with its second edge, pc-01 → eli.
2. The program writes twelve lines “marco …” in that order, with those parents, and at the end “alcanzables, contando el origen: 12” and “no alcanzables: pc-viejo.”
3. From soporte, 11; not reachable: ana and pc-viejo. From diego, 3. From dc-01, 1. From pc-viejo, 1. If you predicted 10, 2, 0 and 0, you didn't count the source. From dc-01 and from pc-viejo the program writes a single “marco,” the one for the source.
4. dc-01 ← admins-dominio ← diego ← pc-02 ← soporte ← bruno ← pc-01 ← ventas ← ana. Reversed: ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01. `camino.py` says “largo: 8” and “camino.” It's the path from Logic 12.
5. From dc-01 reversed: 11 nodes, in the order dc-01, admins-dominio, diego, pc-02, soporte, bruno, pc-01, carla, srv-archivos, ventas, ana; not reachable: eli and pc-viejo. From ana reversed: 1, only ana, because no edge comes into ana. In the reversed output, the “padre” of a node is the **next** one on a path toward dc-01: padre(ana) = ventas, because the edge is ana → ventas. Going up from ana: ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01, the same path as in step 4, which is the only one from ana to dc-01.
6. From diego, `sin_marcas.py` terminates because no cycle can be reached from diego, and in a finite graph with no reachable cycles every walk comes to an end. It writes the same as `alcanzables.py` because what is reached is a chain, diego, admins-dominio, dc-01, and each node is visited once. In another graph without cycles, if two paths reached the same node, the search without marks would still terminate but would visit that node twice. From ana it writes ana, ventas, pc-01, bruno and then repeats ventas, pc-01, bruno, ventas, pc-01, bruno… hundreds of lines, and ends with `RecursionError: maximum recursion depth exceeded`. Python limits how many calls can be open at once, and each round of the cycle opens three more without closing any. The error isn't an answer: it's Python cutting off a search that wasn't going to end.
7. With a queue, marking when taking out: ana, ventas, pc-01, bruno, eli, soporte, pc-02, srv-archivos, diego, carla, admins-dominio, dc-01. They're the same 12 nodes, in another order. 15 pairs go into the queue: the initial one and one for each of the 14 edges.

## A verdict on the report of reachable nodes

- (i) **The minimum is false and the conclusion doesn't follow.** Counting 2 without the source is a possible convention, if it's stated; with this class's, it's 3. But eli gets to fewer: from eli only eli is reachable, because no edge leaves eli. And which account is the least dangerous isn't decided by this figure: without a risk criterion, the number of reachable nodes doesn't rank danger. For example, diego gets to dc-01 in two steps, `diego,admins-dominio,miembro_de` and `admins-dominio,dc-01,admin_de`.
- (ii) **True conclusion, insufficient reason.** pc-viejo isn't reachable from ana, but a walk that stops at eli doesn't prove it: there could be others. What proves it is the full search from ana, because the 12 marked nodes have no way out and pc-viejo isn't among them, or, more briefly, that no edge ends at pc-viejo.
- (iii) **False conclusion.** That soporte and bruno reach each other doesn't make the relation symmetric: it would have to happen with all pairs. From soporte you get to dc-01, and from dc-01 you get to nothing else; from ana you get to ventas, and nothing comes into ana.
- (iv) **False conclusion.** The graph being finite isn't enough: without marks, a search from ana enters the cycle bruno, ventas, pc-01, bruno and doesn't terminate, like `sin_marcas.py`. Marking costs one piece of data per node, 13 in total.
- (v) **False conclusion, wrong search.** Searching from pc-01 answers where pc-01 gets to, and gives 11 by coincidence. Who gets to pc-01 is searched in the reversed graph: `python3 alcanzables.py pc-01 --invertido` marks 7, pc-01, ventas, ana, bruno, carla, srv-archivos and soporte. diego, for example, is among the 11 reachable from pc-01 and doesn't get to pc-01.

**What the searches don't prove about the domain.** They hold for the graph the inventory built. If a relation is missing, there can be paths that don't show up; and each edge is a recorded possibility, not a verified attack.

**If everything matched.** With the two rows for soporte swapped, the output from ana changes order: after soporte come srv-archivos and carla, and only then pc-02, diego, admins-dominio and dc-01; eli is still last. Each node's parents are the same and the program again counts 12. The trace changes; the set doesn't.
