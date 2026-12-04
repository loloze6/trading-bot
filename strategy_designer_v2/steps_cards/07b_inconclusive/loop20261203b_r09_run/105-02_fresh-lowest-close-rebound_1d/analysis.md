---
line: 7.b inconclusive
backtest: 105-02_fresh-lowest-close-rebound_1d
idea tested: 105-02_fresh-lowest-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3846 USD
---
## Findings
- **F1:** Step 5's result points the way the idea predicts but falls short of the bar: the freshest-low third beat the oldest-low third by +2.15 % over 5 days, with a Welch t of 1.85 against the 2.00 needed. The fresh third's own excess over holding was +1.66 %, and each third held 155 grid cases.
- **F2:** The test is thin, not crowded. The falling agitated regime covers only 11 % of the coins' days. In the explore half only 4 of the 12 coins enter it (BCH, BTC, LTC, XMR), giving 89 non-overlapping 5-day regime cases.
- **F3:** The effect points the same way on every coin that enters the regime, but no single coin can show it. Fresh minus old over 5 days is BTC +2.4 % (t 0.59), LTC +4.0 % (t 0.65), BCH +8.3 % and XMR +13.4 %, the last two with only 2 to 4 cases per third.
- **F4:** In the regime, how recently the coin set its 30-day low is what grades the next 5 days, not how far it fell or how far it has bounced. Days since the low have a Spearman rho of -0.27 (p 0.025) against the 5-day excess return; the 20-day return has -0.06 and the distance above the 30-day low has -0.04, as the brief claims.
- **F5:** The grading sits at the freshest lows. The mean 5-day excess is +12.7 % on the day of the low (6 cases) and +10.2 % 3 to 5 days after it (8 cases, t 3.05). It falls to -0.4 % at 6 to 10 days, +1.0 % at 11 to 20 days and +1.7 % at 21 to 29 days.
- **F6:** The planned 5-day horizon is where the effect shows. Fresh minus old is +0.24 % over 1 day (t 0.42) and +0.47 % over 3 days (t 0.30). It rises to +4.2 % over 5 days (t 1.40) and +8.8 % over 10 days (t 1.41), so the test did not look at the wrong horizon.
- **F7:** By year the evidence is still small and mixed. 2021 gives +10.2 % fresh minus old (t 2.02, 19 against 7 cases); 2019 gives -12.3 % on 4 against 3 cases. That is what too few regime cases looks like, not an effect that reverses.
- **F8:** The idea's size per signal case is not yet established. The unusual move is -0.65 % (t -0.97, over 126 days) and the total move is -0.16 %, against a trade cost of 0.34 %. A clear answer needs more regime cases.

## Ideas
- `105-02.b1_fresh-low-rebound-more-coins` (from F1, F2, F3, F4, F7): In a falling, agitated market, the fewer days since the coin's lowest close of the past 30 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
