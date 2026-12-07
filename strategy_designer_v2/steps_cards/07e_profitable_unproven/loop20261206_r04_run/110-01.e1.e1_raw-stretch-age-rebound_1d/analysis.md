---
line: 7.e profitable but not proven
backtest: 110-01.e1.e1_raw-stretch-age-rebound_1d
idea tested: 110-01.e1.e1_raw-stretch-age-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4050 USD
---
## Findings
- **F1:** The book earns 43.8 bps per coin-day in the regime (406 coin-days), and its timing part is 26.2 bps, but that part is not the idea's: position size and the next day's return are barely correlated (Spearman 0.067, p 0.18), while the coin itself rises 55.8 bps a day in falling agitated (t 2.70) against 26.9 bps outside it, so the book earns mainly by being long the coin in the regime.
- **F2:** The gain is spread over the coins, but one window carries over half of it: per coin-day, BTC 47.3 bps (168), LTC 36.2 (172), XRP 69.7 (19) and ZEC 48.7 (47); w17 holds 0.95 of the 1.78 total, and without w17 the book earns 37.2 bps against 54.0 bps for the coin; the top 30 coin-days hold 1.11 of the total.
- **F3:** Inside the regime, the coin's 60-day return grades the rise that follows: on the 5-day grid, Spearman 0.47 (p 0.0009, n 48), with low, mid and high terciles of excess 5-day return at -4.54 %, +4.19 % and +7.49 %; on next-day returns, Spearman 0.21 (p 0.0008, n 246), with terciles at -30, +84 and +168 bps.
- **F4:** The distance from the 60-day high points the same way: a shallower drawdown is followed by a larger rise, Spearman 0.23 on the 5-day grid (p 0.07, n 64), with terciles at -1.12 %, +3.15 % and +6.25 %; on next-day returns the terciles are +17, +72 and +140 bps.
- **F5:** A calmer last 20 days is followed by a larger 5-day rise: on the 5-day grid, Spearman -0.30 (p 0.010, n 73), with terciles at +6.24 %, +2.93 % and -2.01 %; on next-day returns the correlation is not significant (Spearman -0.03, p 0.54), though the low-volatility tercile is highest (142 against 24 bps).
- **F6:** The brief's long lower shadow does not show up here: on the 5-day grid, Spearman -0.12 (p 0.32, n 76), with terciles falling from +2.79 % to +2.56 % to +1.35 %.
- **F7:** The tested idea's size is below cost: its unusual move is -0.54 % (t -0.49) and its total move +0.12 %, which is 0.4 times the 0.29 % cost of a trade; regime age counted inside windows correlates positively (5-day grid Spearman 0.28, p 0.013), but step 5's slope t over all windows is only 0.23.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `110-01.e1.e1.e1_shallow-decline-recovery-continuation` (from F1, F3, F4): In a falling, agitated market, the higher the coin's 60-day return (the shallower its decline over the past 60 days), the larger its rise over the next 5 days.
- `110-01.e1.e1.e2_quieting-decline-rise` (from F1, F5): In a falling, agitated market, the calmer the coin's daily swings over the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
