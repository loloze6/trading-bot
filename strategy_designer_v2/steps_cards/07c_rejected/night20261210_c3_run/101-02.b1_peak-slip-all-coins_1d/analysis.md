---
line: 7.c no effect
backtest: 101-02.b1_peak-slip-all-coins_1d
idea tested: 101-02.b1_peak-slip-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3977 USD
---
## Findings
- **F1:** Measured from the slip's own close rather than from day 5, the tested effect is present in rising calm markets. The day-clustered slope of the excess return on the raw slip is positive (deeper slip, lower return) at every horizon: t 2.40 over 5 days (233 cases, 132 days), t 2.40 over 10 days (115 cases, 64 days) and t 2.67 over 20 days (56 cases, 31 days). Over the plan's days 5 to 20 it drops to t 1.76, and days 0 to 5 give only t 1.26.
- **F2:** The effect is graded by depth over 10 days in rising calm. Excess return is +11.1 % at the 20-day high (19 cases), +2.2 % for slips of 0 to -1 usual move (25), +2.7 % for -1 to -2 (28), -5.1 % for -2 to -4 (30) and -4.8 % below -4 (13). The share of cases ending higher falls from 79 % to 40-46 %.
- **F3:** The tested measure diluted the effect. The plan read the standardised, squared forecast over days 5 to 20, and step 5 found t +0.48. On the same rising-calm grid, the recorded forecast gives t 2.60 over 5 days, t 2.01 over 10 days and t 1.79 over 20 days. So the idea's signal works, but mostly in the first ten days after the slip, which the plan's window skipped.
- **F4:** Deep slips (below -2 usual moves) underperform the coin's normal drift by -5.0 % over 10 days (t -2.89, 43 cases). Their raw return is only -1.4 % (t -0.83), so a short there beats holding but earns little outright. This matches the book: Sharpe -1.73, -44.5 bps a day while in a position on 93 % of regime days, short in a market that kept rising.
- **F5:** A large part of the slope comes from coins at their 20-day high rising strongly, +22.1 % excess over 20 days. With only closes below the high kept, the slope's t is 1.47 over 5 days, 1.74 over 10 days and 2.06 over 20 days.
- **F6:** The 10-day pattern holds in both halves of the explored windows. Deep slips gave -3.7 % in w1-w12 and -5.6 % in w13-w18, against +2.7 % / +2.3 % for shallow slips and +11.6 % / +10.6 % at the high. It is clearest on BTC and ETH (5-day slope t 2.39) and weaker on the other coins (t 1.11, 86 cases).
- **F7:** The deep slip is not only a rising-calm effect. Over 10 days, slips deeper than -3 underperform in other regimes too (-3.0 %, 183 cases), but by less than in rising calm (-5.2 %, 25 cases).

## Ideas
- `101-02.b1.c1_calm-uptrend-slip-next-ten-days` (from F1, F2, F3, F4, F6): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 10 days counted from that close.
- `101-02.b1.c2_calm-uptrend-slip-twenty-days` (from F1, F3, F5): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 20 days counted from that close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
