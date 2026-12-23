---
original: 4a6307d15c86
---

# Cases to check yourself in Logic and discrete mathematics

Two cases, each with its variant. All of them are **fictional** and none comes from the stage's material.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, on paper or in a file. Proofs are written out in full: if you say them out loud, record yourself and then copy the lines that matter. Keep what you answered. In each answer, write what the definition you use asks for, mark the line where you use each hypothesis and, in the graphs, name the edges you checked.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Compare and tick.** Read “To compare”, which also has the new data for question 5, and tick the [checklist](lista.en.md) with your line or your calculation next to each box.
4. **Another day, the variant.** Without looking at your earlier answers, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. It measures the same things with a different situation: don't expect the same answer.

Each case has five questions, one per criterion. In each one there is a claim that someone takes to be right. Sometimes it holds and sometimes it doesn't: **decide for yourself, and prove it or disprove it**. The fifth has two parts: first you decide and predict, and then, in “To compare”, you look at the data and check.

Set aside between 60 and 90 minutes per case. That is an estimate nobody has tested yet: if it takes you longer, keep going, because time isn't assessed.

**Your proof can be different from the one written here.** “To compare” shows one or two ways. Yours is valid if it covers everything the question claims and each line follows from the previous ones, from a definition or from the data in the case. **Must be there** marks the step where an argument most often breaks: look for it in yours, in other words or with another calculation. If your argument takes another route and is complete, that step may not appear. Finding it isn't enough either if another line doesn't follow.

If a criterion is left at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.en.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed. We haven't tested it in any assistant yet.

**Notation.** It is the one used in the classes: ¬, ∧, ∨, →, ∀ and ∃. “Walk” and “path” have the meaning given in class 12, and the length is the number of edges. Every node is reachable from itself, with length 0.

---

## Case A · Watering the plant nursery

A plant nursery is changing its watering system. The person installing it left a notebook with claims that people want to use in other nurseries too.

1. **The rule.** Over the sections of a nursery, G(x) means “x has drip watering” and A(x), “x has a sprinkler”. The notebook says that this rule holds in any nursery: “If every section has drip watering or a sprinkler, then all the sections have drip watering or all of them have a sprinkler”. Write it with quantifiers, say what would have to happen in a nursery for it to fail, and decide whether it holds in all of them.
2. **The shifts.** Each section is watered in a single shift, so there is a function f from the set S of sections to the set T of shifts. No shift is left without sections: f is surjective. Some sections have fruit trees. A shift is “with fruit trees” if at least one section with fruit trees is watered in it, and “without fruit trees” if none is. The notebook says: “The shifts without fruit trees are exactly the shifts in which some section that has no fruit trees is watered”. Those are two sets of shifts: decide whether each one is always included in the other, for any nursery with f surjective.
3. **The tank.** The level is measured at the end of each day. On day 0 it is 20 cm. On each following day exactly half of the water there was is used, and then 6 cm come in. The notebook says: “The measured level stays above 12 cm every day”. Decide whether it holds for every n ≥ 0, and prove it or disprove it.
4. **The pipes.** These are the edges of the system, in the order of the rows. Each one carries water in one direction only. The names are Spanish words, as in the classes: tanque (tank), bomba (pump), filtro (filter), desagüe (drain), rosales (rose bushes), frutales (fruit trees).

    ```text
    tanque → bomba
    bomba → filtro
    bomba → desagüe
    tanque → filtro
    filtro → rosales
    rosales → frutales
    frutales → filtro
    cactus → rosales
    ```

    Show a path from tanque to frutales and give its length. Then decide: “Every walk from tanque to frutales goes through filtro”. Your argument has to cover the walks that go round in circles too.
5. **The search.** A program is meant to mark exactly the nodes that can be reached from tanque with 3 edges or fewer. You call `buscar(tanque, 0)`, with nothing marked. The second value, `usadas`, is how many edges have been used:

    ```text
    buscar(v, usadas):
        mark v
        if usadas < 3:
            for each edge v → w, in the order of the rows:
                if w isn't marked:
                    buscar(w, usadas + 1)
    ```

    Decide whether you would use it for that and defend your decision with the trace on the system from question 4 or with an argument. Then predict: if the row tanque → filtro becomes the first in the list and the others keep their order, which nodes end up marked, and in what order? Write down the prediction with your reason before reading “To compare”, which has the data.

