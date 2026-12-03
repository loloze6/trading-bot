---
line: 7.c no effect
backtest: 077-02.g2_choppy-calm-swing-rise-carries_1d
idea tested: 077-02.g2_choppy-calm-swing-rise-carries
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4031 USD
---
## Findings
- **F1:** The tested carry is absent in choppy calm. On the 7-day grid of choppy calm bars (54 cases in the explore windows), the 14-day swing-scaled move does not rank the next 7 days at all (Spearman −0.013). Its top quintile (mean z +2.42) is followed by an unusual move of −1.82 % (t −0.42) over 7 days and −9.43 % (t −1.38) over 14 days, against −1.00 % and −5.97 % for the bottom quintile.
- **F2:** Step 5 agrees with F1. Over 182 cases on 146 days the unusual 7-bar move after a bet is +0.53 % (t 0.40), only 0.012 of the coin's usual 13.11 % move. Of the +1.27 % total move per case, +0.74 % is the coin's normal drift. The book's step-6 profit (Sharpe 1.29) therefore rests mostly on being long in a rising stretch, not on the swing-scaled rise.
- **F3:** What the market did instead, over the week, is reverse the most recent move. The 5-day swing-scaled move ranks the next 7 days negatively (Spearman −0.330, p 0.018, 51 cases). Its bottom quintile (mean z −1.14) is followed by +10.63 % unusual (t 2.23, 11 cases) and +3.14 % over 3 days (t 2.16). Cases after a 5-day rise lose −4.74 % (t −1.64, 33 cases).
- **F4:** The rebound after a 5-day swing-scaled fall is graded but thin. Over 7 days the deeper half of the falls (mean z −1.12) gains +10.63 % (t 2.23, 9 cases) against +1.00 % (t 0.22, 9 cases) for the shallower half. It is positive in 2019 (+1.70 %), 2020 (+4.32 %) and 2021 (+7.54 %), and on 4 of 5 coins (XMR −2.15 %).
- **F5:** The rebound is not stable across horizons. On a 5-day grid the lowest quartile of the 5-day move gives −2.88 % (t −0.91), and the top quartile gives +3.94 % (t 2.43). So F3 and F4 are a weak, sample-sized reading, not an established effect.
- **F6:** The longer stretch points to continuation on the short side, not on the long side. After the two lowest quintiles of the 30-day swing-scaled move, the next 14 days fall −11.97 % (t −3.05) and −12.48 % (t −3.83). The three upper quintiles give +3.38 %, −5.90 % and −2.34 % over 14 days, with no graded carry on the long side.

## Ideas
- `077-02.g2.c1_choppy-calm-swing-dip-rebounds` (from F1, F3, F4, F5): In a choppy, calm market, a coin whose 5-day return is large and negative against its own daily swing over the past 30 days rises over the next 7 days, and the larger that swing-scaled fall, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
