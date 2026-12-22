---
original: 8d8c2161fb83
---
# Following the arrows

In the video, a walk follows edges one after another and can repeat vertices; its length counts edges, not vertices. This block uses those two ideas to check, step by step, sequences of nodes in the graph of the test domain.

## The graph from the previous class

A fictional case. It's the graph you saved in `nodos.csv` and `aristas.csv` in Logic 11: 13 nodes and 14 edges, each read as “whoever controls the source gets the target.”

```mermaid
flowchart LR
  accTitle: The graph of the test domain
  accDescr: ana and bruno have arrows to ventas. bruno and carla, to soporte. carla, to pc-01. diego, to admins-dominio. ventas, to pc-01. soporte, to pc-02 and srv-archivos. admins-dominio, to dc-01. pc-01, to bruno and eli. pc-02, to diego. srv-archivos, to carla. pc-viejo has no arrows.
  ana --> ventas
  bruno --> ventas
  bruno --> soporte
  carla --> soporte
  carla --> pc01[pc-01]
  diego --> ad[admins-dominio]
  ventas --> pc01
  soporte --> pc02[pc-02]
  soporte --> srv[srv-archivos]
  ad --> dc01[dc-01]
  pc01 --> bruno
  pc01 --> eli
  pc02 --> diego
  srv --> carla
  viejo[pc-viejo]
```

## Walk, length and path

A **walk** is a sequence of nodes u₀, u₁, …, uₖ in which each consecutive pair is an edge: (u₀, u₁), (u₁, u₂), …, (uₖ₋₁, uₖ) are all in E. It starts at u₀ and ends at uₖ. Its **length** is k, the number of edges it follows, which is one less than the number of nodes in the sequence. A walk can go through the same node several times.

A **path** is a walk that doesn't repeat any node. A single node, with no edges, counts as a path of length 0.

A walk can't follow an arrow backwards: if the file has `pc-01,bruno` and not `bruno,pc-01`, the step from bruno to pc-01 doesn't exist.

**Watch the words.** Not every text uses them the same way. The Spanish Wikipedia calls *camino* what is a walk here, *recorrido* one that doesn't repeat edges and *camino simple* one that doesn't repeat nodes, except perhaps the first and the last, which may be the same. In English, too, some authors call any walk a *path*. In this class, walk and path mean what they mean in Mathematics for Computer Science. Before you use a definition from another text, check which word it uses.

## Three worked sequences

For each step, the question is the same: is the row `origen,destino` (source, target) in `aristas.csv`, in that order?

1. **soporte, pc-02, diego, admins-dominio.** All three steps are there: `soporte,pc-02,admin_de`, `pc-02,diego,sesion_de` and `diego,admins-dominio,miembro_de`. It's a walk of length 3, even though it has four nodes. It doesn't repeat nodes: it's a path. It says that whoever has the privileges of soporte can reach, through pc-02 and diego's credentials, those of admins-dominio.
2. **carla, soporte, srv-archivos, carla, pc-01.** All four steps are there: `carla,soporte`, `soporte,srv-archivos`, `srv-archivos,carla` and `carla,pc-01`. It's a walk of length 4. It goes through carla twice, so it isn't a path.
3. **admins-dominio, diego, pc-02.** The first step isn't there: the file has `diego,admins-dominio`, not the other way around. It isn't a walk, and there's no need to look at the second step. Being a member of a group gives you its privileges; having the group's privileges doesn't give you the member's account.

Notice the order of the checks: first, that each step is an edge in that direction; then, that no node repeats; and the length, by counting steps.

> **Sources.** The definitions of walk, length and path are adapted from Wikipedia contributors, [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), section *Directed walk, directed trail, and directed path*, and [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172) (in Spanish), sections “Definición formal” and “Tipos de trayectorias relacionadas,” [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, the words of Mathematics for Computer Science are used, the path of length 0 comes from that book and the examples are our own. The same definitions are in Mathematics for Computer Science, Definition 9.2.1 and the text after it, and in the MIT OpenCourseWare video, which are only linked. The domain, its names and its data are fictional.
