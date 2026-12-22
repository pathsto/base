---
original: e6d0866d92e8
---
# Signing again (7 min)

Fictional case. A file declares four vertices r,s,t,u and two directed rows r→s and s→t. A report claims that r can reach t, that exactly r,s,t are reachable and that the full search examines two edges. A row r→t is appended. You are asked to approve the report unchanged.

Use the search from 13. It marks on entry, reads outgoing edges in order, immediately descends to each new neighbor, records its parent on discovery and resumes where it left off on return. It runs until the lists are exhausted. A vertex reaches itself in zero steps.

Work for three minutes without looking back. Leave a time-stamped verdict for each statement and evidence someone else can check. Then switch roles for two minutes. As reviewer try to invalidate each signature without changing the file. As author repair any gaps. If working alone, fold the sheet so you see only the evidence when reviewing.

> Search based on the idea of the lemma in Jeff Erickson, [Algorithms, §5.5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Fixed depth-first order and a new graph.

## Takeaways

- Write what would make your signed statement false.
- Mark where each assumption enters the proof.
- When a fact changes, review each guarantee separately.
