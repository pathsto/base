---
original: a7ca2debf1e4
---
# Go back to your first prediction

## Directed graphs in Mathematics for Computer Science

1. The book calls the origin the *tail* and the destination the *head*, and writes ⟨u→z⟩ for the edge that goes from u to z; it also represents it with the ordered pair (u, z).
2. The edges of Figure 9.1 are (a, b), (a, d), (b, c), (b, d), (c, b) and (d, c). With the row as the origin and the order a, b, c, d, the matrix is

   $$
   \begin{array}{c|cccc}
    & a & b & c & d \\ \hline
   a & 0 & 1 & 0 & 1 \\
   b & 0 & 0 & 1 & 1 \\
   c & 0 & 1 & 0 & 0 \\
   d & 0 & 0 & 1 & 0
   \end{array}
   $$

   It matches A_H in §9.3, which uses the same convention. If you got the transpose, with the rows swapped with the columns, you used the column as the origin.
3. In-degrees: a 0, b 2, c 2, d 2. Out-degrees: a 2, b 2, c 1, d 1. Both sums give 6, the edges in the figure, as Lemma 9.1.2 says.
4. deg⁺(1) = 12, because 1 divides all twelve numbers, itself included. deg⁻(12) = 6: the divisors of 12 between 1 and 12 are 1, 2, 3, 4, 6 and 12. deg⁻(7) = 2: only 1 and 7 divide 7. There are 12 loops, because every number divides itself; the book says so when it introduces loops in §9.2.
5. **Problem 9.1.** The statement P(m) is proved by induction on m: “every finite directed graph with m edges has a sum of in-degrees equal to m.” Base case: with m = 0, all the in-degrees are 0 and the sum is 0. Step: let G be a graph with k + 1 edges, and let (u, z) be one of them. Removing it leaves a graph G′ with the same nodes and k edges; by the hypothesis P(k), applied to G′, the sum of its in-degrees is k. Putting (u, z) back adds 1 to the in-degree of z and doesn't change any other, so in G the sum is k + 1. The hypothesis is used on G′, and that is why it has to hold for every graph with k edges, not for one in particular. The book doesn't publish solutions: there was nothing to compare against, and the step was checked with Figure 9.1, removing (c, b) and putting it back.

## Relations with arrows in Levin

1. A relation on A is a subset of A × A: both places of the pair take values from the same set. A relation between A and B is a subset of A × B. A directed graph is a relation on the set of nodes.
2. The pairs are (1, 1), (2, 1), (2, 2), (3, 1), (3, 3), (4, 1), (4, 2), (4, 4), (5, 1), (5, 5), (6, 1), (6, 2), (6, 3) and (6, 6): 14 in total. The book has the same list.
3. deg⁺(6) = 4, because 6 is a multiple of 1, 2, 3 and 6; deg⁻(1) = 6, because all of them are multiples of 1. In Figure 9.5, restricted to 1 to 6, the arrows go the other way: there is one from 2 to 6 because 2 divides 6, and in “is a multiple of” the arrow goes from 6 to 2. When all the arrows are reversed, the in-degree of each node becomes its out-degree and the other way round, and the matrix swaps rows for columns.
4. Levin says it isn't a graph because there are elements related to themselves and because the order matters: in his book, a graph has edges that are sets of two vertices, without order and without loops. He then talks about a directed multigraph. Mathematics for Computer Science defines the directed graph with ordered pairs and allows loops. They don't contradict each other: they use different words for different things. Before using a result from a book, check which definition it uses.

## The test domain graph

1. There are 5 users, 3 groups and 5 computers: 13 nodes. There are 14 lines of edges. All 14 pass the direction and type checks.
2. The drawing has the directed cycles soporte → srv-archivos → carla → soporte and bruno → ventas → pc-01 → bruno, and pc-viejo on its own, without any arrow.
3. The table of degrees:

   | node | deg⁻ | deg⁺ | | node | deg⁻ | deg⁺ |
   |---|---|---|---|---|---|---|
   | ana | 0 | 1 | | soporte | 2 | 2 |
   | bruno | 1 | 2 | | admins-dominio | 1 | 1 |
   | carla | 1 | 2 | | pc-01 | 2 | 2 |
   | diego | 1 | 1 | | pc-02 | 1 | 1 |
   | eli | 1 | 0 | | srv-archivos | 1 | 1 |
   | ventas | 2 | 1 | | dc-01 | 1 | 0 |
   | | | | | pc-viejo | 0 | 0 |

   Both columns add up to 14.
