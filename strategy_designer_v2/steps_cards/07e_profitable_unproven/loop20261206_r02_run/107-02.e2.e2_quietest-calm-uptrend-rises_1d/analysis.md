---
line: 7.e profitable but not proven
backtest: 107-02.e2.e2_quietest-calm-uptrend-rises_1d
idea tested: 107-02.e2.e2_quietest-calm-uptrend-rises
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5938 USD
---
## Findings
- **F1:** Most of the book's gain is the market's own rise, not the idea's timing: on the 650 days of the regime the book earns 42.86 bps a day, of which 23.85 bps is the market's rise and 19.15 bps is timing, while holding the same coin-days earns 45.64 bps (book Sharpe 2.74 against holding's 1.97).
- **F2:** The edge over holding comes from how the book is weighted, not from what its signal says: BTC carries 61 % of the summed book (421 coin-days, mean position 1.12) and ETH 29 %, against −6 % for BCH and −10 % for LTC; within each coin the position size does not predict the next day's return (Spearman 0.019 for BTC, 0.039 for ETH, 0.088 for XRP, 0.089 for ZEC).
- **F3:** The tested forecast (60-day swing against its past-year average) does not grade the forward return. Within each coin its slope on the drift-removed return has t 0.98 at 5 days (207 cases), 0.89 at 10 days (105 cases) and 0.65 at 20 days (53 cases). The brief's own measure, the 20-day share of up days, does not either: Spearman 0.109, t 0.69 at 20 days (41 cases).
- **F4:** A coin's plain recent swing, compared with its own usual level, does grade the forward return in rising calm:
- **F5:** Nearness to the recent high grades the forward return most strongly:
- **F6:** The book's gain is concentrated and fragile:

## Ideas
- `107-02.e2.e2.e1_quiet-recent-swing-short-rise` (from F4, F3, F1): In a rising, calm market, the lower a coin's swing over its last 20 days compared with its own usual swing, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
