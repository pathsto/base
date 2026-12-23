---
original: d62e9d069beb
---
# The path you defend

## Back to the five orders (7 min)

Copy your first answer before touching it. Turn the sheet into LMC instructions **exactly as it was written**, without improving it. Use `DAT` for the 4 and for the 1. Work out its complete table and then check it.

- My first answer said that … went out. The table shows…
- The row that changed my decision was… If I kept my answer, this part of my justification changed… I would review it if…

## Present two trips (10 min)

From the practice, choose a single program that allows it. Attach two tables you made **before** using the simulator: one where the conditional branch is taken the first time it is read and another where it is not.

- Mark the row where they separate and the PC that shows it in the simulator.
- If there was a difference with the simulator, point to the first one and write what you had understood.
- Say what makes the program stop, what brings it closer to that way out and with which inputs you can claim that it stops. If it depends on whoever writes the input, make that clear.

Mark each decision as **backed**, **contradicted** or **without enough proof**. Close with a limit on what you can claim.

## Verification report (8 min)

- I did on my own… I consulted…
- For each result I expected… I checked it with… I observed… I corrected… This is still not proved…
- If I could not open the simulator, I compared with…
- If I received help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Do not include conversations or personal data.

## To compare after testing the five orders

One possible translation is `LDA 10`, `SUB 11`, `BRP 01`, `OUT`, `HLT`, with `DAT 4` in 10 and `DAT 1` in 11. Line 01 leaves 3, 2, 1, 0 and −1. With 0 the branch is still taken, so one more subtraction is done. −1 goes out and the subtraction is carried out five times.

The program reaches `HLT`, but it does not meet the request to say “zero”. I would not hand it over. Whoever expected 0 thought of the output that was wanted and not of the written condition, which includes 0. Counting four subtractions forgets the one that gives the negative number.

Our own template and criteria.

The machine and its instructions are adapted from Wikipedia contributors, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own program and tests.
