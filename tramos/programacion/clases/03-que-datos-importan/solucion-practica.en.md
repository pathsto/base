---
original: b0f001ff0eac
---
# Comparing the five sheets

Fictional cases. These are reference proofs, not the only possible layout of the drawing.

## 1. Lines and endpoints

In one column I put N, I and S; to the right, J. In another drawing I put J in the center and N, I and S around it. In both I read a: NI, b: NI, c: IS, d: IS, e: NJ, f: SJ, g: IJ. Three lines touch N, five touch I, three touch S and three touch J. The total number of endpoints is 14 because each bridge contributes two.

If e appeared between N and S, there would still be seven lines, but e would not touch J. Comparing letter by letter detects it. Moving the points without changing endpoints does not change the connection. I do not get real distances.

## 2. Inventory from J

From J I can only use e, f or g. Each row shows every second letter available where the first one leaves me. Each pair is read from left to right.

| First arrival | Pairs of letters |
| --- | --- |
| N over e | ea, eb, ee |
| S over f | fc, fd, ff |
| I over g | ga, gb, gc, gd, gg |

That makes 3 + 3 + 5 = 11. No pair can be in two rows because it starts with a single letter. In each row I used each next option once. The ones that repeat are ee, ff and gg. They are also the only ones that come back: from each first arrival there is a single bridge back to J. This match depends on the starting point.

## 3. Copies

| Areas in order | Originals |
| --- | --- |
| J,N,I | ea, eb |
| J,N,J | ee |
| J,S,I | fc, fd |
| J,S,J | ff |
| J,I,N | ga, gb |
| J,I,S | gc, gd |
| J,I,J | gg |

Seven different copies, with 2 + 1 + 2 + 1 + 2 + 2 + 1 = 11 originals. J —e→ N —a→ I uses a and J —e→ N —b→ I does not. Removing the letters leaves J,N,I in both cases. A yes/no mark for the use of a is enough for that question; without any extra mark it is impossible to tell those answers apart.

The last point always gives the arrival. For two crossings from J, ending at J is the same as repeating, by the previous inventory. From S, S —c→ I —c→ S and S —c→ I —d→ S both leave S,I,S. Only the first one repeats. I did not change the network; I changed the condition on the starting point.

Source for 1 to 3: [Levin ©2013–2019, Graph Theory](https://discrete.openmathbooks.org/dmoi3/ch_graphtheory.html) ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)). Adaptation: labels, inventory and checks.

## 4. Board

With nine points there are six arrows to the right and six downward: two per row and two per column, respectively. The rook has to go down twice and move right twice. If I start with D, the other D can take any of the three remaining places: DDRR, DRDR, DRRD. If I start with R, the other R gives RRDD, RDRD, RDDR. There is no other position and no list is repeated.

DRDR reaches the center on the second step; DDRR goes along the edge. Both leave two Ds and two Rs. The center requires exactly one of each in the first two steps. The totals do not say which ones they were. They do give the displacement: each D goes down one row and each R moves one column to the right. If I covered a single letter, by counting the three visible ones I would know which move is missing to complete two of each kind.

Source: [Levin ©2013–2019, Binomial Coefficients](https://discrete.openmathbooks.org/dmoi3/sec_counting-binom.html) ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)). Adaptation: unit steps, center and checks.

## 5. Defense

While I walk, I mark each bridge used on a list. If it was already marked, I write a “yes” that I never erase. I start with “no” and an empty list. Before each crossing, exactly the bridges already used are marked: each step adds its letter and does not remove the earlier ones. That way I detect any second use, even if it is not consecutive.

When I finish I can keep only the yes or no for that question. From S, cc gives yes and cd gives no. But cd and dc both give no even though the order changes. The result does not rebuild the walk.

In class 4, try again the part you found hard: separate distributions to control coverage, keep the total fixed to test a loss, and check which conditions are preserved when you add a stamp.

Source: [Levin ©2013–2019, Graph Theory](https://discrete.openmathbooks.org/dmoi3/ch_graphtheory.html) ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)). Adaptation: our own proof of repetition.