4. Sources: ana and pc-viejo. Sinks: eli, dc-01 and pc-viejo. Isolated: pc-viejo. That ana is a source says that no piece of inventory data gives access to her account from another node, not that her account can't be stolen. That eli and dc-01 are sinks says that the inventory records nothing you get from them, not that they have no privileges. pc-viejo has no recorded edge: the graph doesn't say why.
5. The adjacency list: ana: [ventas]; bruno: [ventas, soporte]; carla: [soporte, pc-01]; diego: [admins-dominio]; eli: []; ventas: [pc-01]; soporte: [pc-02, srv-archivos]; admins-dominio: [dc-01]; pc-01: [bruno, eli]; pc-02: [diego]; srv-archivos: [carla]; dc-01: []; pc-viejo: [].
6. With the order bruno, carla, eli, ventas, soporte, pc-01:

   $$
   \begin{array}{c|cccccc}
    & \text{bruno} & \text{carla} & \text{eli} & \text{ventas} & \text{soporte} & \text{pc-01} \\ \hline
   \text{bruno} & 0 & 0 & 0 & 1 & 1 & 0 \\
   \text{carla} & 0 & 0 & 0 & 0 & 1 & 1 \\
   \text{eli} & 0 & 0 & 0 & 0 & 0 & 0 \\
   \text{ventas} & 0 & 0 & 0 & 0 & 0 & 1 \\
   \text{soporte} & 0 & 0 & 0 & 0 & 0 & 0 \\
   \text{pc-01} & 1 & 0 & 1 & 0 & 0 & 0
   \end{array}
   $$

   It has 7 ones. In this six-node graph, carla has in-degree 0 and soporte out-degree 0, although in the whole domain they are neither a source nor a sink: the edges they are missing go to nodes that were left out.
7. The program prints, among others, `pc-01           entran 2  salen 2`, `eli             entran 1  salen 0` and `pc-viejo        entran 0  salen 0`, and at the end `suma de entradas: 14   suma de salidas: 14`. If your table doesn't match, look first for a line read backwards: it changes two rows at once.

## A verdict on the team's report

- **(i) False.** In `aristas.csv` 12 different names appear and the domain has 13 nodes: pc-viejo has no edges and is only in `nodos.csv`. The edge list can't show an isolated node.
- **(ii) The conclusion is true for these files, but the reason doesn't support it.** Checked line by line, there are no repeated lines and all of them pass the type check. But the count couldn't detect it: each line adds 1 to an in-degree and 1 to an out-degree, whether it is repeated, reversed or right. With one more line, `bruno,pc-01,sesion_de`, both sums would give 15, the same as the lines.
- **(iii) The first part is true and the conclusion doesn't follow.** No line has ana as its destination. But in-degree 0 only says that the inventory records no way to reach ana's account from another node; it doesn't measure whether it is easy to steal, for example with a deceptive email. And edges leave ana: whoever steals it gets the privileges of ventas and, with them, pc-01.
- **(iv) The first part is true and the conclusion is false.** In this graph no edge leaves eli. But removing her from the files deletes the line `pc-01,eli,sesion_de`: 13 edges are left and pc-01 goes from out-degree 2 to 1. The graph loses a piece of data about the domain: eli's credentials can stay on pc-01, which matters if someone asks how to reach eli.

**A check for reversed lines.** For each line, look up in `nodos.csv` the type of the origin and of the destination and check that the relation allows them. `pc-01,bruno,sesion_de` passes: it goes from a computer to a user. `bruno,pc-01,sesion_de` doesn't pass: the origin is a user.

**What the checks don't prove.** The type check doesn't detect a reversed line when both directions respect the types, such as a membership between two groups, nor a repeated line, which is detected by looking for identical lines. No check on the files proves that the inventory is complete, or that a session really leaves credentials on the computer.

**If everything matched.** A repeated line leaves both sums equal to the lines and passes the type check. Comparing the number of lines with the number of distinct lines detects it.

> **Sources.** The answers in the first block refer to Mathematics for Computer Science, Chapter 9, and those in the second to Levin, §2.6, which are only linked; their solutions aren't copied. The list of pairs in Example 2.6.5 was computed by hand and compared with the book's. The rest are our own fictional cases; the table of degrees was checked with the program grados.py.
