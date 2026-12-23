---
original: 465604a6fc56
---
**Allowed help:** no help on the first attempt of each block, with paper, these instructions and the files from Logic 11 to Logic 13. When closing each block, documentation: the sections of Erickson, of Mathematics for Computer Science and of Wikipedia indicated, and the Python documentation for the program of the third block. Before opening the solution or running a program, write down what you expect to see.

# Counting the search's work

Before counting an edge, look up its row in `aristas.csv`. Keep your attempts even if you correct them.

## Lists and matrix in Erickson's book (35 min)

Open [Chapter 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) of the book *Algorithms* by Jeff Erickson, licensed CC BY 4.0, and [Chapter 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf). Use the PDFs in the `book/` folder: the same author's lecture notes have another license.

1. In §5.4, “Adjacency Lists,” in which list does Erickson store each edge of a directed graph? Write down the length of the list of each node in the domain and add them up. Which number from Logic 11 do you get?
2. In “Adjacency Matrices,” find the sentence about how much space the matrix takes “regardless of how many edges the graph actually has.” Build the domain's matrix by hand, with the rows and columns in the order of `nodos.csv` and the source in the row. How many cells have a 1 and how many a 0? Which rows have only zeros? Which columns?
3. In Table 5.1, find the rows “List v's (out-)neighbors” and “Space.” For lists, Erickson writes 1 + deg(v), not just deg(v). What does that 1 count? Use the case of dc-01 in the search from ana.
4. In §5.5, “Analysis,” Erickson says how many times the loop marked (†) runs and how much the search costs if the graph is in a matrix. Which of the class's counts does loop (†) correspond to? Erickson writes a bound with V², and in reading 2 from ana it came to 12 · 13. Why don't they match, and why don't they contradict each other?
5. In §5.6, “Disconnected Graphs,” there's *WFSAll*, and in Figure 6.2 of Chapter 6, *DFSAll*. What does Erickson say about how many times it marks each node and puts each edge in the bag? Read the paragraph after Figure 6.2 about how many “components” it can find in a directed graph. In the domain, going through `nodos.csv` in order, at which nodes does a search start? And if you went through it from the bottom up?

**To pick up again**, save the matrix and your answers. When you come back, explain without looking why the search from ana looks at 156 cells with a matrix and 14 edges with lists.

## Big O notation in Mathematics for Computer Science and in Wikipedia (25 min)

Open *Mathematics for Computer Science*, by Lehman, Leighton and Meyer, in the [revision of May 18, 2015](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), §13.7, p. 528. It's licensed CC BY-NC-SA 3.0: it's read in the PDF and not copied.

1. In §13.7.2, Definition 13.7.9 gives O with a constant c and a threshold x₀. What role does each one play? In Proposition 13.7.10, which c and which x₀ do they choose? In your own words, show with explicit c and n₀ that the count with lists from node 1 of the chain, 2n − 1, is O(n), and that the count with lists from node 1 of the all-to-all graph, n + n(n − 1), is O(n²).
2. Show that n² isn't O(n): for any c and any n₀ someone proposes, find an n ≥ n₀ with n² > c · n.
3. In §13.7.4, “Constant Confusion,” read False Theorem 13.7.14 and its bogus proof. Where is the mistake? Relate it to the reasoning the video leaves open, a loop of n rounds times the cost of what's inside, and to the separate searches in the chain, which add up to n(n + 1)/2 calls.
4. Open Wikipedia contributors, [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064), in Spanish, section «Ejemplos» (Examples). Check with x = 3 and with x = 4 the threshold it gives for x + 10 ≤ x². Then show that x + 10 is also O(x), with a c and an x₀ of your choice. What does that say about an O bound that is true but not tight?

**To pick up again**, save your answer to item 3. When you come back, say without looking what c and n₀ have to satisfy.

## Counting on the domain and on two test graphs (59 min)

Work in the folder where you saved `nodos.csv` and `aristas.csv`. If you don't have them, copy them again from the practice of Logic 11.

Save this program as `costo.py` (cost) in that folder. It runs the search from reading 1 with lists and the one from reading 2 with a matrix, and counts calls, edges looked at and cells looked at. With `--todo` (all) it runs the full sweep from reading 3. With `--cadena n` (chain) or `--completo n` (all-to-all) it uses, instead of the files, the chain or the all-to-all graph with n nodes.