### To compare (A)

**Data for the changed row.** The program was run with tanque → filtro in the first row. It marked, in this order: tanque, filtro, rosales, frutales, bomba, desagüe. Were you right? Explain the difference or the match and what this data does not show.

- **The rule.** It is ∀x (G(x) ∨ A(x)) → (∀x G(x) ∨ ∀x A(x)). It fails if every section has drip watering or a sprinkler and, at the same time, there is a section without drip watering and there is a section without a sprinkler. It is false. A nursery with two sections is enough: section 1 with drip watering only and section 2 with a sprinkler only. The antecedent is T, because each one has something. ∀x G(x) is F because of section 2 and ∀x A(x) is F because of section 1, so the consequent is F.
  - **Must be there:** a concrete nursery and the value of both parts of the rule in it. Saying “there can be some of each” without showing that both claims in the consequent fail is not enough.
  - **For outstanding:** the converse holds. If all have drip watering, each one has drip watering or a sprinkler, and the same goes if all have a sprinkler.
- **The shifts.** One inclusion always holds and the other doesn't, so “exactly” is false.
  - It holds that every shift without fruit trees waters some section that has no fruit trees. Let t be a shift without fruit trees. Since f is surjective, there is a section s with f(s) = t. If s had fruit trees, t would be a shift with fruit trees; so s has none.
  - The other one doesn't hold: a shift can water one section with fruit trees and another without. For example, S = {1, 2, 3}, T = {a, b}, f(1) = a, f(2) = a and f(3) = b, with fruit trees only in 1. f is surjective and in shift a section 2 is watered, which has no fruit trees, but a is a shift with fruit trees.
  - **Must be there:** in the first one, the line that gets the section s from f being surjective; in the second one, a shift with sections of both kinds and the check that your f meets what was asked.
  - **For outstanding:** without surjectivity the first one doesn't hold either. A shift with no sections is “without fruit trees” and waters none.
- **The tank.** It holds. Let xₙ be the level on day n: x₀ = 20 and xₙ₊₁ = xₙ/2 + 6. P(n) says xₙ > 12.
  - Base case: x₀ = 20 > 12.
  - Step: let k ≥ 0 and assume xₖ > 12. Then xₖ/2 > 6 and xₖ₊₁ = xₖ/2 + 6 > 12.
  - Another way: prove by induction that xₙ = 12 + 8/2ⁿ and note that 8/2ⁿ > 0.
  - Another way: if it failed, there would be a first day n with xₙ ≤ 12. It isn't day 0, so xₙ₋₁ = 2(xₙ − 6) ≤ 12 and it would have failed earlier. Contradiction.
  - The first levels are 20, 16, 14, 13 and 12.5. Getting closer to 12 disproves nothing: none of them reaches it.
  - **Must be there:** an argument that covers every day: the step for an arbitrary k with the hypothesis xₖ > 12 used in some line, the formula proved, or the contradiction from the first day that fails. Checking a few days, or saying that it drops less each time, is not enough.
  - **For outstanding:** the 6 matters. If 5 cm came in, the level would be 20, 15, 12.5 and 11.25, and the claim would fail on day 3.
- **The pipes.** One path is tanque → filtro → rosales → frutales, of length 3. tanque → bomba → filtro → rosales → frutales, of length 4, works too. The claim holds.
  - Let R = {tanque, bomba, desagüe}. The edges leaving nodes of R are tanque → bomba, bomba → filtro, bomba → desagüe and tanque → filtro. The ones that don't end in R end at filtro. A walk from tanque to frutales starts in R and ends outside, so at some point it leaves R for the first time, and that step arrives at filtro.
  - Another way: go backwards. The only edge into frutales comes from rosales. The edges into rosales come from filtro and from cactus. None goes into cactus, so a walk that starts at tanque doesn't go through cactus and must have entered rosales from filtro.
  - **Must be there:** an argument about any walk, based on the edges you checked. Listing the two paths is not enough: there are infinitely many walks.
  - **For outstanding:** one new edge would change the verdict, for example desagüe → rosales, bomba → rosales or tanque → cactus.
