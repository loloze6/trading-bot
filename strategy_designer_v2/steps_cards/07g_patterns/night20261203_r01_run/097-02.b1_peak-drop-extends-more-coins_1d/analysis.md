---
line: 7.g patterns
backtest: 097-02.b1_peak-drop-extends-more-coins_1d
idea tested: 097-02.b1_peak-drop-extends-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4079 USD
---
## Findings
- **F1:** The tested situation does not lead to a further fall in rising agitated markets. Shorting the third of grid cases with the deepest 3-day fall, measured in 20-day ranges, earned an unusual move of -0.20 % over 3 days (t -0.16, 89 days), +2.29 % over 5 days (t 1.25, 52 days) and -0.72 % over 7 days (t -0.28, 38 days). The drop below the 5-day high predicted the excess return with day-clustered slope t of -0.15 at 3 days, +0.87 at 5 days and +1.61 at 7 days. None of these comes near 2.
- **F2:** Among the falls alone, deeper falls are followed by slightly higher returns, the opposite of the brief, but never clearly. The fall-only slope t was -1.59 for the drop from the 5-day high over 3 days (269 cases) and -1.78 for the 2-day fall over 5 days (103 cases).
- **F3:** The one pattern near significance is continuation on the long side, not the short side. The 3-day move in ranges predicted the 3-day excess with t 2.84 (day-clustered 2.22, 389 cases), and the raw 5-day return with t 3.06. The top third carries it (+2.61 % excess) against the bottom third (+0.20 %), so the effect sits in rises that keep rising. That is the rising-agitated long cell the map already holds with 6 strategies.
- **F4:** The F3 continuation is not stable across the data. By year it is 2021 alone (t 2.95, 180 cases) against 2017 (0.39) and 2020 (-0.40). By coin it is XRP alone (t 3.04, 37 cases), with BTC at 1.52 and ETH at -0.87.
- **F5:** In rising agitated bars the excess return over the coin's drift is positive at every horizon: +0.13 % over 3 days (462 cases), +0.18 % over 5 days and +1.10 % over 10 days. The normal drift is -1.47 % per 10 days against a short. Any short in this regime starts against the market.
- **F6:** The only weekday or other angle under t -2 is chance level. Saturday's next-day excess was -0.72 % (t -2.19, 201 cases), which is one of 7 weekdays tested. Several other angles showed no pattern, each above t -1.4:
- **F7:** The book lost money. Its mean daily return was -6.2 bps over 5,800 coin-days, with a Sharpe of -0.51 and a yearly return of -38.6 %. Per case, the total move of +0.12 % is 0.4 times the 0.29 % cost of a trade.

## Ideas
- No ideas: Across about 40 feature, horizon, weekday and year angles in rising agitated bars, no short-side pattern stands out from chance. Sharp drops neither keep falling nor grade with depth (F1, F2), and the only near-significant effect is long-side rise continuation, which the map already holds and which rests on 2021 and XRP alone (F3, F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
