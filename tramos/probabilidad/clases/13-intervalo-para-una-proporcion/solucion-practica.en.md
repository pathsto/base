---
original: dd6ec5cf3284
---
# To compare your intervals

## 1. Resamples by hand

The method assumes that the sample resembles all the month's trips. It's riskier when the sample is small.

The program's give **A: 17, B: 9, C: 13 and D: 12**. Yours may be different. With this bag, about 98 out of every 100 resamples fall between 6 and 18. A count outside that range is rare, but it's valid: check that you made 40 draws and counted from 1 to 12, and leave it as it is.

In A, the 4 comes up five times and the 1 doesn't come up. If you didn't put the slips back, after 40 draws all of them would have come up and the count would always be 12.

## 2. A thousand resamples in the spreadsheet

With the 1,000 counts in the table:

- **Bottom:** 1 + 5 + 19 = 25 resamples give 6 or fewer. They're exactly the 25 to remove. The first one left gives **7**.
- **Top:** 6 + 9 = 15 give 19 or more, and with the 16 that give 18 we reach 31. The last one left gives **18**.

7 ÷ 40 = 17.5% and 18 ÷ 40 = 45%. The 95% interval goes **from 17.5% to 45%**.

With those same counts, the PERCENTILE function gives 6.975 and 18. When the cutoff falls between two values, it calculates a number in between. That's why you round, and it becomes 7.

In your sheet the ends may change a little, because your resamples are different. We repeated the 1,000 resamples 2,000 times: the bottom was always 6 or 7, and the top was almost always 17 or 18, and occasionally 19. Any interval that starts at 15% or 17.5% and ends at 42.5%, 45% or 47.5% is valid.

If you predicted a much narrower interval, you're not alone: 40 trips say less than it seems.

## 3. What it claims and what it doesn't

1. A possible version: “With 95% confidence, between 17.5% and 45% of the month's trips arrived late. The 95% means that the method gives an interval that contains the real value in about 95 out of every 100 samples drawn like this one”. It needs both ends, that it's about **all** the month's trips and that the 95% belongs to the method.
2. It doesn't contradict it: 25% is inside the interval. It doesn't confirm it either, because 20% and 40% are inside too.
3. That this sample points against it: 50% is outside the interval. It isn't proof, because about 5 out of every 100 intervals don't contain the real value.
4. The answer becomes about morning trips only. There's no data on the afternoon and night ones. With 10,000 resamples the same 40 trips are repeated, so it isn't fixed: you have to draw from all of them.
5. The second reading corrects the sentence that says the real value has a 95% probability of being between two numbers, because that value doesn't change. If you did the optional reading, it's what Irizarry calls incorrect. If you wrote “there is a 95% probability that the value is between 17.5% and 45%”, it's that sentence. “With 95% confidence” is the usual wording, as long as you say that the 95% belongs to the method.

## 4. Zero out of forty

1. From 0% to 0%.
2. All of column A gives 0.
3. With B1 at 0, the formula asks whether a number from 1 to 40 is 0 or less, and it never is. The same happens in the bag: with no marked slips, you can't draw a marked one.
4. 0.98 multiplied by itself 40 times is about 0.446. If 2% failed, about **45 out of every 100** samples of 40 would show no failures. Seeing zero doesn't let you rule out that 2%.
5. 3 ÷ 40 = 0.075: from 0% to **7.5%**. If 7.5% failed, each reader would work with probability 0.925, and 0.925 multiplied by itself 40 times is about 0.044: about 4 out of every 100 samples. The exact cutoff, where it would be 5 out of every 100, is 7.2%. The rule is approximate and here it comes out a little higher.
6. A possible version: “None of the 40 readers drawn failed. With 95% confidence, at most about 7.5% of the city's readers fail. It assumes that they all had the same probability of failing and that one failure doesn't change the probability of another”. If all 40 depended on the same connection, for example, they wouldn't be independent.

The 7.5% is an upper limit. “7.5% fail” doesn't follow from these data.

## 5. Three new reports

**A. I wouldn't give that interval.** It's narrow because 2,000 people answered, but only those who wanted to answered. If satisfied people answer more, the percentage comes out high, and no number of resamples shows it. You can claim that 65% of those who answered are satisfied. I'd ask how many people use the app and for a survey of a randomly drawn group, following up with those who don't answer.

**B. I wouldn't give that interval.** The calculation 3 ÷ 90 is done correctly, but the 90 tests are of the same heater. They're about how that one starts, not the other 499. I'd ask for many heaters drawn at random to be switched on once each. If you only want to talk about that heater, 3.3% may do if one start doesn't change the next, and in a single afternoon that's doubtful.

**C. Two answers are valid: give it with a warning or don't publish it yet.** The boxes were drawn at random and there aren't zero cases, so the rule of three doesn't apply. But there's only one box with something broken, and with so few cases the method may get it right considerably less than 95 out of every 100 times. Both ends show it. At the bottom, 0% can't be right, because one has already turned up. At the top, 6% isn't a firm limit: if 8% of the boxes had something broken, about 8 out of every 100 samples of 50 would show one or none. Either way I'd ask for the same thing: draw more boxes. Publishing it without a warning isn't enough.

**It can't be missing:** in A, who answered; in B, that only one heater was tested; in C, that there's only one case. If you chose report A as the strongest because it has more data, that's the mistake this part was looking for.

> **Source:** all the counts come from our own programs. The “out of every 100” figures are rounded to the nearest whole number.
