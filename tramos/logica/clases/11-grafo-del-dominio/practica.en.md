---
original: b4b709b3921a
---
**Allowed help:** none on your first attempt at each block, with paper and these instructions. When you close each block, documentation: the indicated sections of *Mathematics for Computer Science* and of Levin's *Discrete Mathematics*, in English, and the Python documentation for the program in the third block. Before opening a solution or the worked solution, or running the program, write down what you expect to see.

# The test domain graph

Before writing an edge, say out loud “if I control the origin, I get the destination.” Keep your attempts even if you correct them.

## Directed graphs in Mathematics for Computer Science (35 min)

Open [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), by Lehman, Leighton and Meyer, the textbook of the course the video comes from, at Chapter 9.

1. Read Definition 9.0.1. What names does the book use for the origin and the destination of an edge, and how does it write the edge that goes from u to z?
2. Look at the graph in Figure 9.1, without reading on. Write its set of edges as ordered pairs and its adjacency matrix, with the rows and the columns in the order a, b, c, d and the row as the origin. Then find in §9.3 the matrix the book calls A_H and compare cell by cell.
3. Read Definition 9.1.1 and Lemma 9.1.2 in §9.1. Compute the in-degree and the out-degree of each node in Figure 9.1 and check the lemma with your numbers.
4. Figure 9.5 draws the divisibility relation on {1, 2, …, 12}: there is an edge from a to b when a divides b. Before counting in the drawing, predict deg⁺(1), deg⁻(12), deg⁻(7) and how many loops it has. Then count in the figure.
5. **Problem 9.1** (*Problems for Section 9.1*). Prove by induction on the number of edges that, in every finite directed graph, the sum of the in-degrees is equal to the number of edges. Mark the line where you use the hypothesis. The book doesn't publish solutions: write down how you checked your proof.

**To pick up again**, keep the matrix of Figure 9.1 and your predictions for Figure 9.5. When you come back, explain without looking what you add up in the matrix to get an out-degree.

## Relations with arrows in Levin (25 min)

Open [Discrete Mathematics: An Open Introduction, §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html), by Oscar Levin.

1. Read *Relations Generally* up to Definition 2.6.3. What is the difference between a relation on a set A and a relation between two sets A and B?
2. In Example 2.6.5, before opening the solution, write as ordered pairs the relation “is a multiple of” on {1, 2, 3, 4, 5, 6}, with (a, b) when a is a multiple of b, and draw it with arrows. Compare your list with the book's.
3. Compute deg⁺(6) and deg⁻(1) in your drawing. Compare your relation with the one in Figure 9.5 of Mathematics for Computer Science, restricted to the numbers from 1 to 6: what changed in the arrows? What happens to the degrees of each node, and to the rows and columns of the matrix, when all the arrows are reversed?
4. Levin says this relation isn't a graph, and Mathematics for Computer Science draws it as a directed graph. Find in Levin's text why he says so. Do the two books contradict each other, or do they use different definitions?

**To pick up again**, keep the two drawings. When you come back, say without looking what changes in a directed graph when all its edges are reversed.

## The test domain graph (60 min)

A fictional case. These are the two files of the class's test domain. Copy them into a text editor and save them, each one with its name, in a folder on your computer. This is the given graph that the next classes of the course will use.

`nodos.csv`:

```text
id,tipo
ana,usuario
bruno,usuario
carla,usuario
diego,usuario
eli,usuario
ventas,grupo
soporte,grupo
admins-dominio,grupo
pc-01,equipo
pc-02,equipo
srv-archivos,equipo
dc-01,equipo
pc-viejo,equipo
```

`aristas.csv`:

```text
origen,destino,relacion
ana,ventas,miembro_de
bruno,ventas,miembro_de
bruno,soporte,miembro_de
carla,soporte,miembro_de
carla,pc-01,admin_de
diego,admins-dominio,miembro_de
ventas,pc-01,admin_de
soporte,pc-02,admin_de
soporte,srv-archivos,admin_de
admins-dominio,dc-01,admin_de
pc-01,bruno,sesion_de
pc-01,eli,sesion_de
pc-02,diego,sesion_de
srv-archivos,carla,sesion_de
```

