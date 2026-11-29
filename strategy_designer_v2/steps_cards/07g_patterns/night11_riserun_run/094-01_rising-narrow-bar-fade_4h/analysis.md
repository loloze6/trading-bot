---
line: 7.g patterns
backtest: 094-01_rising-narrow-bar-fade_4h
idea tested: 094-01_rising-narrow-bar-fade
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6279 USD
---
## Findings
- **F1:** In the rising profile, the next 6-bar return falls steadily as the 4-hour bar narrows when measured against the coin's drift in rising markets. Per-coin narrowness quintiles run from narrowest to widest: -0.83 % (t -3.58, 952 cases, 571 days), -0.49 % (t -2.34), -0.20 %, -0.07 %, +1.44 % (t 1.36). Outside rising markets the slope on log range ratio is flat (t 0.75, 4571 cases), against t 2.66 inside (4749 cases).
- **F2:** The narrow-bar lag is real only against the rising drift; the coin does not actually fall. The total 6-bar return after the narrowest quintile is -0.12 % (t -0.55), and after the other quintiles it is +0.21 % to +2.15 %. Over 12 bars the narrowest quintile is -0.03 % while the widest is +2.56 % (t 4.20). So the tested short captures a total move of -0.24 % per case, -1.0 times the 0.24 % cost of a trade, and the book's Sharpe is -1.25.
- **F3:** The lag at the narrow end is about twice as large in a rising agitated market as in a rising calm one. The narrowest quintile is -1.33 % against the rising drift when agitated (t -3.80, 301 cases, 223 days), against -0.59 % when calm (t -2.13, 651 cases, 410 days). Agitation was read here as the 30-day swing ranked over the window's last 60 days, not the past year.
- **F4:** The narrow-end lag holds in both halves of the explored windows: the narrowest quintile is -0.75 % in w1-9 (t -2.17, 370 cases) and -0.88 % in w10-18 (t -2.84, 582 cases). The coin slopes are positive on 7 of 8 coins, and only ADA's reaches t 2 (2.76).
- **F5:** The book's losses come from shorting into strong rises. On its worst 1 % of coin-days the coin rose by a median of +11.0 %; on its best 1 % the coin fell by a median of -9.8 %.
- **F6:** Outside rising markets, the past 6-bar move reverses only in falling markets.

## Ideas
- `094-01.g1_rising-agitated-quiet-bar-fade` (from F1, F2, F3, F4): In a rising, agitated market, the narrower a 4-hour bar's high-low range against the coin's average 4-hour range over the past 14 days, the weaker the coin's return over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
