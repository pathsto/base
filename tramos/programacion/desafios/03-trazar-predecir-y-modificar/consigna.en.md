---
original: e35ee3eb7c1e
---

You get two short programs, one for Little Man Computer and one in Python. Both work in some tests and do not meet their request. You follow them by hand, predict where they fail and modify them.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Parts 1, 2 and 3, the ones about the machine, use classes 8 and 9, to go deeper: you can skip them. Do part 4, the Python one, which is objective 4. This page calls it “essential” and calls the other one “full”.
-->

- **Allowed help: documentation.** Classes 8 to 11, their instruction tables and the [Python tutorial](https://docs.python.org/3.14/tutorial/controlflow.html#if-statements) are fine. Parts 1 and 2 are done on paper, without a simulator. The assistant is optional and only comes in once you have finished.
- **Where to test.** After predicting, you can use the [LMC simulator](https://wellingborough.github.io/LMC/LMC0.3.html) and [Python Tutor](https://pythontutor.com/visualize.html). Both are free, with no account and nothing to install. If they do not open, paper is enough.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. A cable car has cabins for 5 people.

### The machine program

How many people there are comes in, a whole number from 0 to 999. **A single number has to come out: the smallest number of cabins that is enough to carry them all**, and the machine has to stop. With 8 people, 2 cabins are needed. With 0 people, 0.

Someone handed in this program. They tested it with 8 and with 13, and it worked.

```
00  INP
01  STA 20
02  LDA 21
03  ADD 22
04  STA 21
05  LDA 20
06  SUB 23
07  STA 20
08  BRP 02
09  LDA 21
10  OUT
11  HLT
20  DAT 0
21  DAT 0
22  DAT 1
23  DAT 5
```

Mailbox 20 holds the people still to be carried, 21 counts the cabins, 22 has a 1 and 23, the places in each cabin.

### The Python program

A sign tells the cabin at the platform whether to go or wait. What comes in is how many people are inside, a whole number from 0 to 5, and how many minutes it has been waiting, a whole number from 0 up.

- **`Go`,** if the cabin is full, or if it has waited 10 minutes or more and there is at least one person.
- **`Wait`,** in any other case.

Someone handed in this program. It also fails with some inputs.

```python
people = int(input("People: "))
wait = int(input("Wait: "))
if people < 5 and wait < 10:
    print("Wait")
else:
    print("Go")
```

## What to do

**1. Follow the machine.** Make the complete table of the machine program when **8** comes in, up to `HLT`. One row per instruction, with five columns: PC, instruction, accumulator, memory that changes and what comes in or goes out. For each `BRP`, write “jumps” or “does not jump”.

**2. Predict where it fails.** Write **all** the inputs from 0 to 30 for which that program does not show what was requested, and what it shows for each one. Explain why it fails with those and not with the others. Name the line where it is decided and what the accumulator holds there.

**3. Modify the machine program.** Hand in one that meets the request for any whole number from 0 to 999. You can change, add or remove lines, or start from scratch. Each data mailbox you use has to have its `DAT`.

**4. Predict and modify in Python.** There are two things to do:

- Complete this table with the program **you got**, without running it: what each condition gives, what comes out and what the sign asks for.

| `people` | `wait` | `people < 5` | `wait < 10` | Comes out | The sign asks for |
| --- | --- | --- | --- | --- | --- |
| 5 | 0 | | | | |
| 3 | 10 | | | | |
| 4 | 9 | | | | |
| 0 | 15 | | | | |

- Change **only line 3** so that the program works for all the allowed inputs. The other five lines stay the same.

## What you hand in

A single text with the four parts numbered<!-- con-niveles , or only part 4 if you did the essential version-->. The table in part 1 can have one row per line, with commas: `00, INP, 8, , 8 comes in`. Write the machine program out in full. For the Python one, line 3 is enough.

## Check your work

When you finish, open “Compare your solution”, further down this page. It has the complete table, the inputs that fail, two programs that work and tests for yours. You do not need an assistant. If you want one to review your work, do that before you open it: see the end of this section.

1. **Compare one part at a time.** Each one says when its objective is “achieved”.
2. **Look in your work for the detail that shows it** and check it. You check a row of the table with classes 8 and 9: what that instruction does with the accumulator from the row above. Also in the simulator, with *Next*.
3. **Fix whatever is missing** and compare again.

<!-- con-niveles **It is complete when the objectives of your version are “achieved” and you have checked one case of each.** That means all four in the full version, and objective 4 in the essential one.--><!-- sin-niveles -->**It is complete when all four objectives are “achieved” and you have checked one case of each.**<!-- /sin-niveles --> You decide. There is no averaging: if one is “not yet”, fix that part.

### If you want help from an assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles - **Fill in the line “Version I did”,** near the top of the text, before you send it.-->
- **When it asks for your work,** paste your four parts in a single message<!-- con-niveles , or only part 4 if you did the essential version-->.
- **For each objective it answers** “achieved” or <!-- con-niveles “not yet” (or “not applicable”, if you did the essential version),--><!-- sin-niveles -->“not yet”,<!-- /sin-niveles --> with a specific detail from your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it checked something it did not check, or accept something that is not right. Do not believe it without looking:

- You check **an input that fails** on paper. Work out how many cabins are needed and follow the program with that number.
- You check **what it says about your programs** by running that input in the simulator or on Python Tutor.
- Ask it for the specific input, the expected result and what came out. Do that when it says “achieved” too.
- If it does not match what the assistant said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **The table feels long.** It has fewer than twenty rows. After a jump that is taken, the next row is the one at the address of the jump. Go back to [reading 1 of class 9](../../clases/09-que-instruccion-sigue/lectura-1.en.md).
- **You cannot find inputs that fail.** The program was tested with 8 and with 13. Look for what they have in common and choose a number that is different in that way. Go back to [reading 2 of class 9](../../clases/09-que-instruccion-sigue/lectura-2.en.md).
- **You fixed some inputs and another one still fails.** Test your program with 0, 1, 4, 5, 6 and 10, and write down what the accumulator holds each time a jump is decided.
- **It stopped working when you added a line.** The lines below moved. Check the address of each jump.
- **The Python condition fixes one case and breaks another.** Write in words when it has to wait and make one line per case. Check the parentheses. Go back to [reading 3 of class 11](../../clases/11-condiciones-como-proposiciones/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case and the programs are our own. The machine and its instructions are an adaptation of [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), in Spanish, and [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), by Wikipedia contributors. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, our own programs and tables. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
