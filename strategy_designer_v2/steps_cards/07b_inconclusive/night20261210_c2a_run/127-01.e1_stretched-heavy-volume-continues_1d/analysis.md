---
line: 7.b inconclusive
backtest: 127-01.e1_stretched-heavy-volume-continues_1d
idea tested: 127-01.e1_stretched-heavy-volume-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4208 USD
---
## Findings
- **F1:** Inside the tested situation (rising, close at least 2 swings above its 20-day mean, volume above its 30-day average), the 3-day excess return falls as volume rises: Spearman of the volume ratio with the excess return is -0.19 and of the forecast with it is -0.14. By volume tercile the excess is +5.5 % (t 2.26), +6.3 % (t 2.67) and +2.0 % (t 0.41, 65 cases), which is why the forecast slope came out negative (-0.000276) despite t 2.49.
- **F2:** Among stretched rising days (stretch ≥ 2), most of the weak top tercile sits in the bursts of more than 2.5 times average volume. Those give +3.1 % (t 0.47, 47 cases), against +5.4 % (t 2.42, 73 cases) at 1 to 1.5 times and +4.8 % (t 2.09, 74 cases) at 1.5 to 2.5 times. Those extreme days had already risen +5.9 % on the day itself, against +0.5 % for the other rising days.
- **F3:** Among rising days traded at 1 to 2.5 times average volume, the 3-day excess grows with the stretch. It is -0.7 % (t -0.69) at or below the mean, +2.5 % (t 1.48) at 0 to 1 swing, +4.4 % (t 2.27) at 1 to 2, +3.3 % (t 2.36) at 2 to 3, and +5.9 % (t 2.33, 102 cases) above 3 (Spearman 0.19). On all heavy-volume rising days the Spearman is 0.11.
- **F4:** Heavier-than-average volume is what carries the effect: rising days stretched 2 or more swings on below-average volume earn -0.2 % over 3 days (t -0.12, 142 cases). Over all rising days, the 1 to 1.5 and 1.5 to 2.5 volume bins earn +2.7 % (t 2.52) and +3.3 % (t 2.23), while days under average volume earn -0.5 % and -0.7 %.
- **F5:** The stretched, 1 to 2.5 times volume cases point the same way in both halves of the explore data: w1–w9 +5.7 % (t 1.89, 45 cases) and w10–w18 +4.8 % (t 2.07, 102 cases).
- **F6:** Over 5 days the tested situation shows +5.3 % (t 2.28, 194 grid cases), close to its 3-day +4.6 % (t 1.89); the move carries past the plan's horizon without changing sign.

## Ideas
- `127-01.e1.b1_heavy-volume-stretch-grades-continuation` (from F1, F2, F3, F4, F5): In a rising market, a day traded on heavier volume than the coin's 30-day average is followed by a further rise over the next 3 days; the further the close stretches above its 20-day mean, measured in its 20-day swing, the larger the rise.
- `127-01.e1.b2_stretched-heavy-volume-five-days` (from F3, F4, F6): In a rising market, a day traded on heavier volume than the coin's 30-day average and closing stretched above its 20-day mean, measured in its 20-day swing, is followed by a further rise over the next 5 days; the further the close stretches above that mean, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
