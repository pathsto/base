---
original: 91ef281b958f
---
# The report you sign

## Back to the park (7 min)

Copy your first answer before touching it. Write the tests you would choose now, with the expected result and the sentence of the request that decides it. Then compare with the end of this page.

- At first I chose the ages… Now I would choose…
- I thought that to approve the program you needed… Now I would say that…
- The test that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

## Present your tests (10 min)

Use your library tests, from part 4. Attach the ones you wrote **before** the program.

- Show the two boundaries in the request and which cases surround them.
- Choose a test. Say which wrong program it uncovers and what that program would return.
- Show a test that uncovered nothing. Would you leave it? Why?
- If any test did not match, tell what the request said and what you corrected: the program or the test.

Mark each claim as **contradicted by a counterexample**, **checked in these cases** or **untested**. Close with what you cannot claim.

## Verification report (8 min)

- I did on my own… I consulted…
- I ran it on… with Python version… If I did not run it, I compared with…
- For each test I expected… because the request says… I observed… I corrected… This is still not proved…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after writing yours

This program passes the three tests in the message: 8, 30 and 70 years.

```python
def ticket(age):
    if age < 12:
        return 500
    if age <= 65:
        return 1000
    return 0
print(ticket(8), ticket(30), ticket(70))
print(ticket(11), ticket(12))
print(ticket(64), ticket(65), ticket(66))
```

| Age | Sentence of the request | Expected | Returns |
| --- | --- | --- | --- |
| 11 | under 12 | 500 | 500 |
| 12 | from 12 to 64 | 1000 | 1000 |
| 64 | from 12 to 64 | 1000 | 1000 |
| 65 | from 65 up | 0 | 1000 |
| 66 | from 65 up | 0 | 0 |

The counterexample is 65. Four ages are enough to surround the two changes: 11, 12, 64 and 65. No result from four ages lets you say “it is right for all of them”. Another choice is also valid if each age looks for a different mistake and you say what you left out.

Our own template, program and criteria.
