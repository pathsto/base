---
original: c49f1ce5d07c
---
# Where it comes from and what is repeated (110 min)

**Help allowed: none.** You'll use paper, an ordinary calculator and a die or six slips of paper. The only page you open is the one in part 1. You can take a break between parts.

Round percentages to the nearest whole number. A difference of 1 from rounding is fine.

## 1. Two definitions on one page (12 min)

Open [Introduction to Data Science, Chapter 13](https://rafalab.dfci.harvard.edu/dsbook/probability.html) and read only **§13.1.1, “Relative frequency.”** It is three paragraphs long. “Event” there means the same as in the reading. “Independently” there means that what comes up one time doesn't change what comes up another time.

1. The bead example gives 40%. Which sentence in the text allows you to count 2 out of 5? Look for the condition the five outcomes must meet.
2. The third paragraph defines probability through repetition. Write down the three things it asks of that repetition. Which one can nobody meet?
3. Which of the two definitions would you use for a bag you can't open? Why?

If the page doesn't open, work with this summary and carry on: a bag has 2 red beads and 3 blue ones, and each is equally likely to come out; the probability of an event is also the proportion of times it happens if you repeat it infinitely many times, with no time changing another and under the same conditions.

**To pick up later:** keep your three answers.

## 2. Four cards (25 min)

All the cases are **fictional**. Fill in one card for each.

| Row | What goes there |
|---|---|
| Event | A: “…,” in words |
| Number | P(A) = … |
| Out of 100 | “… out of 100 …,” saying what |
| Where it comes from | Symmetry, record, forecast or none |
| What it assumes | What must be true for the number to be useful |

- **Card 1.** You roll a fair die and want a 6.
- **Card 2.** On Tuesday you'll take the 8 o'clock bus. What matters to you is whether it arrives more than 10 minutes late. This is the record for the last few months:

| 8 o'clock bus | Trips recorded | More than 10 minutes late |
|---|---|---|
| Monday to Friday | 60 | 18 |
| Saturdays | 20 | 2 |
| All | 80 | 20 |

- **Card 3.** A weather service announces a 20% chance of rain in your neighborhood on Saturday from 2 to 8 p.m.
- **Card 4.** A club's flyer says: “We have a 50% chance of winning on Sunday, because you either win or you don't.”

For card 2, explain which row of the table you chose. For card 4, write what you would ask the club for before giving a number.

**To pick up later:** keep the four cards.

## 3. Judge the forecaster (20 min)

A **fictional** weather service published forecasts for your neighborhood. Here are the 20 days it announced at 30% and the 20 it announced at 70%. A dot (•) is a day with rain and a dash (–) is a day without rain.

- **Announced at 30%:** • – – • – – – – – – • • – – – • – • – •
- **Announced at 70%:** • – • • – – • – • – – • – – • • – – • –

With 20 cases, the observed number can stray from the prediction by pure chance, even if the announced percentage is right. This table shows the values between which more than 90 out of 100 batches of 20 fall, if the announced percentage is right. Use it in parts 3 and 4.

| Probability | Predicted in 20 | More than 90 out of 100 batches give between |
|---|---|---|
| 1 out of 6 (17%) | 3.3 | 1 and 6 |
| 30% | 6 | 3 and 9 |
| 2 out of 6 (33%) | 6.7 | 3 and 10 |
| 50% | 10 | 6 and 14 |
| 70% | 14 | 11 and 17 |

Both ends are included: at 30%, 3 and 9 are inside; 2 and 10 are outside. The ranges were calculated exactly; you don't need to know how for this class.

1. Before counting, look at the two rows and write down which one looks worse to you.
2. Count the days with rain in each row and turn them into “out of 100.”
3. Compare each number with the table. What would you say about this service's “30%” forecasts? And about its “70%” ones?
4. It rained on the first day announced at 30%. What does that day show on its own?
5. The table assumes that one day doesn't influence another. Rain often comes in spells of several days. Does that make your conclusion about the “70%” forecasts firmer or less firm? What would you ask for before deciding?

**To pick up later:** keep both counts and your conclusion, including what it doesn't let you claim.

## 4. Twenty rolls, twice (30 min)

Event A: “a 1 or a 2 comes up.”

**If you don't have a die:** cut six identical slips of paper, number them from 1 to 6 and put them in a bag. For each roll, mix them, take one without looking, write it down and **put it back** before the next one. **If you can't draw slips either,** use these two batches, drawn with a program that imitates a fair die:

- First: 4 2 6 1 6 1 6 5 2 4 2 2 2 5 6 6 3 3 4 1
- Second: 4 5 4 4 5 2 1 5 4 6 2 4 5 2 5 2 1 5 6 4

1. Before rolling, write down how many times you expect A in 20 and between which values you wouldn't be surprised.
2. Do the first batch. Write down the 20 rolls, in order, and fill in:

| After | Times A came up | Frequency |
|---|---|---|
| 5 rolls | | |
| 10 rolls | | |
| 15 rolls | | |
| 20 rolls | | |

3. Compare with what you wrote down and with the table in part 3.
4. Before the second batch, write how many times you expect A in the 20 new rolls. Does the first batch change it?
5. Do the second batch and work out the frequency of each one and of all 40 together.
6. Write two sentences: what your rolls show and what they **don't** show about your die or your slips.

Wherever each batch falls, check that you counted all 20 and, if you used slips, that you put them back and mixed them. If you find a mistake in the procedure, write it down and do another full batch. If you don't find one, leave it as it is, even if it fell outside the range: it is a possible result. Don't delete it or repeat it until it “comes out right.”

**To pick up later:** keep the original rolls and both tables.

## 5. A new case (13 min)

**Fictional** case. At a school fair there is a wheel with 5 sectors, and one says “prize.” The sign promises: “You win 1 time out of 5.” In the photo you can see that the prize sector is narrower than the others. The person running the stall wrote down the last 100 spins: 8 won a prize.

Your sister wants to know her chance of winning on the next spin. Write her an answer in no more than five sentences.

## 6. Compare (10 min)

Paste into the site your four cards, the counts from part 3, the tables from part 4 and your answer about the wheel. Mark the one you feel least sure about and say why. Then open the worked solution and compare.

> **Sources:** part 1 uses [Introduction to Data Science, §13.1.1](https://rafalab.dfci.harvard.edu/dsbook/probability.html), by Rafael A. Irizarry, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), link only; the fallback summary is our own. Part 4 adapts activity 4.2 of [Grade 7, Unit 8, Lesson 4](https://im.kendallhunt.com/MS/students/2/8/4/index.html), by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: a cut every 5 rolls, a second batch and the version with slips. The cases, the data and the table of ranges are our own.
