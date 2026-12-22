---
original: 3ef40decbc17
---
**Allowed help:** no help on the first attempt of each block, with paper, these instructions and the files from Logic 11 and Logic 12. When closing each block, documentation: the sections of Erickson, of *Algorithms* and of Wikipedia indicated, and the Python documentation for the program of the third block. Before opening the solution or running a program, write down what you expect to see.

# Searching the test domain

Before following an edge, look up its row in `aristas.csv`. Keep your attempts even if you correct them.

## The search in Erickson's book (35 min)

Open the book *Algorithms* by Jeff Erickson, licensed CC BY 4.0, in two chapters: [Chapter 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) and [Chapter 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf). Use the PDFs in the `book/` folder: the same author's lecture notes have another license.

1. In §5.2, find the paragraph on directed graphs. How does Erickson define that a vertex is reachable from another? In parentheses he says that if there's a directed walk, there's also a directed path: which result from Logic 12 justifies it?
2. In the introduction to Chapter 6 there are two versions of DFS. How do they differ? Which one is the one in reading 2? What is reach(v) and what does it say about v?
3. In §5.5, the generic search keeps candidates in a “bag” and **marks when taking out** of the bag, not when discovering. Take this graph of our own, with nodes 1 to 4 and edges 1 → 2, 1 → 3, 2 → 3, 3 → 1 and 3 → 4. With the version with parents in §5.5, use a stack as the bag: the last thing that went in comes out first, and each node's edges are put in in the order we wrote them. Start with the pair (none, 1). In a table, write down at each round which pair comes out, whether it's marked or discarded, and what the bag looks like. In what order are the nodes marked? How many times does 3 go into the bag? How many pairs go in in total?
4. Do the same search on the same graph with the recursive search of reading 2, from 1. Does the marking order match the one with the stack? And the set of marked nodes?
5. In §5.6, Erickson says what happens if the bag is a queue: the first thing that went in comes out first. Repeat the search of item 3 with a queue. What changes and what doesn't?

**To pick up again**, save the three tables. When you come back, explain without looking why, in the version of §5.5, a node can go into the bag several times and be marked only once.

## The words of *Algorithms* and of Wikipedia (20 min)

