---
original: a35b8f7846ec
---
# Back to your first prediction

## The properties in the book

The book checks the reading question and the practice problems on the spot. Here is only what this class adds.

In Example 2.6.13, the pairs (5, −5) and (−5, 5) meet “sums to zero,” and they form the path 5 → −5 → 5. Transitivity then requires (5, 5), but 5 + 5 = 10. It’s the case from reading 2 of the path that comes back to the start: x and z are the same number.

“Not symmetric” requires a single pair without its way back. “Antisymmetric” requires that no pair with x ≠ y has its way back. A relation can be neither: H, the alerts one, has the way there and back between web and vpn, and also the pair (vpn, db) without its way back.

## Prerequisites in a workshop plan

1. There are 5 · 5 = 25 possible pairs, and P has 5.
2. The table has a ✓ in the rows of terminal (columns networks and scripts), networks (web and crypto) and scripts (web). The graph has those five arrows.
3. The four properties:
   - It isn’t reflexive: (terminal, terminal) is missing. In fact, it has no loop at all: it’s irreflexive.
   - It isn’t symmetric: (terminal, networks) is there and (networks, terminal) isn’t.
   - It’s antisymmetric: no pair has its way back, so there’s no case that refutes it.
   - It isn’t transitive: terminal → networks → web, and (terminal, web) isn’t there.
4. P⁻¹ = {(networks, terminal), (scripts, terminal), (web, networks), (web, scripts), (crypto, networks)}. It’s “has as a direct prerequisite.”
5. The paths of two arrows are terminal → networks → web, terminal → scripts → web and terminal → networks → crypto. So P ∘ P = {(terminal, web), (terminal, crypto)}, and both pairs are missing from P. With them, the relation has 7 pairs. Its paths of two arrows give pairs that are already there, so one round was enough. The final relation lists all the prerequisites, direct or through another workshop: web and crypto need terminal, even though it isn’t listed as a direct prerequisite.
6. With (web, terminal) the cycle terminal → networks → web → terminal appears. The first round adds six pairs: (terminal, web), (terminal, crypto), (networks, terminal), (scripts, terminal), (web, networks) and (web, scripts). The second adds eight, among them the loops of terminal, networks, scripts and web. The third adds nothing. The final relation has 20 pairs: the 16 among terminal, networks, scripts and web, loops included, and the four pairs of those workshops with crypto. A loop like (terminal, terminal) says that terminal is a prerequisite of itself: to start it you’d have to have finished it. Nobody can start any of the four workshops in the cycle, nor crypto either.

## Relations to order

1. There are many answers. These work on {1, 2, 3, 4}:
   - **Reflexive and symmetric, not transitive:** the four loops, (1, 2), (2, 1), (2, 3) and (3, 2). The path 1 → 2 → 3 has no shortcut.
   - **Reflexive and transitive, not symmetric:** the four loops and (1, 2). The paths 1 → 1 → 2 and 1 → 2 → 2 have their shortcut, (1, 2). (2, 1) is missing.
   - **Symmetric and transitive, not reflexive:** the empty relation, or {(1, 1), (1, 2), (2, 1), (2, 2)}. In the second, every path stays inside {1, 2} and gives pairs that are there. It isn’t reflexive because (3, 3) and (4, 4) are missing.
2. The argument uses an arrow a → b, but not every element has an arrow going out. For the ones that do, symmetry gives the way back and transitivity gives the loop. For the rest, nothing requires it. The empty relation on {1} is symmetric and transitive, and isn’t reflexive.
3. Take an arbitrary element x. By the new hypothesis, there’s a y with x Q y. By symmetry, y Q x. By transitivity, with x Q y and y Q x, x Q x holds. Since x was arbitrary, Q is reflexive. Each hypothesis is used once, in that order.
4. Answers vary. “Shares some shift day with,” in a fictional group where Luz works Monday and Tuesday, Mateo Tuesday and Thursday and Nora Thursday: it’s reflexive and symmetric, and Luz → Mateo → Nora has no shortcut. “Was born in the same year as” is an equivalence relation.

## A verdict on the network’s keys

- **(i)** The conclusion and the reason are correct. (vpn, wiki) is in K and (wiki, vpn) isn’t. (vpn, dev), (wiki, db) and (dev, db) work too.
- **(ii)** The conclusion is correct, but the reason doesn’t support it. K isn’t transitive because web → vpn → web requires (web, web). The same happens with db → backup → db. Also vpn → wiki → db requires (vpn, db), which is missing. But having no loops doesn’t prevent being transitive: the final relation from step 5 of the workshop plan has no loops and is transitive. The loops are needed because K has pairs there and back.
- **(iii)** It’s false. With the paths web → vpn → wiki → db → backup and web → vpn → dev, whoever controls web reaches vpn, wiki, dev, db and backup. They also get back to web through web → vpn → web, which adds nothing. A direct key isn’t the only thing that matters: every path of arrows counts.
- **(iv)** It’s false. Without (wiki, db), the path web → vpn → dev → db remains.

**On the proposal.** Deleting (web, vpn) cuts everything, because it’s web’s only key, but web loses its backups. If (web, vpn) stays, no single key is enough: there are two paths to db that share only the stretch web → vpn. Deleting (vpn, wiki) leaves vpn → dev → db, and deleting (dev, db) leaves wiki → db. Two keys are needed, one from each path. For example, (wiki, db) and (dev, db), which leaves web reaching wiki and dev, or (vpn, wiki) and (vpn, dev), which also cuts it off from wiki and dev. A good verdict picks one and says which other access is lost.

**What the table doesn’t prove.** The table lists the keys someone surveyed, not every access. It doesn’t show shared passwords, other accounts, exposed services or keys added later, nor that each key works. A good verdict says that the conclusions hold for the keys in the table and that, to claim that web doesn’t reach db, those other paths have to be checked.

To make (iv) true, deleting (vpn, dev) or (dev, db) is enough. If you delete (vpn, dev), web stops reaching dev. If you delete (dev, db), web keeps reaching the same servers, but every path to db goes through (wiki, db).

> **Source of the worked solution.** Our own solution. Problem 2.2 of Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and Oscar Levin’s additional exercises don’t publish solutions: there was nothing to check them against. Each relation was checked by going through all its paths of two arrows. The answers to Levin’s reading question and practice problems stay in the book and aren’t copied.
