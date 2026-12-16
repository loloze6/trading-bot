---
line: 7.c no effect
backtest: 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb_1d
idea tested: 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5422 USD
---
## Findings
- **F1:** In the explore half (215 rising-calm cases on a 5-bar grid), the swings-spanned value predicts the coin's excess return more strongly the longer the horizon: with the 20-day return held fixed, its slope has t 2.18 over 5 days (201 cases), t 3.00 over 10 days (187) and t 3.10 over 20 days (166) (HC0 errors, not clustered by day). Step 5 measured only the 5-day horizon, on all windows, and got t 0.70.
- **F2:** By quintile of swings spanned, the top quintile (mean 2.38 swings) beats the bottom one (mean -0.66) by 7.5 points over 5 days (+5.12 % against -2.38 %), by 13.5 points over 10 days (+10.83 % against -2.70 %) and by 21.8 points over 20 days (+18.33 % against -3.45 %). Over 20 days the middle quintiles also rise in order (+3.96, +7.55, +7.21 %).
- **F3:** What carries the effect is how small the coin's current daily swing is, not its share of up days. With the 20-day return held fixed, the 20-day standard deviation of daily returns has a slope with t -0.88 over 5 days, -3.60 over 10 days and -5.06 over 20 days, while the share of up days has t 0.13, 0.38 and -1.01.
- **F4:** The brief's own measure, the share of up days, does not order later returns. Its quintiles give a 5-day excess of +1.92, -0.30, +2.71, +0.43 and +3.73 %. Inside the highest third of 20-day return, the lowest third of up-share is followed by +8.6 % over 5 days and +21.6 % over 10 days, against +3.6 % and +8.0 % for the highest third, which is the opposite of the brief.
- **F5:** A longer past rise weakens what follows: with the 20-day return held fixed, the 60-day return has a slope with t -2.30 over 20 days (102 cases).
- **F6:** The effect is not the same on every coin. The correlation of swings spanned with the 5-day excess is +0.52 on XRP (21 cases), +0.19 on ETH (76), +0.17 on BTC (80), +0.02 on ZEC (21) and -0.11 on BCH (14). Over 5 days the samples are small, the errors are not clustered, and the check half pulled the all-window 5-day t down to 0.70; the longer horizons are the reading to test.

## Ideas
- `107-03.e1.e3.e1.e1.c1_swings-spanned-20-day-horizon` (from F1, F2): In a rising, calm market, the more of the coin's own current 20-day swings its 20-day rise spans (the 20-day return over the present 20-day daily return swing scaled to 20 days), the more the coin rises over the next 20 days, at the same size of 20-day return.
- `107-03.e1.e3.e1.e1.c2_quiet-climb-continues-longer` (from F3, F1): In a rising, calm market, the smaller the coin's daily return swing over the last 20 days compared with its 20-day rise, the more the coin rises over the next 10 to 20 days. A climb made of quiet days continues further than the same climb made of wide days.
- `107-03.e1.e3.e1.e1.c3_young-calm-climb-continues` (from F5): In a rising, calm market, the shorter the coin's earlier 60-day climb behind its current 20-day rise, the more the coin rises over the next 20 days, at the same size of 20-day return.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
