---
original: 12342e933614
---
# From the inventory to the edges

In the video, a directed graph is a set of vertices and a set of edges, and each edge is an ordered pair: the one that goes from one vertex to another isn't the same as the one that comes back. This block uses that idea to turn the data of a test domain into a graph.

## The test domain

A fictional case. A test organization has a domain with five users, three groups and five computers. Its inventory gathers data of three kinds:

- **Membership.** “ana is a member of the group ventas.” A group gives its members the privileges it has.
- **Administration.** “the group ventas is an administrator of pc-01.” Whoever administers a computer can run programs on it.
- **Session.** “bruno has an open session on pc-01.” When someone logs on to a computer, their credentials can stay in that computer's memory, and whoever administers it may be able to take them. A session doesn't guarantee that they are there; it says that it's possible.

## What an arrow says

To look for where someone who stole an account could move next, each edge u → z is read like this: **whoever controls u gets, with that, control or the privileges of z**. It is the convention of the tools that build attack graphs: the direction of the arrow is the direction of the attack or of the privilege.

## A worked example

Four pieces of data from the inventory, one by one. The question is always the same: if I control the first, what do I get?

1. “ana is a member of the group ventas.” Whoever controls ana's account has the privileges of ventas: the edge is (ana, ventas).
2. “bruno is a member of the group ventas.” The same: (bruno, ventas).
3. “the group ventas is an administrator of pc-01.” With the privileges of ventas you run programs on pc-01: (ventas, pc-01).
4. “bruno has an open session on pc-01.” The sentence starts with bruno, but controlling bruno's account gives nothing over pc-01 from this session. The other way round it does: whoever controls pc-01 can take bruno's credentials. The edge is (pc-01, bruno).

The order of the words in the sentence doesn't decide the direction; what you get decides it. With the four pieces of data:

$$
N = \{\text{ana}, \text{bruno}, \text{ventas}, \text{pc-01}\}
$$

$$
E = \{(\text{ana}, \text{ventas}),\ (\text{bruno}, \text{ventas}),\ (\text{ventas}, \text{pc-01}),\ (\text{pc-01}, \text{bruno})\}
$$

```mermaid
flowchart LR
  accTitle: Four pieces of inventory data as a directed graph
  accDescr: ana and bruno have arrows to the group ventas. An arrow leaves ventas to pc-01. An arrow leaves pc-01 to bruno.
  A[ana] -->|member of| Ve[ventas]
  B[bruno] -->|member of| Ve
  Ve -->|administers| P[pc-01]
  P -->|keeps the session of| B
```

Notice that (bruno, ventas) is in E and (ventas, bruno) isn't: they are different pairs.

## A directed graph is a relation

A directed graph is a pair G = (N, E): N is a nonempty set of nodes (they are also called vertices) and E ⊆ N × N is a set of ordered pairs, the edges. The edge (u, z) goes from u, its **origin**, to z, its **destination**. Since E is a subset of N × N, it is a relation on N, like the ones in class 05: here, the relation “controlling u directly gives control of z.”

Some books allow edges from a node to itself, loops (*self-loops*), and others don't. In this domain there are none.

> **Sources.** The definition with ordered pairs is adapted from Wikipedia contributors, [Grafo dirigido](https://es.wikipedia.org/w/index.php?title=Grafo_dirigido&oldid=161341339) (in Spanish), section “Definición formal,” [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: the nodes are called N and not V, loops are allowed, as in Mathematics for Computer Science, and the examples are our own. What each kind of data means and the direction of the arrows are our own summary of SpecterOps, [About BloodHound Edges](https://bloodhound.specterops.io/resources/edges/overview), [MemberOf](https://bloodhound.specterops.io/resources/edges/member-of), [AdminTo](https://bloodhound.specterops.io/resources/edges/admin-to) and [HasSession](https://bloodhound.specterops.io/resources/edges/has-session), documentation under the [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) license, which is linked. The domain, its names and its data are fictional. The same definition, with *tail* and *head*, is in Mathematics for Computer Science, Definition 9.0.1, and in the MIT OpenCourseWare video, which are only linked.
