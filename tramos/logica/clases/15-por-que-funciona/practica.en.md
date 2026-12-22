---
original: d9e03c84fe6b
---
**Allowed help:** no outside help. Use paper, these instructions and the files from Logic 11 through 14. In the first two blocks the assigned sources are part of the task from the start. You may consult the Python documentation at the end of the third block. Before opening the solution or running a program, write down what you expect to see.

# Proving that the search works

Write each proof in full sentences and number the steps. When a step uses the pseudocode, quote the line. Keep your attempts even if you correct them.

## Erickson's proofs (35 min)

Open [Chapter 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) of Jeff Erickson's book *Algorithms*, which is licensed CC BY 4.0, at §5.5, “Whatever-First Search.” Use the PDF in the `book/` folder: the same author's lecture notes have another license.

1. Find the lemma that comes after the algorithm with pairs. Which two of the class's three statements does it bring together? Which of the three doesn't appear in the lemma, and where does Erickson deal with it?
2. The first part of the proof shows that every reachable vertex gets marked **by induction on the distance** from the source. Erickson takes a path “with the minimum number of edges.” What does he need it to be the shortest for? The proof in the third block, by contradiction, accepts any walk: what plays the role of the inductive hypothesis there?
3. In that same part, Erickson writes that the algorithm puts the pair (u, v) into the bag and “must later take (u, v) out of the bag.” Which of the class's three statements is he using without saying so? Compare with step 4 of the proof in the third block.
4. The second part goes “by induction on the order in which vertices are marked.” Compare with the second block: which step in the class matches “The parent of v must be marked before v is marked”? Erickson concludes that the parent edges form a tree by counting edges. Where does the class prove that the way up doesn't repeat nodes?
5. Do by hand, on the domain, Erickson's version with pairs from ana, with a **stack** as the bag: the last pair that went in is taken out, and each node's pairs go in in the order of its rows in `aristas.csv`. Start with (none, ana). In a table, write down at each turn which pair comes out, whether it's marked or discarded, and which pairs go in. How many pairs go in in total? Which nodes go in more than once, and with which pair does their parent get fixed? Do the parents match the ones from the recursive search from ana?
6. Open exercise 9 (printed page 209, PDF page 23) about Professors Epprich and Goodstein, who mark a node **before** putting it into the bag. Don't solve the whole exercise. Decide what changes in each of the class's three proofs: how many times can a node go in? What do you have to add to step 4 of the third block, if now a marked node may not have looked at its list yet?

**To pick up again**, save the table from item 5 and your answers. When you come back, explain without looking why the version with a stack puts in 15 pairs from ana and marks only 12 nodes.

## Reachability in *Algorithms* and well-ordering (25 min)