- **The search.** It doesn't work for that. Trace: `buscar(tanque, 0)`, `buscar(bomba, 1)`, `buscar(filtro, 2)`, `buscar(rosales, 3)`, which no longer looks at edges; it goes back to bomba, `buscar(desagüe, 2)`, which has no edges; it goes back to tanque and skips filtro, which is marked. It marks tanque, bomba, filtro, rosales and desagüe. frutales is missing, and it can be reached with 3 edges through filtro. filtro was marked at the end of a walk of 2 edges, and from there it was no longer possible to get to frutales.
  - With the row changed, filtro is visited with 1 edge used, rosales with 2 and frutales with 3. Then bomba, and desagüe. It marks the six nodes that are 3 edges away or fewer.
  - **Must be there:** a node that is 3 edges away or fewer and is left unmarked (here, frutales, or one in another system you give in full), with the trace or the reason; and your prediction written before the data, even if it was wrong.
  - **For outstanding:** getting it right this time doesn't fix the program. The result depends on the order of the rows, and one other order is enough to make it fail. What does always hold is that no marked node is more than 3 edges away.

---

## Case A2 · Variant (another day)

A hospital sends samples and medicines in capsules that travel through pneumatic tubes. The person who maintains the network left claims that people want to use in other hospitals too.

1. **The rule.** Over the capsules in a shipment, U(x) means “x is urgent” and D(x), “x is delicate”. The note says: “If no urgent capsule is delicate and there is at least one urgent capsule, then not all the capsules are delicate”. Write it with quantifiers, say what would have to happen in a shipment for it to fail, and decide whether it holds in all of them.
2. **The priorities.** “x arrived before y” and “x weighs less than y” are two relations between the capsules that are waiting, and both are transitive. The note proposes: “x has priority over y if x arrived before y or x weighs less than y. Since both relations are transitive, priority is too”. Decide whether priority is transitive in any queue. Then decide the same if “or” is changed to “and”.
3. **The pressure.** A pressure is measured every hour. Measurement 1 gives 10 and measurement 2 gives 16. From the third on, each one is the average of the two before it. The note says: “All the measurements stay between 10 and 16, both included”. Decide whether it holds for every n ≥ 1, and prove it or disprove it.
4. **The network.** These are the edges, in the order of the rows. The names are Spanish words: guardia (emergency room), laboratorio (laboratory), central (hub), quirófano (operating theatre), archivo (records), farmacia (pharmacy), depósito (storeroom), cocina (kitchen).

    ```text
    guardia → laboratorio
    laboratorio → central
    central → quirófano
    central → archivo
    quirófano → laboratorio
    farmacia → central
    depósito → farmacia
    depósito → archivo
    cocina → depósito
    ```

    Show a path from guardia to archivo and give its length. Then read the note: “Every walk from guardia to farmacia goes through central. That's why a capsule can go from guardia to farmacia if it is sent through central”. Decide whether the first sentence is true and whether the second one is.
5. **The search.** A program searches from two sources without erasing the marks in between:

    ```text
    buscar(v):
        mark v
        for each edge v → w, in the order of the rows:
            if w isn't marked:
                padre(w) ← v
                buscar(w)

    buscar(guardia)
    if depósito isn't marked:
        buscar(depósito)
    ```

    The note says that at the end exactly the stations that can be reached from guardia or from depósito are marked, and that this holds in any network with those two stations. Decide whether you would use it for that and defend your decision with an argument. Then predict, for the network in question 4: if the search starts from depósito and then goes from guardia, do the marked stations change? Do the total number of calls to `buscar` and the total number of edges looked at change? Write the numbers for both orders, with your reason, before reading “To compare”.

### To compare (A2)

**Data for the two orders.** The program was run in both orders. Both times it marked the same 7 stations, with 7 calls and 8 edges looked at in total. Were you right? Explain the difference or the match and what this data does not show.

