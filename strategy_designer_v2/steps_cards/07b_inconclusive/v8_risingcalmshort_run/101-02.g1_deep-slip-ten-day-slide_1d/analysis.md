---
line: 7.b inconclusive
backtest: 101-02.g1_deep-slip-ten-day-slide_1d
idea tested: 101-02.g1_deep-slip-ten-day-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2455 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but stops short of the bar: the slope of the 10-bar excess return on the forecast is +0.00265 with a day-clustered t of 1.79 (235 independent cases on 116 days, confirm needs 2), and the supporting check passed (mean position × excess +0.53 % before costs).
- **F2:** On the explore half, a deeper slip is followed by a worse 10-day excess return: the correlation between slip and excess is +0.28 (p 0.012, 77 grid cases). The deepest fifth of slips (mean slip −4.0 usual moves) has a mean excess of −8.4 % and is negative in 81 % of cases. The shallowest fifth (slip −0.02) has +8.5 % and is negative in only 25 %.
- **F3:** The relation has the same sign at every horizon read, so the test did not measure it at the wrong horizon. The correlation is +0.20 at 5 days (159 cases) and +0.39 at 20 days (34 cases), and the deepest-fifth excess is −3.0 % at 5 days and −13.7 % at 20 days.
- **F4:** The cases are few and concentrated, which is why the t stays under 2:
- **F5:** The book's losses come from the market's own rise, not from the relation going the wrong way:
- **F6:** More data is available than the test used. ETH, LTC, LINK, UNI, AAVE, AVAX, SOL, INJ, SUI, TAO and ONDO have daily bars in the workflow's data but were not in this backtest (only 8 coins appear in the explore half). The regime's days are only 11 % of coin-days, so adding coins is the way to add cases.

## Ideas
- `101-02.g1.b1_deep-slip-more-coins` (from F1, F2, F3, F4, F6): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 10 days from that close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
