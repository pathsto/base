---
original: 739fcac32512
---
# The table you defend

## Back to the office (7 min)

Copy your first answer before touching it. Turn it into LMC instructions without improving it. If your orders are not enough, leave the gap and say what is missing. Work out its table with two pairs: 40 and 15, and then 15 and 40.

- My first orders said… Now I would hand over…
- The row that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

## Present two programs (10 min)

From the practice, choose one program that does the job and one that loses a number or promises too much. For each one attach the numbered program with its `DAT` rows, the table you made **before** using the simulator and the comparison.

- Mark the first row that differed, if there was one, and write what you had understood.
- For the one that does the job, say which inputs it holds for and which part of the table with letters supports it.
- For the one that fails, point to the row where the number is lost or where the promise no longer holds.

Mark each decision as **backed**, **contradicted** or **without enough proof**. Close with a limit on what you can claim.

## Verification report (8 min)

- I did on my own… I consulted…
- For each result I expected… I checked it with… I observed… I corrected… This is still not proved…
- If I could not open the simulator, I compared with…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after testing your first orders

One possible answer is to store both numbers and then load the first one again: `INP`, `STA 20`, `INP`, `STA 21`, `LDA 20`, `SUB 21`, `OUT`, `HLT`, with `DAT 0` in 20 and in 21. With 40 and 15, 25 goes out. With 15 and 40, −25 goes out: it also does the job, because the request was the first minus the second.

Storing only the first number and subtracting it from the second, as in the meter program, gives −25 with 40 and 15: it is the subtraction the other way round. Orders that receive the second number without having stored the first cannot do the job, because the first was erased from the calculator.

Our own template and criteria.

The machine, its cycle and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own program and tests.