- **The rule.** It is (∀x (U(x) → ¬D(x)) ∧ ∃x U(x)) → ¬∀x D(x). It fails if no urgent capsule is delicate, there is an urgent one and all of them are delicate. It holds in every shipment. Let c be an urgent capsule, which exists by the second part. By the first part, c isn't delicate. So not all of them are delicate.
  - Another way: if all were delicate, the urgent one that exists would be urgent and delicate, against the first part.
  - **Must be there:** the urgent capsule that exists by hypothesis, and the first part applied to that same capsule, directly or to reach a contradiction.
  - **For outstanding:** without “there is at least one urgent capsule” it no longer holds. In a shipment with a single capsule, delicate and not urgent, the first part holds because the antecedent is false, and all of them are delicate.
- **The priorities.** With “or”, it isn't always transitive. Three capsules are enough:

    | Capsule | Order of arrival | Weight |
    |---|---|---|
    | a | 2 | 3 |
    | b | 3 | 1 |
    | c | 1 | 2 |

  - a has priority over b because it arrived earlier, and b over c because it weighs less. But a doesn't have priority over c: it arrived later and weighs more.
  - Another way, with two capsules: a arrived before b and b weighs less than a. a has priority over b and b over a, but a doesn't have priority over itself.
  - With “and”, it is always transitive. If a arrived before b and weighs less, and b arrived before c and weighs less, then a arrived before c, by the transitivity of the first relation, and weighs less than c, by that of the second.
  - **Must be there:** in the first one, two priorities in a row that hold and the two reasons why the one transitivity asks for is missing; in the second one, arbitrary elements and each transitivity used separately.
  - **For outstanding:** with “and”, both transitivities are needed. If a, b and c arrived in that order and the second relation were just {(a, b), (b, c)}, priority would be {(a, b), (b, c)}: it is missing (a, c).
- **The pressure.** It holds. Let p₁ = 10, p₂ = 16 and pₙ = (pₙ₋₁ + pₙ₋₂)/2 for n ≥ 3.
  - Base cases: 10 and 16 are between 10 and 16.
  - Step: let k ≥ 2 and assume that p₁, …, pₖ are between 10 and 16. The sum pₖ + pₖ₋₁ is between 20 and 32, so pₖ₊₁, which is half of it, is between 10 and 16.
  - Another way: prove the formula pₙ = 14 − 4 · (−1/2)ⁿ⁻¹. The part that changes goes from −4 to 2, so pₙ is between 10 and 16.
  - The first ones are 10, 16, 13, 14.5 and 13.75.
  - **Must be there:** the two base cases and a hypothesis that covers the **two** previous measurements, or the formula proved and why it keeps everything between 10 and 16. With the hypothesis only about pₖ, nothing is known about pₖ₋₁.
  - **For outstanding:** the 10 and the 16 could be other numbers. The same step proves that all of them stay between the smaller and the larger of the first two.
- **The network.** One path is guardia → laboratorio → central → archivo, of length 3. The first sentence is true and the second is false.
  - Let C = {guardia, laboratorio, central, quirófano, archivo}. The edges leaving nodes of C are guardia → laboratorio, laboratorio → central, central → quirófano, central → archivo and quirófano → laboratorio. All of them end in C, so no edge leaves C. A walk that starts at guardia never leaves C, and farmacia isn't in C.
  - Since there is no walk from guardia to farmacia, “every walk from guardia to farmacia goes through central” has no counterexample: it is true without any such walk existing. That's why it doesn't let you conclude that farmacia can be reached.
  - **Must be there:** a set with guardia and without farmacia that no edge leaves, or the full search from guardia with all its edges looked at; and that the first sentence doesn't claim that there is a walk. That the only edge into farmacia comes from depósito also works, if you keep going backwards until you show that only cocina goes to depósito and nothing goes to cocina.
  - **For outstanding:** one new edge would change the verdict, for example central → farmacia or archivo → depósito.
- **The search.** It works for that, in any network. There are two things to show.
  - Everything marked can be reached from one of the two: each new call comes from a source or follows an edge from a marked node.
  - Everything that can be reached ends up marked. Both sources end up marked. Suppose there is a walk from one of them to an unmarked station, and let w be the first unmarked one on the walk. It isn't the source, so it has a previous one, v, which is marked. The call `buscar(v)`, whether in the first search or in the second, looked at the edge v → w. If w wasn't marked, it marked it at that moment. Contradiction.
  - From guardia there are 5 calls and 5 edges looked at; depósito adds 2 calls (depósito and farmacia) and 3 edges. In the other order, depósito makes 6 calls and looks at 7 edges, and guardia adds 1 and 1. The totals are 7 and 8 because each marked station gets a single call and its list is looked at only once.
  - **Must be there:** that everything marked can be reached from one of the two sources; that the second search loses nothing by skipping what is already marked, because the list of each marked node is looked at in full; and your prediction written before the data.
  - **For outstanding:** the data is from one network and two orders, so it doesn't prove that it holds in any network: the argument does that. Also, the marks don't say which of the two sources a station can be reached from.

