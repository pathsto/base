---
original: 6f0d2faa5843
---
# Reference solution

Compare with what you wrote. If one of your proofs says the same thing in other words or in another order, that's fine; what has to be there is each reason. The domain counts were checked with `verificar.py` and, separately, with our own program that computes the reachable nodes another way, adding targets until no new one appears.

## Erickson's proofs

1. The lemma brings together two statements: that every reachable vertex is marked and that only reachable ones are marked, which in the class comes from the parents. It also says that the parent edges form a tree. Termination isn't in the lemma. Erickson deals with it before and after: right after the generic algorithm he says it marks each vertex at most once, and in “Analysis” he counts how many times each line runs.
2. Erickson's induction is on the distance: he assumes the statement for vertices at a smaller distance and proves it for v. He needs the shortest path so that the vertex before v, u, is at a smaller distance than v and the hypothesis applies to it. In the proof in the third block, that role is played by the well-ordering principle: the vertex before doesn't need to be closer to the source, only at an earlier position in the walk, and since w is the first unmarked one, the one before it is marked. That's why any walk works.
3. “Must later take (u, v) out of the bag” uses termination: if the loop didn't end, the pair could stay in the bag forever. It's the same use as step 4 in the third block, where v's call has to have gone through its whole list.
4. “The parent of v must be marked before v is marked” is step (ii) of the second block. Erickson proves that the way up gets to s and then counts: there's one more marked vertex than parent edges, and a connected graph with that count is a tree. The class does it in step (iv): the marking positions go down at each step of the way up, so v can't be on its parent's path.
5. The table from ana, with the stack written from bottom to top:

   | turn | out | what happens | in | stack after |
   |---|---|---|---|---|
   | 1 | (none, ana) | marks ana | (ana, ventas) | (ana, ventas) |
   | 2 | (ana, ventas) | marks ventas, parent ana | (ventas, pc-01) | (ventas, pc-01) |
   | 3 | (ventas, pc-01) | marks pc-01, parent ventas | (pc-01, bruno), (pc-01, eli) | (pc-01, bruno), (pc-01, eli) |
   | 4 | (pc-01, eli) | marks eli, parent pc-01 | — | (pc-01, bruno) |
   | 5 | (pc-01, bruno) | marks bruno, parent pc-01 | (bruno, ventas), (bruno, soporte) | (bruno, ventas), (bruno, soporte) |
   | 6 | (bruno, soporte) | marks soporte, parent bruno | (soporte, pc-02), (soporte, srv-archivos) | (bruno, ventas), (soporte, pc-02), (soporte, srv-archivos) |
   | 7 | (soporte, srv-archivos) | marks srv-archivos, parent soporte | (srv-archivos, carla) | (bruno, ventas), (soporte, pc-02), (srv-archivos, carla) |
   | 8 | (srv-archivos, carla) | marks carla, parent srv-archivos | (carla, soporte), (carla, pc-01) | (bruno, ventas), (soporte, pc-02), (carla, soporte), (carla, pc-01) |
   | 9 | (carla, pc-01) | discarded | — | (bruno, ventas), (soporte, pc-02), (carla, soporte) |
   | 10 | (carla, soporte) | discarded | — | (bruno, ventas), (soporte, pc-02) |
   | 11 | (soporte, pc-02) | marks pc-02, parent soporte | (pc-02, diego) | (bruno, ventas), (pc-02, diego) |
   | 12 | (pc-02, diego) | marks diego, parent pc-02 | (diego, admins-dominio) | (bruno, ventas), (diego, admins-dominio) |
   | 13 | (diego, admins-dominio) | marks admins-dominio, parent diego | (admins-dominio, dc-01) | (bruno, ventas), (admins-dominio, dc-01) |
   | 14 | (admins-dominio, dc-01) | marks dc-01, parent admins-dominio | — | (bruno, ventas) |
   | 15 | (bruno, ventas) | discarded | — | empty |

   15 pairs go in: the source's and one for each of the 14 edges, because each marked node puts in its list once. ventas, pc-01 and soporte go in twice. The parent gets fixed with the first pair that comes out: ventas with (ana, ventas), pc-01 with (ventas, pc-01) and soporte with (bruno, soporte); the repeated pairs come out later and are discarded. The marking order is ana, ventas, pc-01, eli, bruno, soporte, srv-archivos, carla, pc-02, diego, admins-dominio, dc-01, different from the recursive one, but the 11 parents match. On another graph they might not match; what the proofs guarantee is that in both versions the parents give paths and the same nodes get marked.
6. With Epprich and Goodstein's version, a node is marked before it goes in and only goes in if it wasn't marked: each node goes in at most once. There are at most n removals and each scans a finite list. The parents still hold: w's parent is the node v being processed, which was marked before w, and v → w is an edge in its list. In the third block, step 4 changes: v being marked no longer means it looked at its list. You have to add that every marked node went into the bag, that the search ends with the bag empty and that, therefore, v came out of the bag and at that moment went through its whole list.

## Reachability in *Algorithms* and well-ordering

