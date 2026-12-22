---
original: 23d27304cf7e
---
# Checking an attack path

In the BloodHound documentation, an attack path joins two nodes that have no edge between them: a user is a member of a group, the group controls a domain, and the user reaches the domain through the group. The documentation compares the graph to a map of one-way streets: you can get from one place to another if there's a sequence of streets you can take in their direction. In the practice you're going to check attack paths that others write about the test domain.

Before you accept a sequence of nodes as an attack path, run it through these checks.

1. **Each node exists and each step is an edge, in that direction.** First, that each name is in `nodos.csv`: a misspelled node, or one the inventory doesn't record, invalidates the sequence, even on its own. Then, for each consecutive pair, look for the row `origen,destino` in `aristas.csv`. The first missing step settles it: it isn't a walk.
2. **The ends.** That it starts at the node the report says and ends at the one it says.
3. **No repeated nodes.** If a node appears twice, it's a walk and not a path, and there's a shorter one: remove the detour.
4. **The length.** Count steps, or rows of `aristas.csv` used: the nodes of the sequence minus one.
5. **What it says.** Each edge is a possibility the inventory recorded, not a verified fact. A session edge, for example, says that the credentials may be on the computer, not that they are.

## Try it without a model

Our own fictional cases, on the files of the test domain.

**Case A.** A report says: “Attack path from carla to eli, of length 6: carla, soporte, srv-archivos, carla, pc-01, eli.” Run it through the five checks. What would you write in the report instead?

**Case B.** Another report says: “diego reaches srv-archivos through diego, pc-02, soporte, carla, srv-archivos: all four relationships are in `aristas.csv`.” It's true that all four relationships are there. Is it a walk? What does the sequence say if you read it backwards, from srv-archivos to diego?

On paper, decide each case. Save your answers before the check.

## Takeaways

- A walk follows edges in their direction, one after another; its length is the number of edges, one less than the nodes of the sequence. A path is a walk that doesn't repeat nodes.
- A cycle is a closed walk of positive length with no other repeated nodes. With these definitions, a cycle isn't a path.
- If there's a walk between two different nodes, the shortest one is a path: every detour can be removed.
- A valid attack path shows a chain of possibilities recorded in the inventory; it doesn't prove that the attack works, or that there are no other paths.

> **Sources.** What an attack path is and the picture of one-way streets are our own summary of SpecterOps, [OpenGraph Graph Theory](https://bloodhound.specterops.io/opengraph/developer/graph-theory), section *Basic Attack Graph Vocabulary and Design Theory*; that a recorded session doesn't guarantee the credentials, of [HasSession](https://bloodhound.specterops.io/resources/edges/has-session). It's documentation under the [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) license, which is linked. The checks and the two cases are our own; the files and their data, fictional.