Open *Algorithms*, by Sedgewick and Wayne, at [§4.2](https://algs4.cs.princeton.edu/42digraph/) and at [§4.1](https://algs4.cs.princeton.edu/41graph/). It doesn't have an open license: read it on its page and don't copy it.

1. In §4.2, “Reachability in digraphs,” the *Single-source reachability* problem asks for two things. Which ones? Which proof from the class backs each one? If the search only satisfied the one in the second block, what could you answer and what not?
2. A bit further down, *Single-source shortest directed paths* uses another program. Which one? Relate it to case B in the third block.
3. In §4.1, find the proposition about DFS that says which vertices it marks, how long it takes and what path it gives. It's written for undirected graphs and the page doesn't include the proof. Which parts did you prove in Logic 14 and in this class for directed graphs?
4. In §4.2, find the *Mark-and-sweep* algorithm for garbage collection. It frees the objects that are left unmarked. Which of the three proofs guarantees that it doesn't free an object that's still in use? What would happen with a search that stops searching before going through all the lists?
5. Open, from Wikipedia contributors, [Principio de buena ordenación](https://es.wikipedia.org/w/index.php?title=Principio_de_buena_ordenaci%C3%B3n&oldid=154065808) (in Spanish), section “Enunciado.” In the proof in the third block, which set of natural numbers is nonempty, why isn't it empty, and what's its minimum?

**To pick up again**, save your answer to item 4. When you come back, say without looking which proof a garbage collector needs and why.

## Checking the certificates on the domain (56 min)

Work in the folder where you saved `nodos.csv`, `aristas.csv` and `camino.py`. If you don't have them, copy them again from the practices of Logic 11 and Logic 12.

A search leaves two certificates, two pieces of evidence that can be checked without repeating it: the parents' path for each marked node, which backs the second block, and that no edge leaves the marked nodes, which backs the third. Save this program as `verificar.py`. It does the class's search from each source and checks both certificates. It writes one line per source. If you give it a single source, it also writes each parents' path and the edges leaving the marked nodes.

```python
import csv
import sys

with open("nodos.csv", encoding="utf-8") as archivo:
    nodos = [fila["id"] for fila in csv.DictReader(archivo)]
salen = {n: [] for n in nodos}
aristas = set()
with open("aristas.csv", encoding="utf-8") as archivo:
    for fila in csv.DictReader(archivo):
        u, z = fila["origen"], fila["destino"]
        salen[u].append(z)
        aristas.add((u, z))

def buscar(v, padre, origen):
    for w in salen[v]:
        if w not in padre:
            padre[w] = v
            buscar(w, padre, origen)

def subir(v, padre):
    lista = [v]
    while padre[lista[-1]] is not None and len(lista) <= len(nodos):
        lista.append(padre[lista[-1]])
    return lista[::-1]

origenes = sys.argv[1:] or nodos
for origen in origenes:
    padre = {origen: None}
    buscar(origen, padre, origen)
    revisados = validos = 0
    for v in padre:
        if v == origen:
            continue
        lista = subir(v, padre)
        revisados += 1
        pasos = all((a, b) in aristas for a, b in zip(lista, lista[1:]))
        if lista[0] == origen and pasos and len(set(lista)) == len(lista):
            validos += 1
    afuera = [(u, z) for u in padre for z in salen[u] if z not in padre]
    print(f"{origen}: {len(padre)} marcados · caminos válidos: {validos} de {revisados} · aristas que salen de los marcados: {len(afuera)}")
    if len(origenes) == 1:
        for v in padre:
            print("  ", " ".join(subir(v, padre)))
        for u, z in afuera:
            print("   sale:", u, "->", z)
```

The program's names and output stay in Spanish: `padre` is the parent, `buscar` is search, `subir` is go up, `salen` are the edges leaving each node, and each line reads “N marked · valid paths: x out of y · edges leaving the marked nodes: k”; `sale` marks an edge that leaves. As in `alcanzables.py`, the dictionary `padre` works as the list of marked nodes: a node is marked if it has an entry. Python is free. If you can't install it, record that you worked by hand. In item 2 trace ana, diego and pc-viejo and use the Logic 14 counts for the total. In 3 reconstruct all three requested paths and check edges and repetitions. Simulate 4 from ana and 5 from ana and pc-viejo. In 6 retrace from ana with the new edge and compare lengths. Keep your predictions and check against the solution.

1. **Read the program.** Point out which lines build the parents' path, which check that each step is an edge, which one checks that no nodes repeat and which one counts the edges leaving. What is the condition `len(lista) <= len(nodos)` in `subir` for, if the proof in the second block says the way up always gets to the source?
2. **The 13 sources.** Before running it, write down what you expect for ana, diego and pc-viejo: marked nodes, paths checked and edges leaving. Also work out how many paths it will check in total. Then run `python3 verificar.py`. What do the 13 lines prove about the search on another graph? What do the class's three proofs prove?
3. **Three paths with `camino.py`.** Run `python3 verificar.py soporte`, `python3 verificar.py carla` and `python3 verificar.py bruno`. Take from soporte the path to eli, from carla the path to ventas and from bruno the path to dc-01, and run them through `camino.py`. Read the verdict it prints, not the exit code.
4. **An error in the parents.** Make a copy, `padre_mal.py`, and change the line `padre[w] = v` to `padre[w] = origen`. Before running it, write down which check will fail from ana, which won't, and which step of which proof the change breaks. Then run `python3 padre_mal.py`.
5. **An error in the lists.** Make another copy, `lista_corta.py`, and change `for w in salen[v]:` to `for w in salen[v][:-1]:`, which leaves out the last row of each list. Before running it, write down what you expect from ana and from pc-viejo. Then run `python3 lista_corta.py`. Why do some sources not show the error? Which step of which proof fails?
6. **A new graph.** In a copy of the folder, add the row `ana,soporte,miembro_de` at the end of `aristas.csv`. Before running anything, write down which marked nodes, paths and edges leaving you expect from ana. Run `python3 verificar.py ana` and run the parents' path to dc-01 through `camino.py`. Is it the shortest? Did you find any certificate that fails?

**To pick up again**, save `verificar.py`, the two copies with errors and the outputs. When you come back, say without looking which check detects an error in the parents and which one an error in the lists.

## A verdict on a search with early stopping (50 min)

Fictional case. A team that reviews attack paths to dc-01 modified the search to make it faster: as soon as it marks dc-01, it stops searching and returns without looking at more edges. It wrote this report.

- (i) “We ran the new search from the 13 sources. In all the ones that get to dc-01, the parents' path to dc-01 passed `camino.py`. So the paths it gives are valid.”
- (ii) “The new search marks each node at most once and does at most as much work as the original in calls and edges examined. That is why it terminates.”
- (iii) “From ana, carla, eli, srv-archivos and pc-viejo were left unmarked. Those four aren't reachable from ana, so there's no need to review their permissions in an attack that starts at ana.”
- (iv) “Since it worked on the 13 sources, the new search is proved.”

Write a verdict. For each statement, decide whether the conclusion is true and whether the reason it gives supports it. For the new search, say which proof from the class still holds as it is and at which step the other one fails. Back each decision with rows of `aristas.csv` or with outputs of your programs. Close with what your verdict doesn't prove about the domain. For (ii), make a table for ana, diego and eli. Compare calls and edges examined with and without early stopping. Explain when it saves work and whether your argument holds for any finite directed graph.

**To pick up again**, save the verdict and the predictions of the four blocks. Copy your results into the practice submission. After comparing with the solution, mark the first difference and redo that reasoning. If everything matches, write the termination proof for the version with a stack from the first block, counting pairs instead of calls.

> **Sources of the four blocks.** The first uses Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), Chapter 5, §5.5, the lemma and its proof, and the exercise about Epprich and Goodstein, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); short phrases are quoted in English and you're asked to compare, the proof isn't translated. The second refers to Robert Sedgewick and Kevin Wayne, *Algorithms*, 4th ed., [§4.1](https://algs4.cs.princeton.edu/41graph/) and [§4.2](https://algs4.cs.princeton.edu/42digraph/), with no open license: it's only linked. The well-ordering principle is from Wikipedia contributors, [Principio de buena ordenación](https://es.wikipedia.org/w/index.php?title=Principio_de_buena_ordenaci%C3%B3n&oldid=154065808) (in Spanish), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The domain, the files, the program and the report are our own and fictional.
