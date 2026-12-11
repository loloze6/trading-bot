---
line: 7.c no effect
backtest: 122-02_falling-market-drawdown-extends_1d
idea tested: 122-02_falling-market-drawdown-extends
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3645 USD
---
## Findings
- **F1:** The tested effect is absent in the falling regime as a whole. On the non-overlapping grid, the slope of the 20-day excess return on the distance below the 60-day closing high has t -0.53 over 158 cases. It is also negative at the other horizons: t -1.72 at 5 days (678 cases), -1.61 at 10 days (332) and -1.19 at 40 days (64). The step-5 verdict agrees (slope t -0.54, unusual move +0.91 % per case with t 0.51 against a normal drift of -3.36 %).
- **F2:** The pooled falling regime hides two opposite effects that cancel out.
- **F3:** In falling calm the continuation shows over 20 days but barely over 10. At 10 days the depth slope has t +0.69 and the past 20-day slope t +1.24 over 167 cases, against t +2.22 and +2.94 at 20 days.
- **F4:** The response to depth is not monotonic in the falling regime.
- **F5:** The rebound is concentrated in one year: 2018 alone gives a depth slope t of -3.56 over 52 cases. 2019, 2020 and 2021 sit between t -0.60 and +0.66.
- **F6:** The idea runs the other way by coin as well: no coin reaches |t| 1, and the per-coin depth t ranges from -0.73 (XRP) to +0.45 (LTC).
- **F7:** Continuation after a fall from the 60-day high is clearest in rising markets, not falling ones. The depth slope t is +3.84 at 5 days, +3.57 at 10, +2.13 at 20 and +3.00 at 40 days. This contradicts the brief's claim that the falling state carries the effect; the brief does not name a rising market, so this is off the theme.

## Ideas
- `122-02.c1_calm-falling-drawdown-extends` (from F2, F3, F1): In a falling, calm market, the further a coin's close sits below its highest close of the past 60 days, the more it falls over the next 20 days.
- `122-02.c2_calm-bear-weakness-continues` (from F2, F3): In a falling, calm market, the more a coin has fallen over the past 20 days, the more it falls over the next 20 days.
- `122-02.c3_agitated-bear-weakness-rebounds` (from F2, F4, F5): In a falling, agitated market, the more a coin has fallen over the past 20 days, the more it rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
