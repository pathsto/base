---
original: 32e6825ef726
---
# Choose the threshold for a message filter (97 min)

Without the optional parts, the practice adds up to 97 minutes. Part 1 and a section at the end of part 4 are **optional** and add 33. You can do the rest of the class in full without them.

**Allowed help: none, with paper and an ordinary calculator.** In part 1 you open an article, after writing down your answer. You can take a break between one part and the next.

The messages, the scores, the costs and the rates are **fictional**.

## 1. Optional: which error you'd rather avoid (15 min)

**This part is optional.** If you skip it, you don't see two health examples where it's best to avoid different errors. The first and second readings already say how to decide: go to part 2.

These two situations are summarized from the Spanish Wikipedia. They're examples for thinking about the threshold, not medical advice.

- **A.** A positive result leads to the person having an operation.
- **B.** There's an epidemic, and a positive result leads to the person being isolated, so they don't infect others.

1. For each one, write down which error you most want to avoid, the false positive or the false negative, and whether that pushes the threshold up or down.
2. Open [Sensitivity and specificity](https://en.wikipedia.org/wiki/Sensitivity_and_specificity) and read the first paragraph of “Graphical illustration.” *Sensitive* means it alerts in most of the cases that have what you're looking for. *Specific* means it doesn't alert in most of the ones that don't. Which of the two grows when you raise the threshold? In the graph, that means moving right, toward line B. Compare with what you wrote down.
3. The Spanish edition says that in clinical practice a specificity above 80% is considered good. From what you read in this class, which two facts are missing to know whether that's enough in a given case?

You can skip the rest of the article. If the page doesn't open, answer 1 and 3 and carry on: the rest of the practice doesn't need it.

**To pick up later:** keep your answers.

## 2. Counting with three thresholds (20 min)

A cooperative receives enquiries by message. A filter gives each message a score from 0 to 100: the higher it is, the more it looks like a scam. The rule is **alert if the score is greater than or equal to the threshold**.

To test it, they gathered 10 scams and 10 legitimate messages. Two people read each one and classified it.

| Message | Score | It is |
|---|---|---|
| 1 | 44 | legitimate |
| 2 | 76 | scam |
| 3 | 18 | legitimate |
| 4 | 50 | scam |
| 5 | 61 | legitimate |
| 6 | 30 | scam |
| 7 | 91 | scam |
| 8 | 6 | legitimate |
| 9 | 36 | legitimate |
| 10 | 70 | scam |
| 11 | 25 | legitimate |
| 12 | 58 | scam |
| 13 | 30 | legitimate |
| 14 | 97 | scam |
| 15 | 47 | legitimate |
| 16 | 41 | scam |
| 17 | 12 | legitimate |
| 18 | 83 | scam |
| 19 | 66 | legitimate |
| 20 | 63 | scam |

1. Before counting, write down which of these thresholds looks best to you: 30, 50 or 70.
2. Sort the 20 messages by score, from lowest to highest, and mark the scams.
3. Count the false positives and the false negatives with each threshold. Circle the messages whose score equals one of the three thresholds and write down what happens to them.
4. Check: at each threshold, the scams with an alert plus the scams without one have to add up to 10. The same goes for the legitimate messages. If they don't, look at the ties first.

**To pick up later:** keep the sorted list and the error table.

## 3. Adding the costs (20 min)

| Error | What happens | Extra cost |
|---|---|---|
| False positive | Someone reviews a legitimate message and releases it | 5 minutes |
| False negative | Someone replies to a scam and the consequences have to be fixed | 40 minutes |

1. Work out the cost of each threshold for these 20 messages and choose one.
2. Now the false negative costs 5 minutes, the same as the false positive. Before doing the calculation, write down which way you think the choice moves. Then calculate.
3. Go back to 5 minutes per false positive. How much does a false negative have to cost for 30 and 50 to cost the same?

**To pick up later:** keep the calculations.

## 4. Changing the base rate (27 min)

In the test, half were scams. The inbox gets **10 scams out of every 100 messages**. Go back to the costs of 5 and 40 minutes.

1. Think of 1000 messages in the inbox. How many are scams and how many are legitimate? How many does each scam in the test stand for, and how many does each legitimate message?
2. Work out the cost per 1000 messages with 30, 50 and 70. Choose.
3. Another inbox gets 2 scams out of every 100 messages. Work out the cost per 1000 with 30, 50 and 70. Does the choice change?
4. Write what this calculation assumes about the scores of the messages that arrive.

**To pick up later:** keep both choices.

### Optional: go through all the thresholds (18 min)

**This part is optional.** If you skip it, you compare only the three thresholds given, and you don't know whether there's a better one. What follows always uses given thresholds: go to part 5.

1. Check whether there's a better one among all the thresholds. Start with threshold 6, which alerts for all 20 messages, and work out its cost per 1000. Then move up to the next score on your list. If the message you left behind was legitimate, the cost goes down; if it was a scam, it goes up. By how much in each case? If you leave behind two messages with the same score, add both changes. Finish at 98, which never alerts.
2. Check: when you reach 30, 50 and 70 you have to have the costs you already worked out, and at 98, the cost of missing all 100 scams. If they don't match, review the last message you left behind.

**To pick up later:** keep the list of costs.

## 5. A new case (20 min)

**Fictional** case. A hotel has a sensor that measures how damp the walls are, from 0 to 10. It alerts if the reading is greater than or equal to the threshold. They tested it in 50 bathrooms: 10 had a water leak and 40 didn't.

| Threshold | False positives | False negatives |
|---|---|---|
| 3 | 16 of 40 | 0 of 10 |
| 5 | 6 of 40 | 2 of 10 |
| 7 | 1 of 40 | 6 of 10 |

In the hotel, 4 out of every 100 bathrooms have a leak. Going to look at a bathroom without a leak takes 10 minutes. A leak without an alert ends in a repair that takes 600 minutes more than if it's found in time.

The manager writes: “Leaks are rare, and with 7 there are hardly any false alerts. Let's set it to 7.”

Answer in 120 words at most. Say which of the three thresholds you choose, with the calculation per 1000 bathrooms, what fact would change your choice and what these numbers don't show.

## 6. Compare (10 min)

On the site, paste your tables, your choices and your answer to the manager. Before opening the solution, write down which number you trust least. Then compare.

> **Source:** situations A and B are adapted from [Sensibilidad y especificidad](https://es.wikipedia.org/wiki/Sensibilidad_y_especificidad), by contributors to the Spanish Wikipedia, version of August 12, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and translation. The rest is our own.
