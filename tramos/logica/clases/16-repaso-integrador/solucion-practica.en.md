---
original: 8944abaaf767
---
# Review your evidence

## A

In [Levin §4.5, Example 4.5.3](https://discrete.openmathbooks.org/dmoi4/sec_seq-induction.html), distinguish *assume P(k)* from *prove P(k+1)*. The base is P(0). For arbitrary k assume 5 divides 6ᵏ−1. The integer j is the quotient, changing from 0 to 1 between k=0 and k=1. Without the assumption there is no guarantee of an integer j when writing 6ᵏ=5j+1. The goal is divisibility for k+1. An independent check uses 6 ≡ 1 modulo 5, so every natural power keeps remainder 1. If your assumption already mentioned the next result, try justifying the substitution without taking it for granted.

## B

Lists s:[a,b], a:[c], c:[a,d], b:[d], d:[], z:[]. Enter s and follow s→a and a→c. Inspect and skip c→a. Follow c→d. Return from d, c and a. Follow s→b, inspect b→d and return from b and s. The four edges followed set the parents. Each hop follows a directed edge, but the sequence repeats a and c, so it is a walk and fails as a path. Parents give s,a,c,d. Route s,b,d takes two hops and there is no s→d. A valid path can be longer than the minimum.

With d→s insert a check on marked s just before returning from d. Both versions make five calls and inspect 2+1+2+1+0=6 entries or 7 with the new one. In general each call marks a fresh vertex and consumes one finite list once. At most n calls and m checks give O(n+m) work including mark initialization. If a reachable vertex were missing, the first missing one on a route from the source would have a marked predecessor whose list was exhausted. Examining that edge would have found it marked or marked it. Both contradict the omission. For z see F.

## C

In order payment, voucher, entry, then rule and converse, 1 means true. Every disagreement gives a false statement. In 110 both forms of payment hold and only the first rule fails. In 001 entry occurs without either and the second fails.

~~~
000 11
001 10
010 01
011 11
100 01
101 11
110 01
111 11
~~~

The score starts at 1=1+6·0. If the formula holds modulo 12 for k≥0, the next score is congruent to 3(1+6k)+4=7+18k. This exceeds 1+6(k+1) by 12k, closing the step for every k. Independently, 1→7→1 modulo 12 and adding 6 also alternates those two remainders. Comparing exact values instead of remainders fails on lap two, 25 versus 13.

Union U, intersection {2}, A minus B {1,4}, B minus A {3}. The reverse of (4,3) is missing. Adding it gives symmetry but 3 has two images and the function that used to give exactly one per row is lost. In both cases 1→2→1 requires the absent (1,1). Checking reverse pairs alone cannot establish transitivity.

## D

From 1 you never reach 0. The start fixes parity and each addition and reduction by 8 preserves it. From any i you reach exactly its parity class because adding 2 zero, one, two and three times gives four distinct rooms in that class. On step two from 0, +2,+4 and +4,+2 converge at 6. Only 4,6,0 occur. There are 2ⁿ choice lists. At n=0 there is one empty list and each list admits two distinct extensions that recover their original list by deleting the last increment. If you counted rooms, also try n=4 and compare 16 with the building size.

## E

1. In order 00,01,10,11 the result is 1111. Whenever the conjunction holds, q holds. With disjunction it is 1101 because 10 activates the condition without q. The negation is “some box has no stamp.” Requiring every box to be empty would be too strong.
2. Each row has one image and 5 and 6 both occur. Sharing 5 is harmless. Now w has two images, so the function is lost though both values still occur.
3. At zero the value is 1. If 7ᵏ ≡ 1 modulo 6, multiplying by 7 gives 7 ≡ 1. Modulo 8 it fails at n=1. The step preserved the remainder because of a specific property of the modulus.

Cards. Every train skips at least one stop, for example train A only at x and train B only at y with two stops. Input j is missing, add (j,4). The last digit is 3 because 10n contributes zero modulo 10. For another stage check against its practice reference afterward and explain what incompatible result would make you withdraw your decision.

## Mock oral rubric

Give each row 2 if complete, 1 if only the first part is done and 0 if the first is absent or contradicted by the evidence. Record the statement or calculation supporting each score. Retry every row below 2 in a few days by drawing from the other two cases. A wrong prediction can earn full credit if you justified it before calculating and checked it correctly afterward. The total out of 10 guides review and does not certify a pass. To pass the stage you need all its challenges, the project, the written exam of proofs and the oral exam. A challenge is a problem with no steps or hints that shows whether you have mastered a unit. The plan includes three and none have been published yet, so nobody can pass the stage yet.

- Correct initial result and reasoning covering all required cases.
- Explicit decision and evidence addressing an objection.
- Prediction recorded before calculating and reason for the forecast.
- Correct check of the change and comparison with the prediction, even if wrong.
- One follow-up solved with evidence and the other solved with evidence too.

## F

From s you reach s without moving, a and b directly, c via a and d via b. No edge from those five leaves the set. By induction on steps every walk from s stays inside, excluding z. In general the first marked vertex has the zero-step path. Assume that for every position before k the parent path is valid and uses only vertices marked up to that position. The parent of the kth vertex occupies one of those positions. Append the discovery edge to its path. The new vertex was absent from the prefix. This completes strong induction without requiring the parent to be the last vertex marked. In C with +2 the first lap gives 5 against the predicted 7. The new step no longer preserves the formula. The base still holding cannot fix it.
