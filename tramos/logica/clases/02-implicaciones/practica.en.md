---
original: e82ebae85bf3
---
**Allowed help:** none. Make your first attempt at each block by hand, from memory, with paper and these instructions. Then consult the indicated passages to review your method. Leave the book’s solutions closed.

# Where can the rule fail?

Before each table, write down which rows you expect to fail. Before opening the worked solution and the automatic check, record what you expect them to confirm. Keep your attempts, even if you correct them. In each block, write down how you checked the result.

## Two sentences about Jean (30 min)

Imagine this case. P means Jean is in Paris and Q means Jean is in France. We use Q so the letter isn’t confused with F, the value false.

25. If Jean is in Paris, then Jean is in France.
26. Jean is in France only if Jean is in Paris.

Write each sentence with an arrow. Mark the antecedent and the consequent. Build a table with the four valuations and both rules. Separate what the table allows from what the map in the example allows, where Paris and Lyon are two different cities in France. Try placing Jean in Lyon. Which of the two sentences can you refute that way? Which row would require placing Paris outside France?

Now look up *Conditional* in [Part II, §5.4](https://forallx.openlogicproject.org/html/Ch5.html). Point out the antecedent and the consequent in the discussion of 25. Compare the directions you chose with the ones in the text and explain *only if* in your own words.

**For next time**, save the table and your explanation about Lyon. When you return, reconstruct both arrows without looking.

## When a letter repeats (35 min)

For each expression, write what would have to happen on each side of the arrow for it to fail. Decide whether that’s possible and defend your answer with one table per expression.

1. $A \to A$
2. $C \to \neg C$
3. $(D \land \neg D) \to G$

In the third one, try changing only the conjunction to a disjunction. Record the rows whose result changes and explain why. Compare your method with the table for *Conditional* in [Chapter 9](https://forallx.openlogicproject.org/html/Ch9.html).

**For next time**, save the tables and circle where you used the value of the same letter twice. When you return, explain what would prevent changing it within a row.

## Rules in both directions (45 min)

Compare each rule with its converse. For each pair, decide whether either direction always holds. Write a reason that doesn’t depend on the table, then check it.

- $(A \land B) \to (B \lor A)$
- $[(A \land B) \land C] \to B$

Use the four AB rows and the eight ABC rows in the usual order, starting with all Ts and changing the last letter in each row. Include columns for the parts in parentheses. For the second pair, also write the negation of the original rule without using arrows and compare it with the converse in TTT and FTF.

**For next time**, save both pairs and their columns. When you return, choose a row that tells each pair apart and explain it aloud.

## A verdict on two ways of writing (55 min)

Imagine a report that proposes replacing the first expression with the second in any table, because they keep the same letters and arrows.

$$
(A \to B) \to C
$$

$$
A \to (B \to C)
$$

Write a verdict that accepts or rejects the proposal. Include evidence that lets someone reproduce your decision and an exact description of every difference, if there are any. Someone else should be able to tell from your work whether you skipped a combination or evaluated the wrong arrow first.

**For next time**, save the verdict and your predictions for all four blocks. Copy your results into the practice submission. After comparing, mark the first column where you disagree and redo that row. If everything matches, change one letter in a decisive row and explain the new result.

> **Sources for all four blocks.** Adapted from P. D. Magnus, Tim Button, Robert Trueman and Richard Zach, [forall x: Calgary, §5.4, 25–26](https://forallx.openlogicproject.org/html/Ch5.html) and [Chapter 11, A.1–2, D.1, A.5, A.8 and B.4](https://forallx.openlogicproject.org/html/Ch11.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The exercises were rearranged, and variants with converses, a change of connective and a verdict were added.