```python
import csv
import sys

sys.setrecursionlimit(5000)
args = sys.argv[1:]
if args[:1] == ["--cadena"] or args[:1] == ["--completo"]:
    n = int(args[1])
    nodos = [str(k) for k in range(1, n + 1)]
    if args[0] == "--cadena":
        aristas = [(str(k), str(k + 1)) for k in range(1, n)]
    else:
        aristas = [(u, z) for u in nodos for z in nodos if u != z]
    args = args[2:]
else:
    with open("nodos.csv", encoding="utf-8") as archivo:
        nodos = [fila["id"] for fila in csv.DictReader(archivo)]
    with open("aristas.csv", encoding="utf-8") as archivo:
        aristas = [(fila["origen"], fila["destino"]) for fila in csv.DictReader(archivo)]

salen = {v: [] for v in nodos}
matriz = {u: {z: 0 for z in nodos} for u in nodos}
for u, z in aristas:
    salen[u].append(z)
    matriz[u][z] = 1

cuenta = {"llamadas": 0, "aristas": 0, "casillas": 0}
con_l, con_m = set(), set()

def buscar_listas(v):
    con_l.add(v)
    cuenta["llamadas"] += 1
    for w in salen[v]:
        cuenta["aristas"] += 1
        if w not in con_l:
            buscar_listas(w)

def buscar_matriz(v):
    con_m.add(v)
    for w in nodos:
        cuenta["casillas"] += 1
        if matriz[v][w] == 1 and w not in con_m:
            buscar_matriz(w)

if args == ["--todo"]:
    empiezan = []
    for v in nodos:
        if v not in con_l:
            empiezan.append(v)
            buscar_listas(v)
        if v not in con_m:
            buscar_matriz(v)
    print("barrido total: el bucle revisa", len(nodos), "nodos y empieza en", ", ".join(empiezan))
elif len(args) == 1 and args[0] in salen:
    buscar_listas(args[0])
    buscar_matriz(args[0])
    print("búsqueda desde", args[0])
else:
    sys.exit("Uso: python3 costo.py ana, o --todo, o --cadena 10 1, o --completo 10 1")
print("con listas: llamadas", cuenta["llamadas"], "· aristas miradas", cuenta["aristas"])
print("con matriz: llamadas", len(con_m), "· casillas miradas", cuenta["casillas"])
```

It's used like this: `python3 costo.py ana`, `python3 costo.py --todo` or `python3 costo.py --cadena 100 1`. The output stays in Spanish: «búsqueda desde» (search from), «barrido total: el bucle revisa … nodos y empieza en» (full sweep: the loop checks … nodes and starts at), «con listas» (with lists), «con matriz» (with a matrix), «llamadas» (calls), «aristas miradas» (edges looked at) and «casillas miradas» (cells looked at). The sets `con_l` and `con_m` are the marked nodes of each search. Python limits how many calls can be open at the same time, as you saw with `sin_marcas.py`: the `setrecursionlimit` line raises that limit for the chain of 1000 nodes, which opens 1000. Python is free. If you can't install it, do each count by hand, check against the solution and write down that you didn't run the program.

1. **From ana.** Before running it, write the four numbers you expect. Run it and compare with the tables of readings 1 and 2.
2. **Four sources.** Without running it, write the counts from soporte, from diego, from dc-01 and from pc-viejo, with lists and with a matrix. Then run it and explain each difference.
3. **The full sweep.** Predict at which nodes it starts and the four counts of `python3 costo.py --todo`. Run it. Then make a copy of the folder, keep the header of `nodos.csv` and put the 13 rows in reverse order. Predict again, run it in the copy and decide what changed and what didn't.
4. **A repeated row.** In another copy, add at the end of `aristas.csv` the row `soporte,pc-02,admin_de`, which is already there. Predict the counts from ana with lists and with a matrix, run it and explain why one changes and the other doesn't.
5. **Thirteen separate searches.** Run the program from each of the 13 nodes and add up the calls, the edges looked at and the cells. Compare with the full sweep of item 3. Which question does each one answer?
6. **Two test graphs.** Make a table with n = 10, 100 and 1000 for three searches: the chain from node 1, the chain from node n and the all-to-all graph from node 1, each with lists and with a matrix. First fill in the table with your predictions; then run, for example, `python3 costo.py --cadena 1000 1000` and `python3 costo.py --completo 100 1`, and mark each difference.
7. **A chart by hand.** With n = 5, 10, 15 and 20, plot on paper the edges looked at with lists from node 1 in the chain and in the all-to-all graph, and the cells with a matrix. Write each count as O of something, with c and n₀.

**To pick up again**, save the program, the tables and the graph. When you come back, say without looking why the domain's full sweep makes 13 calls and not 13 per search.

## A verdict on the cost report (45 min)

A fictional case. A team measured the work of the search on the graph of the test domain and wrote this report.

- (i) “From dc-01 the search finished instantly: 1 call and 0 edges. That proves the search is linear.”
- (ii) “To know where each of the 13 nodes gets to, we ran the full sweep: 13 calls and 14 edges. With that we already have the reachable nodes of each node.”
- (iii) “From ana, with a matrix it looked at 156 cells and with lists 14 edges. Therefore, the search with a matrix is about 11 times slower than with lists in any graph.”
- (iv) “The full sweep runs 13 rounds and in each one there can be a search that looks at the 14 edges. So the sweep looks at 13 · 14 = 182 edges and is quadratic.”
- (v) “With `time` we measured 0.02 seconds from ana on our computer. A real domain of 13,000 nodes has a thousand times more nodes, so it will take 20 seconds.”

Write a verdict. For each claim, decide whether the conclusion is true and whether the reason it gives supports it, with rows of `aristas.csv` and outputs of `costo.py` in view. Close with what your counts don't show about time and about the domain.

**To pick up again**, save the verdict and the predictions of the four blocks. Copy your results into the practice submission. After comparing with the solution, mark the first difference and redo that reasoning. If everything matches, in a copy of `costo.py` add to the chain the edge from node n to node 1, predict the counts of `--cadena 100 100` and check them.

> **Sources for the four blocks.** The first refers to Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/), 1st edition, June 2019, [Chapter 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, Table 5.1, §5.5 and §5.6, and [Chapter 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), Figure 6.2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The second, to Eric Lehman, F. Thomson Leighton and Albert R. Meyer, [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), revision of May 18, 2015, §13.7.2 and §13.7.4, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), which is only linked: its definitions, propositions and proofs aren't copied; and to Wikipedia contributors, [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064) (in Spanish), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The domain, the files, the test graphs, the program and the report are our own and fictional.
