---
original: 2443e92a3e3d
---
**Allowed help:** none on your first attempt at each block, with paper, these instructions and the files from Logic 11. When you close each block, documentation: the indicated sections of *Mathematics for Computer Science* and of Wikipedia, and the Python documentation for the program in the third block. Before you open a solution or the worked answers, or run the program, write down what you expect to see.

# Paths in the test domain

Before you write a step, look for its row in `aristas.csv`. Keep your attempts even if you correct them.

## Walks and paths in Mathematics for Computer Science (35 min)

Open [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), by Lehman, Leighton and Meyer, at §9.2. Keep at hand your list of edges of Figure 9.1 from the previous class.

1. Read Definition 9.2.1 and the paragraph after it. How does the book write a walk, formally, and why does it say the sequence of nodes is enough?
2. Further down, the book gives a list of examples on Figure 9.1. Cover it. With your edges of the figure, classify these sequences as a path, a walk that isn't a path, a cycle, a closed walk that isn't a cycle, or none of those, and give the length of each: a, d, c; a, b, c, b, c; b, c, b, d, c, b; c, b, d, c; a, d, c, a. Then uncover the list and find, for each kind you used, an example from the book of the same kind.
3. Read Lemma 9.2.2 and Theorem 9.2.3 with its proof. Mark the line where the book chooses the shortest walk and say which principle it uses to make sure it exists. Compare the proof with yours from check 2: what name does the book give to each stretch?
4. Read Definition 9.2.4. In Figure 9.1, compute the distance from a to c and the distance from c to a. What does the result tell you about distance in a directed graph?
5. **Problem 9.7, part (a)** (*Homework Problems*). Solve it on your sheet with the definitions of §9.2. The book doesn't publish solutions: write down how you checked your answer.

**To pick up later**, save your classification of the five sequences and your example for Problem 9.7. When you come back, explain without looking why a cycle, with the book's definition, isn't a path.

## The words in two languages (20 min)

Open, by Wikipedia contributors, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172), in Spanish, and [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), in English.

1. Make a table with three columns: this class, the Spanish Wikipedia and the English Wikipedia. In the rows, put three ideas: a sequence that follows edges, one that also doesn't repeat edges and one that also doesn't repeat nodes. Write which word each source uses for each idea.
2. With the definitions of the Spanish Wikipedia, classify these three sequences of the test domain: bruno, ventas, pc-01, bruno, soporte; bruno, ventas, pc-01, bruno, ventas, pc-01, eli; and ana, ventas, pc-01, eli. Then classify them with the words of this class.
3. A classmate reads in the introduction of the Spanish Wikipedia that two vertices are connected if there is a *camino* from one to the other, and writes: “so, if there's a walk from u to z that repeats nodes, u and z aren't connected.” Decide whether they're right and write the sentence with the words of this class.

**To pick up later**, save the table. When you come back, say without looking what *recorrido* means in the Spanish Wikipedia and what walk means in this class.

## Paths in the graph of the domain (65 min)

Work in the folder where you saved `nodos.csv` and `aristas.csv` in Logic 11. If you don't have them, copy them again from the practice of that class.

Save this program as `camino.py` in the same folder. It takes a sequence of nodes, checks that each one is in `nodos.csv` and says, for each step, whether it's an edge of `aristas.csv`. At the end it says whether the sequence isn't a walk (“no es un recorrido”), is a walk that isn't a path (“recorrido que no es camino”) or is a path (“camino”), and in the last two cases it gives the length (“largo”).

