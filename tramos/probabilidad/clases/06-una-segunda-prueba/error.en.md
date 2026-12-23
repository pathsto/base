---
original: 65f27a0f38f1
---
# The brake report (20 min)

**Allowed help:** none, with paper and an ordinary calculator. The whole case is **fictional**.

A bike-share service has 5,000 bikes. It estimates that 6 out of every 100 have worn brakes: 300 worn and 4,700 sound.

- **The sensor.** It measures vibration when braking. It gives an alert for 90 out of every 100 worn ones and for 10 out of every 100 sound ones. Almost all the false alerts come from one cobbled street: any bike with hard tires vibrates there.
- **The gauge.** In the workshop, it measures the thickness of the brake pad. It gives an alert for 80 out of every 100 worn ones and for 10 out of every 100 sound ones, because sometimes the pad is dirty. Nobody has found any reason for the gauge and the sensor to fail together.

The report has eight points. **Two are wrong.**

1. After an alert from the sensor, the probability of having worn brakes goes from 6% to 36.5%.
2. If both the sensor and the gauge give an alert, 216 worn and 47 sound are left: 82.1%. We assume that, among the worn ones and among the sound ones, they fail separately.
3. Under the same assumption, if you use the gauge first and then the sensor, two alerts also give 82.1%.
4. The 740 flagged bikes went over the cobbles again, with the same tires. The ones that set it off again have 83.8%.
5. In another month there were also 740 flagged bikes. They were ridden again on smooth asphalt, and all of them were checked in the workshop. 240 worn and 141 sound ones set it off again: 63.0% in that group.
6. If the base rate is between 4% and 8%, the result after an alert from the sensor goes from 27.3% to 43.9%.
7. If the sensor gives an alert and the gauge doesn’t, one result cancels the other and the probability goes back to 6%.
8. The 82.1% in point 2 doesn’t say how many worn ones are found. Under the same assumption, the two checks together flag 72 out of every 100 worn ones.

For each point, write whether you accept it and with what calculation. For the two wrong ones, show **which fact in the case refutes it** and correct the sentence. Before opening the solution, write down which one gave you the most doubt.
