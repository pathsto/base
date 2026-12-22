---
original: a04e1662621d
---
# What comes in and what goes out

In the previous block, four pieces of inventory data became four edges. This block counts, for each node, how many edges arrive and how many leave, and writes it in a table of zeros and ones. Completing the reason for the count is up to you.

## In-degree and out-degree

The **in-degree** of a node u, written deg⁻(u), is the number of edges that have u as their destination. The **out-degree**, deg⁺(u), is the number of edges that have u as their origin. In the attack graph, deg⁺(u) counts how many things you get directly by controlling u, and deg⁻(u), from how many places you reach u directly.

With the four edges from the previous block, (ana, ventas), (bruno, ventas), (ventas, pc-01) and (pc-01, bruno):

| node | deg⁻ (in) | deg⁺ (out) |
|---|---|---|
| ana | 0 | 1 |
| bruno | 1 | 1 |
| ventas | 2 | 1 |
| pc-01 | 1 | 1 |
| **sum** | **4** | **4** |

A node with in-degree 0 is called a **source**: in this fragment, ana, because no piece of data gives access to ana's account. One with out-degree 0 is called a **sink**; in this fragment there are none.

## The two sums

Both columns add up to 4, and E has 4 edges. It isn't a coincidence. In every finite directed graph:

$$
\sum_{u \in N} \deg^-(u) \;=\; \sum_{u \in N} \deg^+(u) \;=\; |E|
$$

**To complete.** It's up to you to explain why. Take any edge (u, z). To which number in the in column does it add 1? To which one in the out column? Can an edge add to two rows of the same column, or to none? Write it on your sheet and try it with an edge from a node to itself.

## The adjacency matrix

Another way to store a graph is a table with one row and one column per node. In the cell in row u and column z goes a 1 if (u, z) ∈ E, and a 0 if not. It is the **adjacency matrix**. With the order ana, bruno, ventas, pc-01:

$$
\begin{array}{c|cccc}
 & \text{ana} & \text{bruno} & \text{ventas} & \text{pc-01} \\ \hline
\text{ana} & 0 & 0 & 1 & 0 \\
\text{bruno} & 0 & 0 & 1 & 0 \\
\text{ventas} & 0 & 0 & 0 & 1 \\
\text{pc-01} & 0 & 1 & 0 & 0
\end{array}
$$

The row of ventas has a single 1, in the column of pc-01: it is the edge (ventas, pc-01). Add up each row and each column and look for those numbers in the table of degrees. Careful: some texts use the opposite convention, with the origin in the column. Before reading a matrix, check which one it uses.

Save your answers. In the video segment that follows, look at which convention the video uses.

> **Sources.** Adapted from Wikipedia contributors, [Directed graph](https://en.wikipedia.org/w/index.php?title=Directed_graph&oldid=1351816889), section *Indegree and outdegree* (the degrees, sources, sinks and the sum formula), and [Adjacency matrix](https://en.wikipedia.org/w/index.php?title=Adjacency_matrix&oldid=1384538875), section *Directed graphs* (the two conventions), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: a different order, the graphs and the tables are our own and the reason for the sum is left to complete. The same degrees and the same formula are in Mathematics for Computer Science, Definition 9.1.1 and Lemma 9.1.2, and the matrix in §9.3, which are only linked.
