---
line: 7.b inconclusive
backtest: 103-01.g2.d1.e1_calm-chop-widening-two-day-lift_1d
idea tested: 103-01.g2.d1.e1_calm-chop-widening-two-day-lift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2282 USD
---
## Findings
- **F1:** The tested slope points the way the idea predicts but falls short of the bar. On the plan's 2-day grid the slope has t 1.53 over 1159 in-regime cells (603 with forecast above 0), and the supporting difference is +0.48 %. Step 5's size gives an unusual move of +1.17 % per case with t 2.93 over 318 days, and a total move of +1.35 %, 4.3 times the 0.32 % cost of a trade.
- **F2:** The explore half is thin. It holds only 4 coins (BTC 16 windows, LTC 16, ZEC 7, ADA 1) and just 180 in-regime cells on the 2-day grid. There the forecast slope has t 1.04, with a mean excess of +0.04 % for cells with forecast above 0 against −1.22 % for cells with forecast 0.
- **F3:** The sign agrees across most parts of the data, but no single part is strong. The slope t is positive on 3 of 4 coins (BTC 0.70, ZEC 0.87, ADA 0.86; LTC −0.16) and in 4 of 5 years (2018 0.51, 2019 1.05, 2020 0.42, 2021 0.85; 2016 −1.53). In every year but 2016, cells with forecast above 0 beat cells with forecast 0.
- **F4:** The effect is graded at the narrow end. By quintile of the 3-day range ratio, the 2-day excess return is −1.71 %, −1.27 %, +0.07 %, +0.07 % and −0.24 %, with each quintile's standard deviation near 6 %, so the market's own swings drown a gap of about 1.5 %. By the single day's range, the quintiles run from −2.94 % to +0.65 %.
- **F5:** The plan's 2-day horizon is where the effect shows best. The forecast slope t is 0.55 at 1 day, 1.04 at 2 days, −0.01 at 3 days, 0.13 at 5 days and 0.28 at 10 days. Another horizon would not sharpen the test.
- **F6:** The day's direction does not decide the result, as the brief says. The slope t is 0.85 after down days and 0.88 after up days. Cells with forecast above 0 beat cells with forecast 0 on both sides: +1.84 % against −0.25 % after down days, and −1.31 % against −2.11 % after up days.

## Ideas
- `103-01.g2.d1.e1.b1_calm-chop-widening-all-coins` (from F1, F2, F3, F5): In a choppy, calm market, the wider the coin's average high-to-low range over the last 3 days against its average daily range of the past 20 days, the larger its rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