---

## Case B · The board game

A group is testing a board game and its app. The person who wrote the app defends several claims about the game.

1. **The rule.** R means “the card is red”, A, “the card is an ace” and N, “you roll again”. The rulebook says (R ∨ A) → N. The app uses (R → N) ∨ (A → N). The person who wrote it claims: “They say the same thing: I only distributed the arrow”. Write when each one fails and decide whether they are equivalent.
2. **The cards.** “x beats y” is a relation Q on the set of cards in the game. The app defines another one: “x beats z on the rebound” if there is a card y with x Q y and y Q z. The person who wrote it claims two things, for any set of cards: (i) “if ‘beats’ is transitive, ‘beats on the rebound’ is too” and (ii) “if ‘beats on the rebound’ is transitive, ‘beats’ is too”. Decide each one.
3. **The round board.** A circular board has 7 squares, numbered 0 to 6. The piece starts on 0. On turn 1 it moves forward 1 square; on turn 2, 2; on turn n it moves n, and after 6 comes 0 again. The app played 20 turns and the person who wrote it claims: “The piece never ends a turn on 2, 4 or 5”. Decide whether it holds for every n ≥ 1, and prove it or disprove it.
4. **The map.** The other board is a map. These are its passages, one-way only, in the order of the rows. The names are Spanish words: faro (lighthouse), muelle (pier), bosque (forest), cueva (cave), mina (mine), puente (bridge).

    ```text
    faro → muelle
    muelle → bosque
    bosque → faro
    faro → cueva
    cueva → mina
    mina → puente
    puente → faro
    ```

    Show a path from muelle to mina and give its length. Then decide: “From any place you can reach any other”. Your argument has to cover all the pairs.
5. **The search.** To explore any map, the app uses this program, without marks. It starts with `buscar(faro, none)`. The second value, `desde`, is the place it comes from:

    ```text
    buscar(v, desde):
        for each passage v → w, in the order of the rows:
            if w is different from desde:
                buscar(w, v)
    ```

    The person who wrote it claims: “It always terminates, because it never goes back to the place it has just come from”. Decide whether you would use it and defend your decision with the trace on the map from question 4 or with an argument. Then predict what happens if the map is replaced by this one, with two-way passages: does it terminate? How many calls to `buscar` does it make? Write down the prediction with your reason before reading “To compare”.

    ```text
    faro → muelle
    muelle → faro
    muelle → bosque
    bosque → muelle
    muelle → cueva
    cueva → muelle
    ```

### To compare (B)

**Data for the new map.** The program was run on the two-way map. It terminated after 4 calls, in this order: faro, muelle, bosque, cueva. Were you right? Explain the difference or the match and what this data does not show.

- **The rule.** They aren't equivalent. The rulebook's rule fails when the card is red or an ace and you don't roll again: (R ∨ A) ∧ ¬N. The app's fails only if both parts fail: R ∧ A ∧ ¬N. With a red card that isn't an ace, and without rolling again (R = T, A = F, N = F), the rulebook's gives F. The app's gives T, because A → N has a false antecedent.
  - **Must be there:** a row in which they give different values, with the value of both formulas worked out.
  - **For outstanding:** there are exactly two such rows, TFF and FTF, and in both the rulebook's rule fails and the app's doesn't. If the rulebook's is met, the app's is met; the other way round, no. A rule equivalent to the rulebook's is (R → N) ∧ (A → N).
