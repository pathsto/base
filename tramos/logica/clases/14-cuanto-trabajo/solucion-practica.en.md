---
original: 0a52c03b1d51
---
# Go back to your first prediction

## Lists and matrix in Erickson's book

1. In a directed graph, each edge u → v is stored only once, in the list of its source u. In the domain, the lists have these lengths: ana 1, bruno 2, carla 2, diego 1, eli 0, ventas 1, soporte 2, admins-dominio 1, pc-01 2, pc-02 1, srv-archivos 1, dc-01 0 and pc-viejo 0. They add up to 14: it's the sum of the out-degrees from Logic 11, equal to the number of rows in `aristas.csv`.
2. Erickson says the matrix takes space proportional to V², “regardless of how many edges the graph actually has.” The domain's matrix, with the nodes numbered in the order of `nodos.csv` and the source in the row:

   | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 1 ana | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 2 bruno | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 3 carla | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
   | 4 diego | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
   | 5 eli | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 6 ventas | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
   | 7 soporte | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
   | 8 admins-dominio | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
   | 9 pc-01 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 10 pc-02 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 11 srv-archivos | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 12 dc-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 13 pc-viejo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

   It has 14 ones and 155 zeros. The rows of eli, dc-01 and pc-viejo are all zeros, because their out-degree is 0. The columns of ana and pc-viejo too, because nobody points to them.
3. To list the edges leaving v, the table gives Θ(1 + deg(v)) with lists and Θ(V) with a matrix; for space, Θ(V + E) and Θ(V²). Θ (theta) is like O, but it also bounds from below: Mathematics for Computer Science defines it in §13.7.3. The 1 counts the work of opening the list even if it's empty: in the search from ana, dc-01 costs one call and 0 edges, not nothing. In the class's counts, that 1 is the call, and the sum of 1 + deg(v) over the 12 reached nodes is 12 + 14 = 26.
4. Loop (†) runs exactly once per marked node: it's the count of calls. With a matrix, Erickson gives O(V² + ET). V² is a bound for the worst case, when the V nodes are marked and each one reads its row of V cells. From ana 12 are marked, so 12 rows are read: 12 · 13 = 156 ≤ 13² = 169. They don't contradict each other: the bound holds for every source and the count is the one for one source. In an undirected graph, Erickson counts each edge twice, once in the list of each endpoint; here the graph is directed and each edge is a single entry, in its source's list.
5. *WFSAll* marks each node once and puts each edge in the bag once, so it costs O(V + ET). *DFSAll* is the same idea with depth-first search. After Figure 6.2, Erickson says that in a directed graph the wrapper can find between 1 and V “components,” depending on the structure of the graph and the order in which it goes through the nodes. In the domain, in the order of `nodos.csv`, it starts at ana, which marks 12, and at pc-viejo. From the bottom up it starts at pc-viejo, at dc-01, at srv-archivos, which marks 10, and at ana: four searches instead of two, with the same total cost.

## Big O notation in Mathematics for Computer Science and in Wikipedia

1. c is a constant factor you're allowed to ignore; x₀ marks from where the inequality has to hold, to allow exceptions for small values. In Proposition 13.7.10 they choose c = 100 and x₀ = 1. For the chain: 2n − 1 ≤ 2n for every n ≥ 1, so 2n − 1 = O(n) with c = 2 and n₀ = 1. For the all-to-all graph: n + n(n − 1) = n², and n² ≤ 1 · n², so it's O(n²) with c = 1 and n₀ = 1.
2. If someone proposes c and n₀, take n equal to the larger of n₀ and the first integer greater than c. Then n ≥ n₀ and n > c, and multiplying by n, n² > c · n. No constant works.
3. The bogus proof treats each i as a constant and adds O(1) n times. But i isn't constant: it goes from 1 to n and depends on n. Besides, O(1) isn't a number that can be added. The video leaves the same risk open: a loop of n rounds times “some other number” only gives n times a constant if what's inside is bounded by a fixed constant. In the separate searches of the chain, the search from node k makes n − k + 1 calls, which depends on n, and the sum is n(n + 1)/2, which isn't O(n): for any c, as soon as n > 2c − 1 it goes above c · n. In the full sweep there's no multiplying either: the counts of each search are added, and since the marks are kept, they come to n calls and m edges.
4. With x = 3, x + 10 = 13 and x² = 9: it doesn't hold. With x = 4, 14 ≤ 16: it holds. The threshold 3.7016 is between the two. Also, x + 10 ≤ 11x for every x ≥ 1, so x + 10 = O(x) with c = 11 and x₀ = 1; c = 2 and x₀ = 10 also work. That x + 10 is O(x²) is true but says less: O gives an upper bound, and a bigger bound is still a bound.

## Counting on the domain and on two test graphs