```python
import csv
import sys

with open("nodos.csv", encoding="utf-8") as archivo:
    nodos = {fila["id"] for fila in csv.DictReader(archivo)}
with open("aristas.csv", encoding="utf-8") as archivo:
    aristas = {(fila["origen"], fila["destino"]) for fila in csv.DictReader(archivo)}

secuencia = sys.argv[1:]
if not secuencia:
    sys.exit("Escribí la secuencia de nodos: python3 camino.py ana ventas pc-01")

es_recorrido = True
for n in secuencia:
    if n not in nodos:
        print(f"{n}: NO está en nodos.csv")
        es_recorrido = False
for u, z in zip(secuencia, secuencia[1:]):
    if (u, z) in aristas:
        print(f"{u} -> {z}: arista")
    else:
        print(f"{u} -> {z}: NO es arista")
        es_recorrido = False

repetidos = sorted({n for n in secuencia if secuencia.count(n) > 1})
if not es_recorrido:
    print("no es un recorrido")
else:
    print("largo:", len(secuencia) - 1)
    if repetidos:
        print("recorrido que no es camino; se repite:", ", ".join(repetidos))
    else:
        print("camino")
```

You use it like this: `python3 camino.py ana ventas pc-01`. Python is free. If you can't install it, do each check by hand, compare with the worked answers and note that you didn't run the program.

1. **Predict and check.** Before running the program, write down what you expect it to say for each of these sequences: the one in case A of reading 3; the one in case B; pc-viejo, alone; and bruno, ventas, pc-01, bruno. Then run it and explain each difference from your prediction.
2. **A path from ana to dc-01.** Find by hand, following arrows, a path from ana to dc-01. Write each step with its row of `aristas.csv` and give the length. Check it with the program.
3. **The cycles of the domain.** Find all the cycles of the graph. Write each one only once, starting from whichever node you like, and explain how you know none is missing.
4. **Two paths, one distance.** Find two different paths from bruno to eli. What's the distance from bruno to eli? And from eli to bruno?
5. **Shorten.** Write a walk from ana to eli of length at least 9. Shorten it by removing detours, one at a time, and run each version through the program until it says “camino.” Which path did you reach, and is it the shortest from ana to eli?
6. **A ceiling.** Without searching, decide whether there can be a path of length 13 in this graph. And a walk of length 13? Justify with the number of nodes.
7. **What the program doesn't see.** Try `python3 camino.py pc-07`, `python3 camino.py dc-01 dc-01` and `python3 camino.py ana ventas pc-01 bruno`. First, write down what you expect. Which checks from reading 3 does the program do, and which doesn't it? Propose how to add the one about the ends, in words or in code.

**To pick up later**, save the program, your path from ana to dc-01, the list of cycles and the sequences from step 5. When you come back, say without looking why dc-01 dc-01 isn't a walk.

## A verdict on the report of paths (45 min)

A fictional case. A team reviewed the graph of the test domain and wrote this report.

- (i) “We found an attack path from ana to dc-01 of length 9: ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01.”
- (ii) “Since bruno, ventas, pc-01, eli is a valid path, whoever steals bruno's account certainly gets eli's account.”
- (iii) “The graph has the cycle bruno, soporte, srv-archivos, carla, pc-01, bruno, of length 5. That's why a search for paths in this graph may never end: the cycle lets you go around forever.”
- (iv) “From dc-01 you can't reach ana: the tool tried dc-01, admins-dominio, diego, pc-02, soporte, bruno, pc-01, ventas, ana, and the first step isn't an edge.”

Write a verdict. For each claim, decide whether the conclusion is true and whether the reason it gives supports it, with rows of `aristas.csv` and outputs of `camino.py` in view. Close with what your checks don't prove about the domain.

**To pick up later**, save the verdict and the predictions from the four blocks. Copy your results into the practice submission. After comparing with the worked answers, mark the first difference and redo that reasoning. If everything matches, write a walk from pc-02 to carla or prove that there isn't one, by checking all the edges that leave each node you reach.

> **Sources for the four blocks.** The first refers to Eric Lehman, F. Thomson Leighton and Albert R. Meyer, [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), May 18, 2015 revision, §9.2, Definitions 9.2.1 and 9.2.4, Lemma 9.2.2, Theorem 9.2.3, Figure 9.1 and Problem 9.7, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), which is only linked: its figures, examples, problems and solutions aren't copied. The second, to Wikipedia contributors, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172) (in Spanish) and [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); what the classmate reads summarizes the introduction of the first. The domain, the files, the program and the report are our own and fictional.
