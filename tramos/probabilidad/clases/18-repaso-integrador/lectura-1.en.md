---
original: f11e47205f17
---
# Four questions, in order (9 min)

Until now, each class told you which calculation to use. In a report, nobody does. This class brings no new calculations: it practices how to **choose** among the ones you already have.

## A worked report

**Fictional** case. An ice rink tests elastic laces. The monthly report says: “With elastic laces, 12 out of 80 people asked for help tying them. With the ordinary ones, 36 out of 90. Let's change them all”.

**1. What total is each number out of?** 12 out of 80 is 15%. 36 out of 90 is 40%. That's a difference of 25 points, and each percentage talks about the people who used that lace.

**2. How did each case get there?** Each person chose when renting. The elastic ones were mostly picked by people who come often and already know how to tie their skates. The two groups were different before anything started.

I stop here. I could calculate a p-value, and it would come out very small. It would say that this difference is rare in a random split, and here nobody split anyone at random. The calculation would be right and wouldn't answer what the rink is asking.

The following month, the rink **drew lots** to give out the laces among 200 people and noted beforehand what mattered to it: avoiding at least 10 requests for help out of every 100. Help was asked for by 20 out of 100 with elastic laces and 35 out of 100 with ordinary ones. I start again. The first two questions now have an answer: 20% against 35%, and a random draw decided the group.

**3. How much would it change with other cases?** The difference is 15 points. Resampling each group, the 95% interval goes from 3 to 27. The 0 was left out.

**4. What decision depends on this?** The 10 is inside the interval. There's a difference in favor of the elastic laces and we don't know whether it reaches what mattered. If changing them is cheap, the rink can start and keep counting. If it's expensive, it's better to draw more people.

## From the question to the calculation

| What you want to know | What you look at | What it gets confused with |
|---|---|---|
| How far to believe an alert | Among the alerts, how many are true | How many the detector gets right in total |
| Where to start alerting | How much each error costs, times how often it happens | Which threshold has fewer errors |
| What happens in the whole group | How the sample was chosen and then the interval | How many answers there were |
| Whether a difference could have come from the draw | How often one like it comes up if nothing changes, and out of how many it was chosen | The probability that the change works |
| Whether the difference matters | Where the interval falls compared with the number you wrote beforehand | The 0 having been left out |
| Why there is a difference | Who decided the groups and what happened first | Two things moving together |

The second column is what you've already practiced. The third is where it's easiest to slip: those are true numbers that answer another question.

## Not everything is wrong

Reading carefully isn't rejecting everything. “12 out of 80 asked for help” is true, in the first month too. What didn't hold up was “let's change them all”. For each sentence, ask which part the data support, and write **that** part. Throwing away a conclusion that holds up is an error too: someone stops using something that was useful.

> **Source:** that what you can conclude depends on how the cases were chosen and how the groups were formed is in the summary of [Introduction to Modern Statistics, §2.4.1](https://openintro-ims.netlify.app/data-design), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: paraphrase, with our own questions, table and case. The interval was calculated by our own program with 1,000 resamples, rounded to the whole number.
