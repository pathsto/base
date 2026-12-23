---
original: 397e860c6024
---
# How to judge a forecast (9 min)

They announced a 30% chance of rain and it didn't rain. Were they wrong? A 30% announces both things: out of 100 days like that one, about 30 with rain and about 70 without. No rain is what you expect most often. And if it does rain, that isn't enough to say they were wrong either: they had announced that too.

You can't judge a 30% from a single day. Only the extremes can be disproved by one case: if someone says a thing is impossible, an exact 0%, and it happens, they were wrong. Watch out for rounding, though: a “0%” on the screen may be a small number.

## First, what was announced

To know whether “it rained,” check what the forecaster counts: how much, where and between which hours.

- The U.S. National Weather Service (NWS) counts 0.01 inches or more, about 0.25 mm, at any given point in the area during the announced period. It explains that 40% doesn't mean that 40% of the area will get wet or that it will rain 40% of the time.
- The Spanish agency AEMET, in its forecast by municipality, counts any amount in the period.

A few drops can be rain for one and not for the other.

## Then, gather the days with the same number

This is the count that tests a “30%”: take **all** the days when the service announced 30% and count how many had rain. **Fictional** data for two services:

| | Days announced at 30% | It rained on | Out of 100 |
|---|---|---|---|
| Service A | 100 | 32 | 32 |
| Service B | 100 | 61 | 61 |

A's “30%” forecasts are close to what happened. B's were far too low: when it said 30, it rained 61 times. When the announced percentages are close to what then happens, the forecast is said to be well **calibrated**.

Notice what we did *not* do with A: we didn't count the 68 dry days as misses. Those days are part of what a 30% announces.

## Complete the reason

Another **fictional** service announced 80% on 50 days, and it rained on 41. Write on paper: “Out of 100 days announced at 80%, it rained on ___. That is / isn't close to what was announced, because ___. There were ___ dry days, and I don't count them as misses because ___.” Keep it for the quick check.

## What this count doesn't tell you

Being calibrated isn't the same as being useful. In a place where it rains on 30 out of 100 days, a service that announces 30% every single day will do well in this count and won't help you choose when to take an umbrella.

> **Sources:** what the NWS counts, from [Precipitation Probability](https://www.weather.gov/media/pah/WeatherEducation/pop.pdf), National Weather Service, public domain; summarized. What AEMET counts, from the [help page of its forecast by municipality](https://www.aemet.es/es/eltiempo/prediccion/municipios/ayuda) (in Spanish), in our own words. Grouping the forecasts that share a percentage was adapted from [Brier score](https://en.wikipedia.org/w/index.php?title=Brier_score&oldid=1390641293), Wikipedia contributors, version of December 10, 2026, and the point that a fixed number can score well without being useful, from the [Spanish edition](https://es.wikipedia.org/w/index.php?title=Puntuaci%C3%B3n_de_Brier&oldid=176654223), version of December 8, 2026, both [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: no formula, and our own fictional data.
