---
original: 5ad8542737e5
---
# Back to your first prediction

## Walks and paths in Mathematics for Computer Science

1. Formally, the book writes a walk as a sequence that alternates nodes and edges, starts and ends with a node, and in which each edge goes from the node before it to the next one. It says the sequence of nodes is enough, or the sequence of edges, because either one determines the walk; it admits the formal definition is redundant, and chooses it because it makes it easy to count how many times each node and each edge appears.
2. With the edges (a, b), (a, d), (b, c), (b, d), (c, b) and (d, c):
   - a, d, c: path of length 2.
   - a, b, c, b, c: walk of length 4 that isn't a path; it repeats b and c.
   - b, c, b, d, c, b: closed walk of length 5 that isn't a cycle; besides the first node, it repeats b in the middle and c.
   - c, b, d, c: cycle of length 3.
   - a, d, c, a: none of those; (c, a) isn't an edge, because a doesn't receive any.

   The book's list has an example of each kind: a path of length 2, a walk of length 4, a closed walk of length 5, cycles of length 3 and length 2, and a sequence that isn't a walk because it follows an edge backwards.
3. The book chooses the shortest walk in the first sentence of the proof and uses the Well Ordering Principle: every nonempty set of natural numbers has a minimum. It calls the three stretches e, f and g, with f, the detour, of positive length, and writes them merged at the repeated node. Removing f leaves e merged with g, which is shorter, and that contradicts the chosen walk being the minimum.
4. The distance from a to c is 2, through a, b, c or through a, d, c; there's no edge (a, c). From c to a there's no path at all, because no edge reaches a: the distance isn't defined, and some texts say it's infinite. In a directed graph, the distance from u to z and from z to u can be different, and one can exist without the other.
5. **Problem 9.7 (a).** One example of our own: the nodes u, b and z, with the edges (u, b), (b, u), (b, z) and (z, b). The closed walk u, b, z, b, u goes through u and z. The only cycles are u, b, u and b, z, b: a cycle through u and z would have to go through b twice, since b is the only node joining them, and a cycle doesn't repeat nodes except the first. The book doesn't publish solutions: there was nothing to compare with, and the example was checked by listing all the cycles of the three-node graph.

## The words in two languages

1. The table:

   | idea | this class | Spanish Wikipedia | English Wikipedia |
   |---|---|---|---|
   | follows edges | walk | *camino* | *walk* |
   | also doesn't repeat edges | (no name of its own) | *recorrido* | *trail* |
   | also doesn't repeat nodes | path | *camino simple* | *path* |

   The English Wikipedia notes that some authors call any walk a *path* and one that doesn't repeat nodes a *simple path*. The Spanish Wikipedia also lets a *camino simple* start and end at the same node, so for it a cycle is a *camino simple*; with the definitions of this class, a cycle isn't a path.
2. With the Spanish Wikipedia: bruno, ventas, pc-01, bruno, soporte is a *camino* and a *recorrido*, because it doesn't repeat edges, but not a *camino simple*, because bruno appears in the middle. bruno, ventas, pc-01, bruno, ventas, pc-01, eli is only a *camino*: it repeats the edges from bruno to ventas and from ventas to pc-01. ana, ventas, pc-01, eli is a *camino simple*. With the words of this class, the first two are walks that aren't paths and the third is a path.
3. They're not right. In the Spanish Wikipedia, *camino* is what's called a walk here, and a walk that repeats nodes also goes from u to z: u and z are connected. With the words of this class: “u and z are connected if there's a walk from u to z; and if there's a walk, there's also a path, by removing the detours.”

## Paths in the graph of the domain

1. The program's outputs:
   - Case A: all five steps are edges, “largo: 5” and “recorrido que no es camino; se repite: carla.” The report said length 6.
   - Case B: all four steps say “NO es arista” and at the end “no es un recorrido.”
   - pc-viejo: “largo: 0” and “camino.” A node alone is a path of length 0.
   - bruno, ventas, pc-01, bruno: “largo: 3” and “recorrido que no es camino; se repite: bruno.” It's a cycle, but the program doesn't know about cycles: it only checks for repeats.
2. ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01, with the rows `ana,ventas,miembro_de`, `ventas,pc-01,admin_de`, `pc-01,bruno,sesion_de`, `bruno,soporte,miembro_de`, `soporte,pc-02,admin_de`, `pc-02,diego,sesion_de`, `diego,admins-dominio,miembro_de` and `admins-dominio,dc-01,admin_de`. The program says “largo: 8” and “camino.” It's the only path from ana to dc-01: dc-01 is only reached from admins-dominio, admins-dominio from diego, diego from pc-02, pc-02 from soporte, and from ana to soporte you have to go through bruno, as in check 1.
3. There are three cycles: bruno, ventas, pc-01, bruno (length 3); soporte, srv-archivos, carla, soporte (length 3); and bruno, soporte, srv-archivos, carla, pc-01, bruno (length 5). For a node to be on a cycle it has to have an edge coming in and one going out. That leaves out ana, eli, dc-01 and pc-viejo. pc-02, diego and admins-dominio can't be on one either: from pc-02 you go to diego, from there to admins-dominio and from there to dc-01, without coming back. Six nodes remain, with eight edges among them. A cycle that doesn't go through bruno can't use pc-01 or ventas, because from pc-01 you can only continue to bruno or eli; without them only soporte, srv-archivos, carla is left. The ones through bruno leave by ventas, which gives the first, or by soporte, which reaches carla and from there comes back to bruno through pc-01, the third; from carla to soporte a cycle closes without bruno, which is already counted.
4. bruno, ventas, pc-01, eli (length 3) and bruno, soporte, srv-archivos, carla, pc-01, eli (length 5). The distance from bruno to eli is 3: there's no path of length 1 or 2, because from bruno you reach ventas and soporte in one step, and pc-01, pc-02 and srv-archivos in two. From eli to bruno there's no path at all: no edge leaves eli.
5. For example, ana, ventas, pc-01, bruno, ventas, pc-01, bruno, ventas, pc-01, eli, of length 9, with “se repite: bruno, pc-01, ventas.” Removing the first detour ventas, pc-01, bruno, ventas leaves ana, ventas, pc-01, bruno, ventas, pc-01, eli, of length 6; removing the next one leaves ana, ventas, pc-01, eli, of length 3, and the program says “camino.” It's the shortest, and also the only path from ana to eli: from ana only the edge to ventas leaves, from ventas only the one to pc-01, and from there leaves the one to eli; any other walk from ana to eli goes through pc-01 again.
6. There can't be a path of length 13: a path of length 13 would have 14 different nodes, and the graph has 13. No path in this graph goes beyond length 12. A walk of length 13 can exist: it can repeat nodes, and the cycles add length without limit. For example, ana, ventas, pc-01, then three times around bruno, ventas, pc-01, and finally bruno, soporte: 2 + 9 + 2 = 13.
7. `python3 camino.py pc-07` says “pc-07: NO está en nodos.csv” and “no es un recorrido”: even though the sequence has no steps, the program doesn't accept a node the inventory doesn't record. `python3 camino.py dc-01 dc-01` says “NO es arista” and “no es un recorrido”: there's no loop on dc-01. `python3 camino.py ana ventas pc-01 bruno` says “largo: 3” and “camino.” The program does check 1, that each node is in `nodos.csv` and each step in `aristas.csv`, check 3, the repeats, and check 4, the length. It doesn't do check 2: it doesn't know from which node to which node the report says the path goes, and it would accept that sequence as a path from ana to dc-01. Nor does it do check 5, what each edge says. One way to add the ends: pass the report's source and target before the sequence and compare them with the first and the last node.

## A verdict on the report of paths

- **(i) There is a path, but the length is wrong.** All eight steps are in `aristas.csv`, with no repeats: the program says “camino” and “largo: 8.” The report counted the nine nodes.
- **(ii) The path is valid and the conclusion doesn't follow.** bruno,ventas; ventas,pc-01; pc-01,eli are edges. But the last one is a session, which says that eli's credentials may be on pc-01, not that they are; and the inventory is from the moment it was taken. The path says the attack is possible according to the inventory, not that it works.
- **(iii) The cycle exists and the conclusion doesn't follow.** All five steps are in `aristas.csv`. But a path doesn't repeat nodes: in this graph it has at most 12 edges, and there are finitely many paths. What has no end are the walks, which can go around; a search that doesn't return to a node it already went through only builds paths and ends. How to build that search is the next class.
- **(iv) The conclusion is true and the reason doesn't support it.** No edge leaves dc-01, so there's no walk of positive length starting at dc-01: it doesn't reach ana, or any other node. But one sequence failing doesn't prove there isn't another. The sequence tried is the path from ana to dc-01 written backwards: all its steps fail, and read the other way it says the opposite of what the report wanted to prove.

**What the checks don't prove.** That a sequence is a path in the graph doesn't prove the attack works, because each edge is a recorded possibility; that the program accepts a sequence doesn't prove its nodes exist; and that a sequence fails doesn't prove there's no path between those nodes.

**If everything matched.** There's no walk from pc-02 to carla: from pc-02 only the edge to diego leaves, from diego only the one to admins-dominio, from admins-dominio only the one to dc-01, and none leaves dc-01. All the edges leaving each reached node were checked, and none leads to carla.

> **Sources.** The answers in the first block refer to Mathematics for Computer Science, §9.2, which is only linked; its solutions aren't copied, and the classification of the book's list is described without reproducing it. Those in the second, to Wikipedia contributors, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172) (in Spanish) and [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That a session doesn't guarantee the credentials comes from SpecterOps, [HasSession](https://bloodhound.specterops.io/resources/edges/has-session), documentation under the Apache 2.0 license, which is linked. The rest are our own fictional cases; the outputs are those of camino.py on the files from Logic 11, and the cycles, paths and distances were also checked with a program that goes through all the paths of the graph.