- **The cards.** (i) holds and (ii) doesn't.
  - (i) Suppose Q is transitive, x beats y on the rebound and y beats z on the rebound. There are cards u and v with x Q u, u Q y, y Q v and v Q z. Since Q is transitive, x Q y and y Q z. So x beats z on the rebound, with y in the middle. Another way: Q being transitive is Q ∘ Q ⊆ Q, and then (Q ∘ Q) ∘ (Q ∘ Q) ⊆ Q ∘ Q.
  - (ii) With three cards, Q = {(a, b), (b, c)}. The only rebound pair is (a, c). That relation is transitive, because it has no two pairs in a row. Q isn't: it has (a, b) and (b, c), and it is missing (a, c).
  - **Must be there:** in (i), the cards in the middle of each rebound and the use of Q being transitive to show that one same card is in the middle between x and z: x beats that card and that card beats z. Card y works, and so do u and v. x Q z alone is not enough. The complete calculation with sets also counts; in (ii), the pairs in Q, the rebound pairs and the missing pair.
  - **For outstanding:** in (i) the hypothesis can't be dropped. With Q = {(a, b), (b, c), (c, d), (d, e)}, the rebound pairs are (a, c), (b, d) and (c, e), and (a, e) is missing.
- **The round board.** It holds, but the 20 turns alone don't prove it. After turn n, the piece is on the remainder of 1 + 2 + ⋯ + n divided by 7.
  - The next seven turns add up to (n + 1) + (n + 2) + ⋯ + (n + 7) = 7n + 28 = 7(n + 4), a multiple of 7. So the position after turn n + 7 is the same as after turn n.
  - The positions after turns 1 to 7 are 1, 3, 6, 3, 1, 0 and 0. None is 2, 4 or 5. By strong induction with those seven base cases, no position is.
  - Another way: go through the seven classes of n modulo 7. Modulo 7, 4 · 2 ≡ 1, so the position is ≡ 4 · n(n + 1). For n ≡ 0, 1, 2, 3, 4, 5 and 6 it gives 0, 1, 3, 6, 3, 1 and 0.
  - **Must be there:** why the positions repeat every seven turns, with the first seven worked out; or the seven classes of n modulo 7, with their calculations and why they are enough; or another argument that covers every n. “You can see that it repeats” over 20 turns is not enough.
  - **For outstanding:** it depends on the 7. On a board with 8 squares, the positions after turns 0 to 7 are 0, 1, 3, 6, 2, 7, 5 and 4: all of them appear.
- **The map.** One path is muelle → bosque → faro → cueva → mina, of length 4. The claim holds.
  - From each place you can reach faro: muelle → bosque → faro and cueva → mina → puente → faro go through all the others. And from faro you can reach each one: faro → muelle → bosque and faro → cueva → mina → puente. To go from a place x to another y, you go from x to faro and from faro to y.
  - Another way: the walk faro → muelle → bosque → faro → cueva → mina → puente → faro goes through all of them and comes back to the start. Going round twice, after any place any other one appears.
  - **Must be there:** something that covers all the pairs: going through faro, with the way in from all of them and the way out to all of them; a closed walk that includes them all; or the six searches. Showing some pairs, or only that all of them can be reached from faro, is not enough.
  - **For outstanding:** if any of the seven passages is closed, it no longer holds. For example, without mina → puente you can't leave {cueva, mina} or reach puente.
- **The search.** It doesn't always terminate. On the map from question 4: faro, muelle, bosque, faro. In that second call to faro it comes from bosque, and muelle is different from bosque, so it calls muelle from faro again, just as at the start, and keeps going round the same loop. Not going back to the previous place prevents going back and forth along a passage, but it doesn't prevent a cycle of three.
  - On the two-way map: `buscar(faro, none)` calls muelle; from muelle, faro is skipped and bosque and cueva are called; in each of them, the only passage goes back to muelle and is skipped. That's 4 calls and it terminates.
  - **Must be there:** a loop that repeats, with the places named and no step going back to the previous one, on this map or on another one you give in full, or the argument that it gets to a call identical to another one that hasn't finished yet; and your prediction written before the data. Saying that there are no marks is not enough: the new map has none either and it terminates.
  - **For outstanding:** terminating on this map doesn't fix the program: the other one is still a counterexample. With the marks from class 13, it terminates on any finite map.

---

## Case B2 · Variant (another day)

At a summer camp there are rules, games and trails. The people who run it are discussing several claims and ask you to check them.

