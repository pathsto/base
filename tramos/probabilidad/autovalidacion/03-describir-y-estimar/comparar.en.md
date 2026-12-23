---
original: 27868b4593cb
---

# For comparison · Describe data and say how much an estimate can vary

**Open it once your work is finished.** Part 1 has results. The solution appears from part 2 on.

Use it to validate your work without an agent, or to review what an agent told you.

## 1. The numbers

In order: 0, 30, 50, 50, 50, 80, 90, 90, 100, 110, 130, 130, 130, 160, 170, 550.

| Summary | Value |
|---|---|
| Data points that go in | 16 |
| Mean | 1920 ÷ 16 = **120 g** |
| Median | (90 + 100) ÷ 2 = **95 g** |
| Q1 | (50 + 50) ÷ 2 = **50 g** |
| Q3 | (130 + 130) ÷ 2 = **130 g** |
| Interquartile range | 130 − 50 = **80 g** |
| Standard deviation | √(230,400 ÷ 16) = **120 g** |

With `STDEV.S`, which divides by 15, the standard deviation is 123.9 g. That is fine too if you say so.

**If something does not match:**

- A mean of 112.9: you counted 17 data points and wrote 0 where nothing was weighed. Nobody knows how much that person was carrying.
- A mean of 128: you took out the 0. It is a measurement: that person brought nothing down.
- A mean of 91.3: you took out the 550. It is unusual, but it happens every weekend and that trash goes on the truck too.

The mean and the standard deviation both being 120 is a coincidence of these data.

## 2. The decisions

**The bag.**

| Size | Enough for | Share |
|---|---|---|
| Up to 100 g | 9 of 16 | 56% |
| **Up to 150 g** | **13 of 16** | **81%** |
| Up to 200 g | 15 of 16 | 94% |

It takes 12 of 16 or more. The smallest one that meets the condition is **150**. The mean is no use for choosing it: the 550 pulls it up and it does not say how many people the bag is enough for.

**The truck.**

- **Estimated total:** 2000 × 120 g = 240,000 g = **240 kg**. We use the mean, which takes you back to the total. The median would give 190 kg and leave out the trash of the heavy backpacks.
- **Standard error of the mean:** 120 ÷ √16 = **30 g** per person.
- **For the total:** 2000 × 30 g = **60 kg**.

One trip carries 250 kg and the estimate is 240, but it is usually off by about 60. There would be nothing strange about the real total being 280 or 300. **With these data it is better to book two trips**, or to weigh more backpacks before deciding. You can also defend booking one if you say there is a high risk that it will not be enough.

One more warning: with 16 data points and a 550, the standard deviation itself is not a firm estimate. The 60 kg gives an idea of the size of the error, not a limit.

## 3. Rita and Omar

**Rita is right in the first part.** With 64 data points, four times as many, the standard error goes down to about half: 120 ÷ √64 = 15 g, about 30 kg for the total. Even then it is not clear whether one trip is enough, because 240 is very close to 250.

**The second part is wrong.** People’s weights do not get closer together because more people are measured. What varies less is the **mean** from one sample to another. The bag depends on the weights, so the 100 one would still be enough for a little more than half.

**Omar is right that the error would be smaller.** With a similar standard deviation, 120 ÷ √400 = 6 g. But those people had their trash collected halfway: they come down with less than the rest. The mean is too low and so is the total. Weighing more people from the guided tours gives a firmer number around a value that is not the one we want. It is better to draw from the 2000 tickets.

## 4. How to decide

- **Objective 1, achieved:** the seven numbers match and you said what you did with the 0, with the missing weight and with the 550.
- **Objective 2, achieved:** you chose 150 with the count, and your decision about the truck uses the 240 kg and also the 60 kg of error.
- **Objective 3, achieved:** from Rita you accept the error and not the bag. You tell Omar why those 400 people come down with less trash and which way that pushes the result.

**If any is “not yet”,** fix that part. If you needed to copy, close this page and redo it another day, without looking.

**If an agent told you something else,** put the 16 data points in a spreadsheet and compare.

> **Source:** the case and the data are our own.
