---
original: 5c4007cb83de
---
# Detours and shortcuts

In the previous block, carla, soporte, srv-archivos, carla, pc-01 turned out to be a walk that isn't a path, because it comes back to carla. This block names those detours, shows how to merge two walks and proves that a detour can always be cut out. One reason in the proof is left for you to complete.

## Closed walks and cycles

A **closed walk** starts and ends at the same node. A **cycle** is a closed walk of positive length that doesn't repeat nodes, except the first one, which comes back at the end.

In the test domain, bruno, ventas, pc-01, bruno is a cycle of length 3: whoever controls bruno's account has the privileges of ventas, with them administers pc-01, and on pc-01 can find bruno's credentials. soporte, srv-archivos, carla, soporte is another one, also of length 3.

With these definitions, a cycle isn't a path: it repeats its first node at the end. And a single node is a path of length 0, but it isn't a cycle, because its length isn't positive.

## Merging two walks

If a walk p ends at a node b and another walk q starts at b, they can be **merged**: first p and then q, writing b only once. For example, p = ana, ventas, pc-01, of length 2, and q = pc-01, bruno, soporte, of length 2, merge into ana, ventas, pc-01, bruno, soporte, of length 4. The length of the merged walk is the sum of the two lengths, because each edge of p and each edge of q appears once, and b doesn't add any.

## A walk that repeats can be shortened

Take bruno, ventas, pc-01, bruno, soporte, a walk of length 4 from bruno to soporte. It goes through bruno twice. The stretch between the two visits, bruno, ventas, pc-01, bruno, is a **detour**: a closed walk from bruno back to bruno inside the longer walk. In Logic 11, a *loop* was an edge from a node to itself, and this graph has none; a detour can have several edges. If you remove it, you're left with bruno, soporte: a walk of length 1, because `bruno,soporte` is in `aristas.csv`. It gets to the same place, it's shorter and it doesn't repeat nodes. Here the repeated node is the first one: before the first visit to bruno there's nothing.

It also works if the repeated node is the last one. ana, ventas, pc-01, bruno, ventas is a walk of length 4 from ana to ventas, and the second visit to ventas is the end. After it there's no step at all: the stretch that follows is ventas alone, of length 0. If you remove the detour ventas, pc-01, bruno, ventas, you're left with ana, ventas, of length 1.

This always works. **Theorem.** If u and z are different nodes and there is a walk from u to z, then the shortest walk from u to z is a path.

**Proof.** The lengths of the walks from u to z are natural numbers, and there's at least one, so one of them is the smallest: let p be a walk from u to z of minimum length. Suppose p isn't a path. Then some node b appears twice in p, and p splits into three merged walks: one from u to b, a closed walk from b to b of positive length, the detour, and one from b to z. The first or the third may be b alone, of length 0, if b is u or if b is z. Removing the detour merges the first and the third.

**To complete.** It's up to you to explain the two missing steps. Why is what's left still a walk from u to z? Look at where the first stretch ends and where the third starts, and at what happens if one of them is b alone. Why is it shorter than p? Use what you saw about the length of two merged walks. Then say why that contradicts how you chose p, and what has been proved. Write it on your sheet.

The **distance** from u to z is the length of the shortest path from u to z. It doesn't have to equal the distance from z to u: in the domain, the distance from bruno to ventas is 1, and the distance from ventas to bruno is 2, through ventas, pc-01, bruno.

Save your answers before the check.

> **Sources.** The definitions of closed walk and cycle, merging two walks with its length (Lemma 9.2.2), the theorem with the idea of its proof (Theorem 9.2.3) and distance (Definition 9.2.4) refer to Eric Lehman, F. Thomson Leighton and Albert R. Meyer, [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), §9.2, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), which is only linked: the explanation is our own, with other letters, the case comes from the test domain and the missing steps are left to complete. That a cycle is a closed walk with no other repeated nodes is also in Wikipedia contributors, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172) (in Spanish), section “Tipos de trayectorias relacionadas,” [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), with other words. The domain is fictional.