1. From ana: with lists, 12 calls and 14 edges looked at; with a matrix, 12 calls and 156 cells. They match the tables of the readings.
2. From soporte, 11 and 13 with lists, 11 and 143 with a matrix. From diego, 3 and 2, 3 and 39. From dc-01, 1 and 0, 1 and 13. From pc-viejo, 1 and 0, 1 and 13. The calls are the same with both structures; what changes is what each call looks at. If you predicted 0 calls from dc-01, you forgot the source's call.
3. `python3 costo.py --todo` prints «el bucle revisa 13 nodos y empieza en ana, pc-viejo» (the loop checks 13 nodes and starts at ana, pc-viejo), 13 calls and 14 edges with lists, 13 calls and 169 cells with a matrix. With `nodos.csv` reversed it starts at pc-viejo, dc-01, srv-archivos and ana; the four counts don't change. What changes is where each search starts; the total doesn't, because each node is marked once and each list or row is read once, in any order.
4. With the repeated row, from ana: with lists, 12 calls and 15 edges; with a matrix, 12 and 156. soporte's list stores pc-02 twice and the search looks at both; the cell in soporte's row and pc-02's column already had a 1, and putting another 1 doesn't add cells.
5. The 13 separate searches add up to 90 calls, 98 edges and 1170 cells: 12 + 11 + 11 + 3 + 1 + 11 + 11 + 2 + 11 + 4 + 11 + 1 + 1 = 90, in the order of `nodos.csv`, and 13 · 90 = 1170. The full sweep costs 13, 14 and 169. The sweep goes through each node once and is useful, for example, to count at how many nodes a search starts; the separate searches say where each one gets to.
6. The table:

   | n | chain from 1, lists | chain from 1, matrix | chain from n, lists | chain from n, matrix | all-to-all from 1, lists | all-to-all from 1, matrix |
   |---|---|---|---|---|---|---|
   | 10 | 10 and 9 | 10 and 100 | 1 and 0 | 1 and 10 | 10 and 90 | 10 and 100 |
   | 100 | 100 and 99 | 100 and 10,000 | 1 and 0 | 1 and 100 | 100 and 9900 | 100 and 10,000 |
   | 1000 | 1000 and 999 | 1000 and 1,000,000 | 1 and 0 | 1 and 1000 | 1000 and 999,000 | 1000 and 1,000,000 |

   Each cell gives calls and then edges or cells. In the chain from node 1, the matrix looks at n² cells and the lists at n − 1 edges: with n ≥ 2, the ratio is n²/(n − 1) (with n = 1 there are no edges), about 101 times with n = 100 (10,000/99 ≈ 101.01) and about 1001 with n = 1000 (1,000,000/999 ≈ 1001.001), that is, roughly n times as many cells as edges. From node n there's no ratio: the lists look at no edge and the matrix reads n cells. In the all-to-all graph from node 1, almost the same: n² cells against n(n − 1) edges, because each row of the matrix has n − 1 ones.
7. With n = 5, 10, 15 and 20: in the chain, with lists, 4, 9, 14 and 19 edges, a straight line; in the all-to-all graph, with lists, 20, 90, 210 and 380; with a matrix, in both graphs, 25, 100, 225 and 400. n − 1 = O(n) with c = 1 and n₀ = 1; n(n − 1) = O(n²) and n² = O(n²), with c = 1 and n₀ = 1.

## A verdict on the cost report

- (i) **The reason doesn't support the conclusion.** A case that finishes fast doesn't say how the count grows: from dc-01 only dc-01 can be reached. From ana, the same search looks at the 14 edges. What can be claimed, with Erickson's analysis and not with a run, is that with lists the search makes at most n calls and looks at at most m edges, O(n + m). With a matrix it isn't linear in n + m: the full sweep reads n · n cells.
- (ii) **False conclusion.** The full sweep keeps the marks, so it doesn't say where each node gets to: in the given order of `nodos.csv`, bruno is never the source of a search, and the 12 nodes marked from ana include ana, which bruno doesn't reach. With bruno first in `nodos.csv` it would be a source, but another node would be left without its own. With the method of starting a search from each source, that's 13 separate searches: 90 calls and 98 edges. It's a sufficient strategy, not the only possible one.
- (iii) **False conclusion.** The ratio depends on the graph. In the chain of 100 nodes, the matrix looks at 10,000 cells and the lists at 99 edges; in the all-to-all graph of 100 nodes, 10,000 and 9900. Besides, counting isn't measuring: a cell and a list entry can take different times.
- (iv) **False conclusion.** 182 is an upper bound, but the sweep looks at 14 edges: each list is gone through only once because the marks are kept between one search and the next. With lists, the sweep is O(n + m), and in the domain it costs 13 calls and 14 edges: “quadratic” doesn't follow from multiplying. Multiplying rounds by the worst search is the mistake the video leaves open.
- (v) **The reason doesn't support the conclusion.** A measured time holds for that computer, and it includes starting Python and reading the files, which aren't the search. Multiplying by a thousand assumes the work grows in proportion to n and that the real domain has the same shape; but the count with lists also depends on the edges, and with a matrix, in the worst case, it would grow like n², because from a source it reads n cells per reached node. To estimate you need a count as a function of n and m, not a measurement.

**What the counts don't show.** They count steps on the inventory's graph, not seconds on a computer. If the inventory changes, for example with more edges per node, the count changes even if the number of nodes is the same.

**If everything matched.** With the edge from node 100 to 1, from node 100 the 100 nodes can be reached: with lists, 100 calls and 100 edges looked at; with a matrix, 100 and 10,000. A single edge changed the count from that source from 1 and 0 to 100 and 100.