1. **The rule.** L means “it's raining”, A, “the alarm bell rings” and G, “we go to the big tent”. The rulebook says (L ∧ A) → G. Someone rewrote it as (L → G) ∨ (A → G) and another person protests: “That changed the meaning: the new one is satisfied if one of the two holds, so it asks for less”. Write when each one fails and decide whether they are equivalent.
2. **The gifts.** In a game, each person in the group P gives a gift to a single person in the group: f(x) is the one who receives x's gift. The only rule is this: if x gives to y, then y gives to x. That is, f(f(x)) = x for every x. Two things are claimed, for any finite group: (i) “this way each person receives exactly one gift” and (ii) “if each person receives exactly one gift, then the rule was followed”. Decide each one and name which property of f “receives exactly one gift” asks for.
3. **The tokens.** Two teams start with 1 token each. In each round, the red team multiplies its tokens by 5 and the blue team adds 4 to its own. Someone claims: “After any number of rounds, the difference between red and blue is a multiple of 16”. Decide whether it holds for every n ≥ 0 rounds, and prove it or disprove it.
4. **The trails.** They are one-way only. These are the edges, in the order of the rows. The names are Spanish words: arco (arch), río (river), loma (hill), fogón (campfire), cabaña (cabin), mirador (lookout).

    ```text
    arco → río
    arco → loma
    río → fogón
    loma → fogón
    loma → arco
    fogón → cabaña
    cabaña → mirador
    mirador → fogón
    ```

    Show a path from arco to mirador and give its length. Then decide: “A trail leaves every post and a trail arrives at every post, so from any post you can reach any other”. Say whether the reason given holds and whether the conclusion holds.
5. **The search.** A program goes over the trails and sounds an alarm each time it looks at an edge that goes to a marked post:

    ```text
    buscar(v):
        mark v
        for each edge v → w, in the order of the rows:
            if w is marked:
                sound the alarm
            else:
                buscar(w)
    ```

    It starts with `buscar(arco)`, with nothing marked. Two things are claimed, for any network of trails: (i) “if the alarm sounds, there is a cycle” and (ii) “if the alarm doesn't sound, no post that can be reached from arco is on a cycle”. Decide each one and defend your decision with a network or with an argument. Then predict: if loma → arco and mirador → fogón are closed, how many times does the alarm sound? Is there any cycle left? Write down the prediction with your reason before reading “To compare”.

### To compare (B2)

**Data for the closed trails.** The program was run without loma → arco or mirador → fogón. It visited arco, río, fogón, cabaña, mirador and loma, and the alarm sounded once, when it looked at loma → fogón. Were you right? Explain the difference or the match and what this data does not show.

- **The rule.** They are equivalent. The rulebook's rule fails only when it's raining, the bell rings and we don't go to the tent: L = T, A = T, G = F. The new one is a disjunction: it fails only if L → G and A → G both fail, and that requires L = T, A = T and G = F. They fail in the same row, so in the other seven both give T.
  - Another way: the table with eight rows, with the two columns the same. Also with equivalences: both are ¬L ∨ ¬A ∨ G.
  - **Must be there:** the eight rows covered, with the table, with the argument about when each one fails, or with equivalences step by step. One row in which they match doesn't prove the equivalence.
  - **For outstanding:** if the rulebook said (L ∨ A) → G, the new one wouldn't be equivalent. With L = T, A = F and G = F, that rule gives F and the new one gives T.
- **The gifts.** “Receives exactly one gift” asks for f to be bijective. (i) holds and (ii) doesn't.
  - (i) Injective: if f(x) = f(y), applying f to both sides gives f(f(x)) = f(f(y)), that is, x = y. Nobody receives two. Surjective: given a person y, the person f(y) gives to f(f(y)) = y. Nobody is left without a gift. Another way: if (x, y) ∈ f, then (y, x) ∈ f. So f⁻¹ = f, which is a function, and a function whose inverse is a function is bijective.
  - (ii) Three people in a circle: f(a) = b, f(b) = c and f(c) = a. Each one receives exactly one gift, but f(f(a)) = c, which isn't a.
  - **Must be there:** in (i), that nobody receives two and nobody is left without a gift, using f(f(x)) = x, or that f is its own inverse and is therefore bijective; in (ii), a complete f, that each person receives one, and an x with f(f(x)) ≠ x. In a finite group, proving one half of (i) is enough if you say why: with as many gifts as people, one half gives the other.
  - **For outstanding:** without the rule, (i) can't be guaranteed. With f(a) = b, f(b) = a and f(c) = a, a receives two gifts and c none: f(f(c)) = c fails.
