---
line: 7.c no effect
backtest: 133-01.e2.e1.e1_young-calm-uptrend-continues_1d
idea tested: 133-01.e2.e1.e1_young-calm-uptrend-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5517 USD
---
## Findings
- **F1:** The tested age effect is not in the data: across rising calm cells, the slope of excess return on the uptrend's age is negative but cannot be told from zero at every horizon (10 days: t −0.69, 72 cells; 5 days: t −1.41, 142 cells; 1 day: t −0.96, 722 cells), matching step 5's slope t of +0.047 on 158 cells.
- **F2:** Age does not shrink the gain smoothly; the gain peaks and then reverses. Excess 10-day return is +1.7 % at ages 1–20 days (30 cells), +9.5 % at 20–34 days (13 cells, t 1.24, 77 % up), then −2.0 %, −4.2 % and −1.3 % at 34–55, 55–90 and over 90 days. The 5-day horizon shows the same shape (+6.8 % at 20–34 days, t 1.61; −2.1 % at 55–90 days).
- **F3:** What the market did follow in rising calm was the brief's own volume lean. The 10-day share of volume on up days minus down days predicts the next 10 days' excess return (slope 0.178, t 2.68, 65 cells, corr 0.32), and also 5 days (t 2.26, 130 cells) and 3 days (t 2.04, 219 cells).
- **F4:** The lean's effect sits in its top quartile. Over the next 10 days that quartile gains +13.1 % excess (t 2.12, 16 cells, 87.5 % up), while the other three quartiles lose −1.8 % to −3.6 %. Over the next 5 days the top quartile gains +6.5 % (t 2.09, 33 cells, 70 % up) against −2.4 % to +0.6 % for the rest.
- **F5:** The volume lean beyond the count of up days stays positive at every horizon from 1 to 10 days. This is the volume-weighted lean minus the plain up-day-count lean (count lean alone: t 0.93 at 1 day, 1.98 at 10 days), and its slope t is 2.53 at 1 day (670 cells), 2.29 at 3 days (219), 2.06 at 5 days (130) and 2.26 at 10 days (65).
- **F6:** Much of the plain lean's 10-day effect is the coin's own recent path. With the 10-day price return beside it, the 10-day lean falls to t 0.88 at 10 days (its price return t 1.14) and to t 1.07 at 3 days. The 5-day lean keeps t 2.13 at 3 days alongside its 5-day price return (t −0.37).
- **F7:** The lean's support is uneven across coins and years. The 10-day excess return is positive in 2019 (+2.6 %, 13 cells) and 2020 (+3.6 %, 36 cells) but negative in 2021 (−2.7 %, 23 cells), and in the coins BTC, XRP and ZEC but not ETH (−0.1 %, 31 cells).

## Ideas
- `133-01.e2.e1.e1.c1_up-day-volume-excess-short-horizon` (from F5, F6, F3): In a rising calm market, the more a coin's volume over its last 10 days has traded on up days rather than down days, beyond what its count of up days alone shows, the more the coin rises over the next 3 days.
- `133-01.e2.e1.e1.c2_up-day-volume-lean-continues` (from F3, F4, F7): In a rising calm market, the more of a coin's volume over its last 10 days traded on up days rather than down days, the more the coin rises over the next 10 days.
- `133-01.e2.e1.e1.c3_five-day-volume-lean-three-days` (from F6, F3): In a rising calm market, the more of a coin's volume over its last 5 days traded on up days rather than down days, the more the coin rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
