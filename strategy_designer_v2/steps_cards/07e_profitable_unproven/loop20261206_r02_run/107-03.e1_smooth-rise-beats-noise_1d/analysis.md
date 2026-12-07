---
line: 7.e profitable but not proven
backtest: 107-03.e1_smooth-rise-beats-noise_1d
idea tested: 107-03.e1_smooth-rise-beats-noise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4485 USD
---
## Findings
- **F1:** The book's gain on rising calm days is part market rise and part timing: a mean of 46.5 bps a day over 842 regime days (t 4.00), of which 18.9 bps is the coins' own drift times the position held and 27.6 bps is timing (t 2.40). Holding the same coins on the same days earned 54.5 bps a day, and the coins' next-day return was 41.9 bps on coin-days in a position against 18.6 bps on coin-days out of one.
- **F2:** Two coins and a few days carry the gain. BTC (41 % of the summed contributions, 459 days) and ETH (49 %, 435 days) make 91 %, while ALGO, BCH, DOGE and LTC each lose. The top 20 of 842 days carry 2.80 of the 3.91 total. The years 2016, 2017 and 2020 give 3.66 of it, against 0.04 in 2019 and 0.13 in 2021.
- **F3:** What predicts the next days in rising calm is the level of the forecast (the 20-day risk-adjusted return, standardised against its own past 60 values), not its rise. On the non-overlapping grid with day-clustered t, the forecast's slope has t 2.91 at 3 days (467 cases), 2.78 at 5 days (277) and 2.40 at 10 days (139). The forecast's change over the horizon has t of only 0.53, 1.26 and 1.20. This explains why the size measured on rises of the forecast is -0.24 % (t -0.30): the book earns on high levels held, not on fresh signals.
- **F4:** Standardising against the coin's own recent history adds to the raw measure. The raw 20-day return over its 20-day swing has clustered t 1.93 (3 days), 2.16 (5 days) and 2.23 (10 days), all below the standardised forecast at 3 and 5 days. The raw 20-day return alone has t 1.23, 1.31 and 1.58, so scaling by noise beats the size of the rise.
- **F5:** The brief's own footprint, the share of up days, adds nothing once the size of the rise is fixed: its partial t given the 20-day return is 0.19 at 3 days, 0.18 at 5 days and 0.35 at 10 days. Its raw slope has t 0.48 to 1.68 across horizons.
- **F6:** The effect is graded at longer horizons. Over 10 days, the terciles of a positive 20-day return-to-swing ratio (mean ratio 0.27, 1.00, 2.19) are followed by unusual moves of +2.30 %, +3.17 % and +6.75 % (27, 26 and 27 cases). At 5 days the top quartile's +4.99 % stands above flat lower quartiles of +2.19 %, +1.78 % and +1.36 %. Rising calm cases with a ratio at or below 0 move -2.75 % against the drift over 5 days (64 cases).
- **F7:** The 5-day slope of the ratio is positive in every coin with enough cases (BTC t 1.31, ETH 1.28, LTC 1.37, XRP 1.26, ZEC 0.13). Outside BTC and ETH it is t 1.41 on 84 cases. By year it is mixed: 2016 t 0.87, 2017 -0.10, 2019 -0.43, 2020 1.27, 2021 0.68. The effect is broad in sign but thin in any one slice.

## Ideas
- `107-03.e1.e1_smooth-rise-above-own-past` (from F3, F4, F7): In a rising, calm market, the further a coin's 20-day return measured in its own 20-day daily swings stands above where that measure has been over the past two months, the more the coin rises over the next 3 days.
- `107-03.e1.e2_smooth-rise-ten-day-continuation` (from F6, F3, F4): In a rising, calm market, the larger a coin's 20-day return relative to the size of its daily swings over those 20 days, the more the coin rises over the next 10 days.
- `107-03.e1.e3_very-smooth-climbers-lead` (from F6, F1): In a rising, calm market, the smoother a coin's 20-day rise against its daily swings, the more it rises over the next 5 days. The rise grows fastest in the coins whose rise is several times their usual 20-day swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
