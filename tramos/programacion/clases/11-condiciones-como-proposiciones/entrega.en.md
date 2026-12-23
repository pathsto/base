---
original: 50836511aa4d
---
# The decision you defend

## Back to the three rules (7 min)

Copy your first answer before touching it. Write the three rules as a program with `if`, `elif` and `else`. Predict what comes out with 9, with 4 and with 3, and run it. If you cannot, compare it with the end of this page.

- My first answer said that with 9 … came out. The program shows…
- I thought the rules were read… Now I would say that…
- The test that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

## Present a program and a negation (10 min)

Choose a program from the practice that you wrote or corrected. Attach the predictions you made **before** running it.

- Mark the boundaries. For each one, show what comes out with the exact value and with the one next to it, and which words in the request decide it.
- Choose a condition with `and` or with `or` and write its negation. Show the four-row table and the row that rules out a wrong negation.
- Say whether two branches of your program can be carried out in the same run and what prevents or allows it.

Mark each decision as **backed**, **contradicted** or **without enough proof**. Close with a limit on what you can claim.

## Verification report (8 min)

- I did on my own… I consulted…
- I ran it on… with Python version… If I did not run it, I compared with…
- For each result I expected… I observed… I corrected… This is still not proved…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after testing the three rules

```python
grade = 9
if grade >= 4:
    print("Pass")
elif grade >= 9:
    print("Outstanding")
else:
    print("Retake")
```

| `grade` | `grade >= 4` | `grade >= 9` | Out |
| --- | --- | --- | --- |
| 9 | `True` | not looked at | `Pass` |
| 4 | `True` | not looked at | `Pass` |
| 3 | `False` | `False` | `Retake` |

`Outstanding` does not come out with any grade. The second rule is only reached with less than 4. Whoever expected `Outstanding` with 9 chose the rule that best describes the grade, but the first one that holds wins. For it to come out, the rule with 9 has to go before the one with 4. With that change, 9 gives `Outstanding` and 4 still gives `Pass`.

Our own template, program and criteria.
