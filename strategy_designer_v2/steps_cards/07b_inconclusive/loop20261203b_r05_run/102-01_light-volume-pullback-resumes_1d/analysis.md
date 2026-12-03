---
line: 7.b inconclusive
backtest: 102-01_light-volume-pullback-resumes_1d
idea tested: 102-01_light-volume-pullback-resumes
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3971 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. On the explore half at 5 days, the slope of excess return on the forecast is +0.0024 with a day-clustered t of 1.43, from 90 cases on 60 days, against the full test's t of 1.32 from 303 cases. The forecast-weighted mean excess is +2.1 %. The top quintile of the raw volume fade earns +3.6 % excess, against −0.3 % for the bottom quintile. The middle quintiles do not rise in order (+1.6 %, −0.6 %, +0.4 %).
- **F2:** The test is short of cases more than short of effect. Only 5 of the brief's 12 coins (BTC, ETH, XMR, XRP, ZEC) ran in the explore half. They give 147 rising-calm grid cases with a nonzero raw fade at 5 days. ETH alone carries the slope: t 1.99 at 5 days and 2.86 at 10 days. BTC shows nothing at 5 days: t −0.05 on 35 cases.
- **F3:** No other horizon shows the effect reliably, so the 5-day test did not miss it elsewhere. The day-clustered t on the forecast is 1.64 at 7 days, 3.79 at 10 days (37 cases on 27 days), 0.29 at 8 days and −0.69 at 12 days. At 10 days, lighter-than-median pullbacks earn +5.2 % excess against −2.2 % for heavier ones (Welch t 2.28, 73 cases). The jumps between neighbouring horizons point to noise from few cases, not to a stable 10-day effect.
- **F4:** Part of the effect may be pullback depth rather than volume. The lightest-volume quintile pulled back −5.3 % from its 10-day high, against −12.5 % for the heaviest. With depth added to the 5-day regression, the raw fade's t falls to 0.04 (147 cases). The sample is too small to separate the two.
- **F5:** The idea's size is about zero before costs. The unusual move is −0.18 % per case over 5 days (t −0.39 on 281 days, strength −0.042). The total move of +0.67 % is mostly the coin's normal drift, 2.3 times the 0.29 % cost of a trade. That is why the book's Sharpe of 0.76 trails holding the coin by 0.30.

## Ideas
- `102-01.b1_light-pullback-more-coins` (from F1, F2, F3): In a rising, calm market, when a coin has pulled back from its 10-day high, the lower the average daily volume of the pullback days (from that high to today's close) compared with the average daily volume of the 10 days of advance that led up to that high, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