Open *Algorithms*, by Sedgewick and Wayne, at [§4.2](https://algs4.cs.princeton.edu/42digraph/). It doesn't have an open license: it's read on its page and not copied.

1. Find the definition of *reachable*. What word does it use for the sequence that justifies it, and what does that word mean in that book? Use the table of words you built in Logic 12.
2. With the definitions of this class, of Erickson and of *Algorithms*, can a node be reachable for one of the three and not for another? Justify it with the theorem of Logic 12.
3. Find the *Single-source reachability* problem. What does it ask for besides answering yes or no? Which part of the search of reading 2 serves for that?
4. Open, by Wikipedia contributors, [Búsqueda en profundidad](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_en_profundidad&oldid=167680009), in Spanish, section “Ejemplo.” What happens to the search in the example if it doesn't remember the visited nodes? Compare with your answer to the decision in check 2.

**To pick up again**, save your answer to item 2. When you come back, say without looking why the three definitions of reachable agree.

## Traces and a program on the domain (63 min)

Work in the folder where you saved `nodos.csv`, `aristas.csv` and `camino.py`. If you don't have them, copy them again from the practices of Logic 11 and Logic 12.

1. **The full trace.** Finish the trace of reading 2 from ana, in a table with four columns: order, node that gets marked, parent and skipped edges. Count the marked nodes and the edges looked at.

Save this program as `alcanzables.py` in the same folder. It runs the search of reading 2 from the node you give it, in the order of the rows of `aristas.csv`. It writes each node when it marks it, with its parent, and at the end it counts the reachable nodes, with the source, and lists those that aren't. With `--invertido` (reversed), it follows the arrows backwards.

```python
import csv
import sys

with open("nodos.csv", encoding="utf-8") as archivo:
    nodos = [fila["id"] for fila in csv.DictReader(archivo)]
salen = {n: [] for n in nodos}
with open("aristas.csv", encoding="utf-8") as archivo:
    for fila in csv.DictReader(archivo):
        u, z = fila["origen"], fila["destino"]
        if "--invertido" in sys.argv:
            u, z = z, u
        salen[u].append(z)

origen = sys.argv[1] if len(sys.argv) > 1 else ""
if origen not in salen:
    sys.exit("Escribí un nodo de nodos.csv: python3 alcanzables.py ana")

padre = {origen: None}

def buscar(v):
    print("marco", v, "padre:", padre[v])
    for w in salen[v]:
        if w not in padre:
            padre[w] = v
            buscar(w)

buscar(origen)
print("alcanzables, contando el origen:", len(padre))
print("no alcanzables:", ", ".join(n for n in nodos if n not in padre) or "ninguno")
```

It's used like this: `python3 alcanzables.py ana`. The output stays in Spanish: «marco» (I mark), «padre» (parent), «alcanzables, contando el origen» (reachable, counting the source), «no alcanzables» (not reachable) and «ninguno» (none). The dictionary `padre` works as the list of marked nodes: a node is marked if it already has an entry. Python is free. If you can't install it, do each search by hand, check against the solution and write down that you didn't run the program.

2. **Predict and check.** Before running the program from ana, write down which lines you expect, in order. Run it and compare line by line with your trace.
3. **Four sources.** Without running it, write down how many reachable nodes it will count from soporte, from diego, from dc-01 and from pc-viejo. Then run it and explain each difference.
4. **The path of the parents.** With the output from ana, build the path from ana to dc-01 by going up from parent to parent. Run it through `camino.py`. Read the verdict it prints, not the exit code: `camino.py` also exits normally when it rejects a sequence.
5. **Who gets there.** Predict and then run `python3 alcanzables.py dc-01 --invertido` and `python3 alcanzables.py ana --invertido`. In the reversed output, what does “padre” mean? Use it to build a path from ana to dc-01 and compare with the one from step 4.
6. **Without marks.** Make a copy of the program, `sin_marcas.py` (without marks), and change the line `if w not in padre:` to `if True:`. That way the search follows every edge, even if the target is already marked. Before running it, write down what you expect from diego and from ana. Then run `python3 sin_marcas.py diego` and `python3 sin_marcas.py ana`. Explain why it terminates from one source and not from the other, and what the error at the end means.
7. **By hand, with a queue.** Do by hand the search from ana with a queue, as in item 5 of the first block, marking when taking out. Write down the marking order. Does it mark the same nodes as `alcanzables.py`?

**To pick up again**, save the programs, the trace, the list of who gets to dc-01 and the output of steps 6 and 7. When you come back, say without looking why `sin_marcas.py` terminates from diego.

## A verdict on the report of reachable nodes (45 min)

Fictional case. A team reviewed the graph of the test domain and wrote this report.

- (i) “From diego you get to 2 nodes, admins-dominio and dc-01. No user gets to fewer nodes, so diego is the least dangerous account in the domain.”
- (ii) “We tried ana, ventas, pc-01, eli, and no edge leaves eli: the walk stops before getting to pc-viejo. That proves pc-viejo isn't reachable from ana.”
- (iii) “From soporte you get to bruno and from bruno you get to soporte. So, in this graph, reaching is a symmetric relation.”
- (iv) “Our search doesn't mark the nodes, to save memory. Since the graph has only 13 nodes, it terminates anyway.”
- (v) “To know who can get to pc-01, we searched from pc-01 and it marked 11 nodes. Those are the 11 that get to pc-01.”

Write a verdict. For each claim, decide whether the conclusion is true and whether the reason it gives supports it, with rows of `aristas.csv` and outputs of `alcanzables.py` in view. Close with what your searches don't prove about the domain.

**To pick up again**, save the verdict and the predictions of the four blocks. Copy your results into the practice submission. After comparing with the solution, mark the first difference and redo that reasoning. If everything matches, swap, in a copy of `aristas.csv`, the order of the two rows for soporte, run `python3 alcanzables.py ana` and decide what changed in the output and what didn't.

> **Sources for the four blocks.** The first refers to Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/), 1st edition, June 2019, [Chapter 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.2, §5.5 and §5.6, and [Chapter 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), introduction, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the four-node graph is our own. The second, to Robert Sedgewick and Kevin Wayne, [Algorithms, §4.2](https://algs4.cs.princeton.edu/42digraph/), without an open license, which is only linked: its definitions and its code aren't copied; and to Wikipedia contributors, [Búsqueda en profundidad](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_en_profundidad&oldid=167680009) (in Spanish), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The domain, the files, the programs and the report are our own and fictional.
