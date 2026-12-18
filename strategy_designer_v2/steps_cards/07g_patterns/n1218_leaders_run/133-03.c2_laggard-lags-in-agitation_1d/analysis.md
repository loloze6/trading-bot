---
line: 7.g patterns
backtest: 133-03.c2_laggard-lags-in-agitation_1d
idea tested: 133-03.c2_laggard-lags-in-agitation
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4271 USD
---
## Findings
- **F1:** In an agitated market, after the other coins' largest 5-day rises (top fifth of their mean 5-day log move), the coin's next 5-day return beat its normal drift by +3.91 %. That is t 2.66 by day, over 217 cases on 77 days, a strength of 0.32. The bottom fifth gave −1.94 % (t −0.74), and the middle fifths were mixed (−0.78 %, +2.79 %, −0.67 %).
- **F2:** The same move is there when the situation is read from the leaders instead of the average. In an agitated market, after the top third of the other coins made their largest 5-day rises (top fifth), the coin's next 5 days beat its drift by +3.57 % (t 2.18, 223 cases on 72 days, strength 0.28). The other four fifths ranged from −0.80 % to +0.63 %, all with |t| < 0.6.
- **F3:** The F1 effect is the market's move and not the coin's own momentum. In an agitated market, the coin's own 5-day move does not grade its next 5 days: its top fifth gave +0.52 % (t 0.32), its bottom fifth −0.63 % (t −0.31).
- **F4:** Inside an agitated market, the F1 cases are strongest in a rising trend: +4.56 % (t 2.37, 144 cases on 63 days). In a choppy trend they gave +2.69 % (t 1.05, 41 cases), and in a falling trend +2.54 % (t 0.91, 32 cases).
- **F5:** The F1 effect is uneven across time, so it may be fragile. One window carries much of it: w16 gave +9.18 % (t 2.90, 65 cases on 13 days), and the year 2021 gave +6.64 % (t 2.76, 108 cases on 19 days). Windows w1 and w10 point the other way (−3.68 % and −7.89 %). Six of the eight coins are positive, with BTC at +2.93 % (t 2.04, 56 cases) and XMR at +6.43 % (t 3.16, 21 cases).
- **F6:** The brief's gap does not grade the coin's later move against the market. The coin's 5-day move minus the market's ranked against its next 5-day relative return gives Spearman rho between −0.14 and +0.02 in every trend × agitation cell, with p ≥ 0.08 in all nine. In an agitated market, the relative return by gap fifth runs −1.92 %, +0.48 %, −1.42 %, +0.97 %, −1.84 %, with no order.
- **F7:** In a calm market, the other coins' 5-day move scaled by the coin's usual 5-day swing ranks with the coin's next 5-day unusual return at Spearman rho 0.139 (p 0.0002, 920 cases). Cases on the same day are not grouped here, so that p overstates. The fifths are not ordered: the second-lowest gave −2.37 % (t −1.99) and the top +1.69 % (t 1.08).
- **F8:** The F1 move per case is about 3.9 %, against 0.27 % for one trade. The tested laggard underweight lost −19.6 bps a day on days in a position, at a Sharpe of −0.32. Its active bars were concentrated in 2021 (151 of 274), when agitated markets rose broadly.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.c2.g1_agitated-market-wide-rise-follows` (from F1, F2, F3, F4, F5, F8): In an agitated market, the more the other coins of the market have risen together over the past 5 days, measured against the coin's own usual 5-day swing, the more the coin rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