1. *Single-source reachability* asks to say whether there's a directed path from s to v and, if there is, to find one. The yes with a path is backed by the parents, second block. The no is backed by the third block: an unmarked node isn't reachable. With only the second block you could give paths for the marked nodes, but you couldn't claim that an unmarked node isn't reachable.
2. It uses *BreadthFirstDirectedPaths*, breadth-first search. It's case B: depth-first search gives a path, not necessarily the shortest.
3. In §4.1 DFS marks the vertices connected to the source in time proportional to the sum of their degrees and retrieves a nontrivial path in time proportional to its length. In the directed graph the first block proves termination and the other two show that exactly the reachable nodes are marked and justify the paths. Logic 14 counts calls plus edges examined. Search work is proportional to 1 plus the sum of out-degrees of reachable nodes, since each call after the first comes from an examined edge. Even an isolated source takes one call. Retrieving a path takes one step per parent link plus the source.
4. The one that guarantees an object in use isn't freed is the third block's: every object reachable from the roots ends up marked, so an unmarked one isn't reachable and nobody can use it. A search that stops searching before going through all the lists can leave reachable objects unmarked, and the collector would free them while they're in use.
5. The set is the one of the positions in the walk whose node is unmarked. It isn't empty because the last position holds z, which was assumed unmarked. Its minimum is w's position, the first unmarked node.

## Checking the certificates on the domain

1. `subir` builds the path; `pasos` checks that each consecutive pair is a row; `len(set(lista)) == len(lista)` checks that no nodes repeat; `afuera` gathers the edges leaving the marked nodes. The condition `len(lista) <= len(nodos)` isn't needed for the class's search, because the proof says the way up gets to the source. It's there for the copies with errors: if an error built parents in a loop, the way up wouldn't end, and with the condition it's cut and the path is rejected for repeating a node.
2. From ana: 12 marked, 11 out of 11 and 0 edges leaving. From diego: 3 marked, 2 out of 2 and 0. From pc-viejo: 1 marked, 0 out of 0 and 0. In total it checks 77 paths, one for each marked node other than its source: the 13 sources mark 90 nodes, the sum from Logic 14, minus the 13 sources. It rejects 0. The 13 lines say that on this graph both certificates hold from each source; they say nothing about another graph. The proofs say they hold on any graph.
3. `camino.py soporte srv-archivos carla pc-01 eli` gives length 4 and «camino» (path); `camino.py carla pc-01 bruno ventas`, length 3 and «camino»; `camino.py bruno soporte pc-02 diego admins-dominio dc-01`, length 5 and «camino».
4. `padre_mal.py` from ana: 12 marked, valid paths: 1 out of 11, edges leaving: 0. The paths check fails and the edges-leaving check doesn't: the change doesn't touch what gets marked. Only ana, ventas passes, because ana → ventas is an edge. Step (i) of the second block breaks: the recorded parent is no longer the node from whose list the child was discovered. Over the 13 sources, 14 out of 77 pass, one for each direct neighbor of the source.
5. `lista_corta.py` from ana: 1 marked, 0 out of 0, 1 edge leaving, ana → ventas. From pc-viejo: 1, 0 out of 0, 0. dc-01, eli and pc-viejo don't show the error, since they have no edges: leaving out the last row of an empty list changes nothing. The paths check always passes, because the paths it gives are valid even if there are fewer of them. Step 4 of the third block fails: a marked node's call no longer goes through its whole list.
6. From ana, with the added row: 12 marked, 11 out of 11 and 0 edges leaving. The parents' path to dc-01 is ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01, of length 8; `camino.py` says «camino». It isn't the shortest: ana, soporte, pc-02, diego, admins-dominio, dc-01 has length 5. No certificate fails, because none promises the shortest.

## A verdict on a search with early stopping

A reference verdict:

- (i) **True conclusion, insufficient reason.** The parents' paths of the new search are valid, but not because they passed 13 runs: the proof in the second block still holds as it is, because the parents are recorded the same way, inside the loop and before marking. Stopping early can leave fewer nodes marked.
- (ii) **True.** Up to the stopping point the search follows a prefix of the finite original run. If it never reaches dc-01, it runs in full. Either way there are at most n calls and each scans at most one finite list. Counting marks alone does not bound that local work. Stopping saves work if edges remain to be examined.

   | Source | Full run (calls, edges) | Early stopping (calls, edges) |
   |---|---|---|
   | ana | 12, 14 | 9, 9 |
   | diego | 3, 2 | 3, 2 |
   | eli | 1, 0 | 1, 0 |

- (iii) **False for three of the four nodes.** carla, eli and srv-archivos are reachable from ana: ana, ventas, pc-01, eli and ana, ventas, pc-01, bruno, soporte, srv-archivos, carla are paths. Only pc-viejo isn't reachable. Step 4 of the third block fails: when it stops, soporte's call never gets to look at soporte → srv-archivos and pc-01's call never gets to look at pc-01 → eli. They're edges from a marked node to an unmarked one, the ones the proof said couldn't be left: `verificar.py` would show them as edges leaving. For that report, not reviewing carla would be a serious mistake: carla administers pc-01.
- (iv) **False.** Working on 13 sources isn't a proof, and besides, the runs only looked at the paths, the certificate the variant keeps, and not at the edges leaving, the one it loses.

What the verdict doesn't prove: that the graph describes the domain well. A node reachable in the graph may not be reachable in the network, and a relationship missing from `aristas.csv` can hide a real path.