The names stay as in the files: the types are `usuario` (user), `grupo` (group) and `equipo` (computer).

1. **The files.** Count the nodes of each type and the lines of edges, without counting the headers. Run each line of `aristas.csv` through the direction and type checks from reading 3.
2. **The drawing.** Draw the graph by hand, with a different shape for users, groups and computers.
3. **The degrees.** Build by hand the table with deg⁻ and deg⁺ for the 13 nodes. Check the two sums.
4. **Sources, sinks and isolated nodes.** Name the sources, the sinks and the isolated nodes. For each one, write what it says about the domain and what it doesn't say: the graph only has what the inventory recorded.
5. **The adjacency list.** Write the adjacency list of the 13 nodes.
6. **A matrix.** Write the adjacency matrix of the graph that is left with only the nodes bruno, carla, eli, ventas, soporte and pc-01, in that order, with the edges that go between them. Check that the rows and the columns give the degrees of that six-node graph, not those of the whole domain.
7. **The program.** Save this program as `grados.py` in the same folder. It reads the two files and prints the degrees of each node (`entran` is what comes in, `salen` what goes out). Before running it with `python3 grados.py`, write down what you expect it to print for pc-01, eli and pc-viejo. Then compare your whole table with the output.

   ```python
   import csv
   from collections import Counter

   with open("nodos.csv", encoding="utf-8") as archivo:
       nodos = [fila["id"] for fila in csv.DictReader(archivo)]

   entran, salen = Counter(), Counter()
   with open("aristas.csv", encoding="utf-8") as archivo:
       for fila in csv.DictReader(archivo):
           salen[fila["origen"]] += 1
           entran[fila["destino"]] += 1

   for nodo in nodos:
       print(f"{nodo:15} entran {entran[nodo]}  salen {salen[nodo]}")
   print("suma de entradas:", sum(entran.values()), "  suma de salidas:", sum(salen.values()))
   ```

   Python is free. If you can't install it, check your table against the worked solution and write down that you didn't run the program.

**To pick up again**, keep the two files, the drawing and the table of degrees: you will use them in the next classes. When you come back, say without looking which line of `aristas.csv` represents eli's session and why it goes in that direction.

## A verdict on the team's report (45 min)

A fictional case. The team that built the files wrote this report on the test domain graph.

- (i) “To know how many nodes the domain has, `aristas.csv` is enough: the different names that appear are the nodes.”
- (ii) “We checked `aristas.csv`: the sum of the in-degrees and the sum of the out-degrees give 14, the same as the lines, so there are no repeated or reversed lines.”
- (iii) “No piece of data gives access to ana's account, because her in-degree is 0. That is why ana is the safest account in the domain.”
- (iv) “eli has out-degree 0: stealing her account doesn't help anyone move forward. eli can be removed from both files without changing anything important about the graph.”

Write a verdict. For each statement, decide whether the conclusion is true and whether the reason it gives supports it, with lines from the files in view. Propose a check that detects a reversed line and try it with `pc-01,bruno,sesion_de` and with `bruno,pc-01,sesion_de`. Close with what your checks don't prove about the domain.

**To pick up again**, keep the verdict and the predictions from the four blocks. Copy your results into the practice submission. After comparing with the worked solution, mark the first difference and redo that reasoning. If everything matches, add a repeated line to a copy of `aristas.csv`, and decide which check in your verdict detects it and which doesn't.

> **Sources for the four blocks.** The first one refers to Eric Lehman, F. Thomson Leighton and Albert R. Meyer, [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), revision of May 18, 2015, Chapter 9, Definitions 9.0.1 and 9.1.1, Lemma 9.1.2, §9.3, Figures 9.1 and 9.5 and Problem 9.1, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). The second one, to Oscar Levin, [Discrete Mathematics: An Open Introduction, 4th ed., §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html), *Relations Generally*, Definition 2.6.3 and Example 2.6.5, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Both are only linked: their figures, examples, problems and solutions aren't copied. The domain, the files, the program and the report are our own and fictional; the types of the relations follow, simplified, SpecterOps's BloodHound documentation, which is linked in the readings.
