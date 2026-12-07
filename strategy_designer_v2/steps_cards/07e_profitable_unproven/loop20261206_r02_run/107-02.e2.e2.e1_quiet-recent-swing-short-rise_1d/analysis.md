---
line: 7.e profitable but not proven
backtest: 107-02.e2.e2.e1_quiet-recent-swing-short-rise_1d
idea tested: 107-02.e2.e2.e1_quiet-recent-swing-short-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4054 USD
---
## Findings
- **F1:** Over the 688 regime days the book's mean daily return was 0.321 % (t 4.03); 0.179 % of it (56 %) is the market's own rise, the position (mean 0.64) times the coin's mean daily return (t 26.6); only 0.142 % is timing (t 1.80); and holding the same coins on the same coin-days earned more per day (0.443 %, t 2.69), so the book's better Sharpe comes from carrying less risk, not from a larger gain.
- **F2:** The gain is concentrated in one coin and a few days: BTC gives 1.675 of the 2.782 summed daily gain (60 %), and 1.218 of that is the market's rise at a mean position of 0.93. The top 10 days give 60 % of the total and the top 30 days give 119 %.
- **F3:** The gain is concentrated in a few periods: w14 (+1.08), w3 (+0.69) and w15 (+0.64) carry most of it, while w18 loses 0.32 with timing of -0.54. By year, 2020 gives +1.60 and 2016 gives +1.01, and 2021 loses 0.23.
- **F4:** The forecast predicts the rise better at 20 days than at the plan's 10. On the step-10 grid in the regime, with returns demeaned per coin, the slope of the forward return on the forecast has t 0.61 at 5 days (110 cases), t 1.92 at 10 days (108) and t 3.09 at 20 days (99, correlation 0.30). The 20-day returns overlap one grid step, so that t is overstated, probably to about 2.2 for independent cases.
- **F5:** In the regime, days the book held a position were followed by a mean 10-day return of +4.45 %, against -0.71 % on flat days. Held days came after a smaller 20-day rise (+7.8 % against +16.3 %), with the same share of up days over 20 days (0.553 against 0.564).
- **F6:** The brief's own measures predict only weakly on the step-10 grid. The share of up days over 20 days has t 1.62 at 5 days, 1.46 at 10 days and 0.02 at 20 days (88 to 90 cases). The 20-day return has t 1.62, 1.37 and 0.27. At 10 days the tested idea's total move per case (+0.35 %) is only 1.1 times the 0.32 % cost of a trade.

## Ideas
- `107-02.e2.e2.e1.e1_quiet-swing-month-rise` (from F4, F5, F6, F1): In a rising, calm market, the lower a coin's swing over its last 20 days compared with its own usual swing over the past year, the more the coin rises over the next 20 days.
- `107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise` (from F5, F4, F2): In a rising, calm market, the lower a coin's swing over its last 20 days compared with its own usual swing, and the smaller its rise over those 20 days, the more the coin rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
