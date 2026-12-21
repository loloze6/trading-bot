---
line: 7.g patterns
backtest: 133-02.c1_calm-broad-fall-continues_1d
idea tested: 133-02.c1_calm-broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4223 USD
---
## Findings
- **F1:** In a choppy market, on the explore windows' 5-day grid, a coin's 3-day rise made while more than 84 % of the other coins also rose was followed by a 5-day unusual move of -4.16 % (strength -0.31 of a usual move, t by day -2.38, 65 cases on 37 days, 5 coins). The same rise with 67–84 % of coins agreeing gave -0.01 % (13 cases), with 34–67 % gave -1.70 % (t -0.92, 25 cases), and with at most 34 % gave +0.73 % (8 cases), so the reversal sits in the broadest rises.
- **F2:** That choppy broad-rise reversal is carried by some years and coins and not others. By year: 2021 gave -6.31 % (t -2.74, 39 cases) and 2019 gave -4.09 % (t -1.84, 9 cases), but 2020 gave +0.48 % (28 cases). By coin: BCH gave -6.19 % (t -3.06, 21 cases) and LTC -4.83 % (t -2.87, 25 cases), while XMR gave only -0.93 % (t -0.49). A graded slope of the 5-day move on agreement times the vol-scaled 3-day rise was flat (t 0.35, n 52).
- **F3:** Across all regimes, a 3-day fall shared by more than 67 % of the other coins was followed by more fall (-2.19 % unusual over 5 days, t by day -2.08, 294 cases, 118 days). In calm alone the figure was -3.05 % (t -2.15, 125 cases, 58 days), but it fades as the other coins become countable: 2021 gave -0.06 % (31 cases), when about 6.8 other coins were present against 2 in 2018–2019. This matches step 5's no-effect on all windows (t 0.18, 813 cases).
- **F4:** A 3-day fall made while at most 34 % of the other coins fell was followed by a rebound of +3.10 % over 5 days (strength 0.25, t by day 1.89, 47 cases, 45 days). This is the opposite of the brief's claim that lone moves continue, but it is not distinguishable from chance after the many cuts looked at.
- **F5:** Taking broad moves together and signed for reversal, rising-agitated broad moves continued (-3.52 % reversal, t -1.96, 116 cases) and choppy-agitated broad moves reverted (+2.66 %, t 1.68, 50 cases). The rising-agitated continuation repeats the map's held books 133-02.g2.d2 and 133-02.g2.g1 ("crowd up burst in uptrend").
- **F6:** The book's weekday means and the coin's next-day return by volatility level showed nothing beyond the regime itself. Agitated days earned 37–146 bps next day against -23 to +9 bps in calm, which is the map's known agitated-versus-calm difference, not a new pattern.

## Ideas
- `133-02.c1.g1_choppy-broad-rise-gives-back` (from F1, F2, F5): In a choppy market, a coin that has risen over the last 3 days while most of the run's other coins rose with it falls back over the next 5 days. The give-back is larger the larger the share of other coins that rose alongside it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
