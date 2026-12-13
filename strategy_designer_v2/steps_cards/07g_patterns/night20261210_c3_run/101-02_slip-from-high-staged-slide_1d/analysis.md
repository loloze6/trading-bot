---
line: 7.g patterns
backtest: 101-02_slip-from-high-staged-slide_1d
idea tested: 101-02_slip-from-high-staged-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4305 USD
---
## Findings
- **F1:** In rising calm bars, how far the close sits below its 20-day highest close, in 30-day usual daily moves, ranks the next days' excess return in the idea's direction at every horizon tried: Spearman rho 0.186 over 5 days (233 non-overlapping cases, p 0.004), 0.305 over 10 days (115 cases, p 0.001) and 0.388 over 20 days (56 cases, p 0.003). Top-minus-bottom-third Welch t was 3.22, 3.11 and 2.59. This stood out among 9 features tested at 3 horizons.
- **F2:** Over the 10 days from the signal's close, the deepest quartile of slips (mean −4.1 usual moves) returned −2.7 % raw, −5.8 % after the coin's drift, with 58.6 % of cases down. The shallowest quartile (−0.1) returned +10.8 % raw (t 2.34) and +7.8 % excess, with 24.1 % down. That excess move is 20 times the 0.29 % cost of a trade, but the deep quartile's raw fall alone has only t −1.33 on 29 cases.
- **F3:** On overlapping rising-calm bars, the deep-slip quartile's mean return grows more negative with the horizon: −0.07 % at 3 days, −0.51 % at 7, −2.17 % at 10 and −4.96 % at 15. The other bars rise by +1.6 %, +4.4 %, +7.2 % and +12.0 % over the same spans. On the 20-day grid, the slip ranks days 0 to 5 weakly (rho 0.074) and days 5 to 20 more strongly (rho 0.245, 56 cases).
- **F4:** The 10-day relation points the same way in both halves of the explore period and on the main coins:
- **F5:** The book loses most where the slip is shallow. On rising-calm bars of the shallowest slip quartile the forecast averages only −0.36, yet the position averages −1.30 of the book. Its one-day gain there is −1.76 % per bar (304 bars), against −0.31 % in the deepest quartile (301 bars). The book holds large shorts into the near-high bars that rise most, through its 20-bar minimum hold and its volatility sizing.
- **F6:** Being in rising calm alone gives no short edge. Its mean excess return is +0.59 % over 5 days (t 0.76, 283 cases), +0.85 % over 10 (t 0.53) and +2.24 % over 20 (t 0.64), and the raw return over 20 days is +8.5 %. A short earns only where the slip is deep. The rise near the high (F2) is the long continuation the regime map already holds (calm rise near recent high and its relatives), so it is not a discovery.

## Ideas
- `101-02.g1_deep-slip-ten-day-slide` (from F1, F2, F3, F4, F5, F6): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 10 days from that close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
