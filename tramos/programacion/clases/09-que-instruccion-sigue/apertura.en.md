---
original: adea1caf143f
---
# A coin on the sheet

Copy this sheet onto paper. Find a coin and draw a board next to it, which holds only one number.

```
00  Write 4 on the board
01  Subtract 2 from the board
02  If the board says 0, take the coin to line 04
03  Take the coin to line 01
04  Show the board
05  Stop
```

The coin marks the line that is up next. It starts on 00. You always play the same way, in this order:

1. Read the line the coin marks.
2. Move the coin **one line down**.
3. Only now carry out what you read.

Play until line 05. Write down each line you read and what the board says.

Answer on paper:

- How many times did you read line 02? Where was the coin after carrying it out each time?
- Did you read line 03 in both rounds?
- After jumping to 04, does the coin go back to 03 to finish what was left?

Keep the sheet. In the machine from the previous class, the coin is called the program counter.

Our own case.