- **The tokens.** It holds. After n rounds, red has 5ⁿ and blue, 4n + 1. We have to see that 5ⁿ − 4n − 1 is a multiple of 16.
  - Base case: with n = 0, 1 − 0 − 1 = 0 = 16 · 0.
  - Step: let k ≥ 0 and assume 5ᵏ − 4k − 1 = 16j, with j an integer. Then 5ᵏ = 16j + 4k + 1 and 5ᵏ⁺¹ − 4(k + 1) − 1 = 5(16j + 4k + 1) − 4k − 5 = 80j + 16k = 16(5j + k).
  - Another way: 5ᵏ⁺¹ − 5ᵏ = 4 · 5ᵏ, so the difference grows by 4 · 5ᵏ − 4 = 4(5ᵏ − 1). Since 5 ≡ 1 (mod 4), 5ᵏ − 1 is a multiple of 4 and what it grows by is a multiple of 16.
  - Another way: modulo 16, 5⁴ = 625 ≡ 1, so the powers of 5 repeat every four: 1, 5, 9 and 13. And 4n + 1 gives 1, 5, 9 and 13 and also repeats every four, because 4(n + 4) ≡ 4n.
  - The first differences are 0, 0, 16, 112 and 608.
  - **Must be there:** the step for an arbitrary k, with the line in which the hypothesis is used and the 16 in plain sight as a factor; or the four classes of n modulo 4 and why they are enough; or another argument that covers every n. Five rounds worked out are not a proof.
  - **For outstanding:** the argument uses that blue adds 4. If it added 3, after one round the difference would be 5 − 4 = 1, which isn't a multiple of 16.
- **The trails.** One path is arco → río → fogón → cabaña → mirador, of length 4; through loma it is also 4. The reason holds and the conclusion doesn't.
  - The reason: arco, río, loma, fogón, cabaña and mirador all appear on the left and on the right of some edge.
  - The conclusion fails: let C = {fogón, cabaña, mirador}. The edges leaving nodes of C are fogón → cabaña, cabaña → mirador and mirador → fogón. All of them end in C, so no edge leaves C. From fogón you can't reach arco, for example.
  - Another way, going backwards: the only edge into arco comes from loma, and the only one into loma comes from arco. No other post reaches those two.
  - **Must be there:** the decision about the reason given, with the six posts checked; two named posts and the set that no edge leaves, the full search from the first one, or the backwards argument until no new posts appear. “I couldn't find a way” is not enough.
  - **For outstanding:** one new edge would make the conclusion true, for example mirador → loma or fogón → arco. Why isn't mirador → río enough?
- **The search.** (i) is false and (ii) holds.
  - (i) A network with no cycles and two paths that meet is enough: arco → río, arco → loma, río → fogón and loma → fogón. When it looks at loma → fogón, fogón is already marked and the alarm sounds. The data shows the same: it sounded once and there is no cycle left.
  - (ii) Proof: suppose a post that can be reached from arco is on a cycle. Then all the posts on the cycle can be reached, and the search marks them all. Let v be the first one on the cycle to be marked and let u be the one before v on the cycle, the one with the edge u → v. When `buscar(u)` looks at that edge, v is already marked, and the alarm sounds. So, if it doesn't sound, there is no such cycle. Another way: if it doesn't sound, each edge looked at goes to a post that is marked later. In a cycle of reachable posts, each one would be marked after the previous one, and the first one after itself.
  - Before the trails were closed, it sounded three times: at mirador → fogón, at loma → fogón and at loma → arco.
  - **Must be there:** in (i), a network with no cycles and the edge that sets off the alarm; in (ii), why an edge of the cycle goes to a post that is already marked, or why without an alarm the order in which posts are marked rules out a cycle; and your prediction written before the data.
  - **For outstanding:** the data disproves (i), but it doesn't prove (ii): it is a single network, and the alarm sounded there.
