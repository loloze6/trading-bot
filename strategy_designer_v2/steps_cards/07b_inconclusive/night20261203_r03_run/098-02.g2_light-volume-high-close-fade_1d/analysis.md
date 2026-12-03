---
line: 7.b inconclusive
backtest: 098-02.g2_light-volume-high-close-fade_1d
idea tested: 098-02.g2_light-volume-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2467 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but stops short of the bar: a mean short-direction 2-day excess of +0.62 % with t 1.83 on 238 cases over 172 days. In the explore half the same 2-day excess is +0.87 % (t 1.61, 83 cases, 54 % hits), and at 3 days it is +1.15 % (t 1.48, 52 cases).
- **F2:** Few coins carry the evidence. Of the 12 coins named, only 5 traded in the explore half (BTC 30 cases, ETH 34, XMR 13, ADA 4, ZEC 2), and CRV, FIL and ATOM are not in the data at all. The rising calm regime covers only 13 % of the coins' days, across 88 periods.
- **F3:** The effect is mixed across periods but mostly positive. It is +0.85 % in 2020 (37 cases), +1.41 % in 2021 (27 cases) and +0.64 % in 2019 (13 cases), and −1.90 % only in 2016 (5 cases). By window it is above 0 in 5 of the 7 windows with cases.
- **F4:** The idea's grading does not show. By |forecast| tercile the excess is +1.72 %, −0.33 % and +1.16 % (weak, mid, strong). Lighter volume does not mean a larger fall: +1.60 % in the lightest-volume third against +0.53 % in the heaviest. The Spearman correlation of the excess with |forecast| is −0.07.
- **F5:** What does grade the fall is the day's own rise against the coin's usual daily swing, the brief's original situation. The excess is −0.82 % after small or negative rises (t −1.08, 28 cases), against +2.07 % after mid rises (t 2.34, 27 cases) and +1.38 % after big rises (t 1.31, 28 cases). The Spearman correlation with the scaled rise is +0.17.
- **F6:** Per case, the unusual move is +0.50 %, 1.7 times the 0.30 % cost of a trade. The total move is +0.23 %, only 0.8 times that cost, because the coin's normal drift works against the short (−0.27 %). The book's Sharpe is −0.05.

## Ideas
- `098-02.g2.b1_light-volume-fade-all-coins` (from F1, F2, F3): In a rising, calm market, a day closing near the top of its own range on volume light against its recent days is followed by a larger fall over the next two days. The nearer the high and the lighter the volume, the larger the fall.
- `098-02.g2.b2_big-rise-strong-close-fade` (from F4, F5, F6): In a rising, calm market, a day that closes near the top of its own range after a rise large against the coin's recent daily swing is followed by a fall over the next two days. The larger the rise against its usual swing, and the nearer the close to the high, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
