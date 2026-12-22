---
original: 069098fd1992
---
# A graph stored in files

For a program to search for paths in the graph, the graph has to be in a file. In the practice you will read the one for the test domain, stored in two text files: `nodos.csv`, with one line per node and its type, and `aristas.csv`, with one line per edge. Each line of `aristas.csv` has three columns: `origen,destino,relacion` (origin, destination, relation). For example, the data about bruno's session is the line `pc-01,bruno,sesion_de`.

There are other ways to store the same graph. An **adjacency list** has, for each node, the list of the destinations of its edges: in the fragment from block 1, ventas has the list [pc-01] and pc-01 has the list [bruno]. The adjacency matrix from block 2 is another one.

Before using an edge file, run it through these four checks.

1. **The direction.** Read the header and say a line out loud with the rule of the arrow: “if I control the origin, I get the destination.” If the sentence is false, the columns are backwards.
2. **The types.** In this domain, each relation goes from certain node types to another: `miembro_de` (member of), from a user or a group to a group; `admin_de` (admin of), from a user or a group to a computer; `sesion_de` (session of), from a computer to a user. A line that doesn't respect the types is reversed or written wrong.
3. **The nodes.** Each name that appears in `aristas.csv` has to be in `nodos.csv`, with its type.
4. **The count.** In your table of degrees, each column has to add up to the number of lines of edges.

## Try it without a model

Our own fictional cases, on the files of the test domain.

**Case A.** A colleague builds the node list by gathering the different names that appear in `aristas.csv`, counts 12 and writes: “`nodos.csv` has 13 lines, so it has a repeated one or a node that doesn't exist.” Is what he did enough to conclude that? What would you do to decide?

**Case B.** Another tool of the same team exports the sessions to a file `sesiones.csv` with the columns `usuario,equipo` (user, computer), in the order in which you say “bruno has an open session on pc-01.” A colleague pastes those lines at the end of `aristas.csv`, under the header `origen,destino,relacion`, and adds `sesion_de` to them. Which edges are left in the graph? Does the sum of the degrees change? Which of the four checks detects it?

On paper, run each case through the checks. Save your answers before the check.

## To take away

- A directed graph is G = (N, E), with E ⊆ N × N: a relation on the nodes. The edge (u, z) and the edge (z, u) are different.
- In an attack graph, the direction of each edge comes from what you get by controlling the origin, not from the order of the words in the data: a session goes from the computer to the user.
- deg⁻(u) counts the edges that arrive at u and deg⁺(u) the ones that leave. Each sum gives |E|, because each edge has one origin and one destination.
- An edge list, an adjacency list and a matrix store the same graph. Before reading one, check which column or which place is the origin.

> **Sources.** The adjacency list is adapted from Wikipedia contributors, [Adjacency list](https://en.wikipedia.org/w/index.php?title=Adjacency_list&oldid=1366823976), introduction, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: only the directed case, and the example is our own. The node types of each relation simplify the section *Edge Schema* of SpecterOps, which also allows a computer as the origin of a membership or an administration: [MemberOf](https://bloodhound.specterops.io/resources/edges/member-of), [AdminTo](https://bloodhound.specterops.io/resources/edges/admin-to) and [HasSession](https://bloodhound.specterops.io/resources/edges/has-session), documentation under the [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) license, which is linked. The file format, the checks and the two cases are our own; the files and their data, fictional.
