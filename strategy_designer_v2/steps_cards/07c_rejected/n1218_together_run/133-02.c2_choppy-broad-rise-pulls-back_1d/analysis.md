---
line: 7.c no effect
backtest: 133-02.c2_choppy-broad-rise-pulls-back_1d
idea tested: 133-02.c2_choppy-broad-rise-pulls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4594 USD
---
## Findings
- **F1:** The explore half shows a pullback that the full test does not. Replicating step 5's cases on windows w1 to w18 gives 225 cases on 122 days, with a mean unusual 5-day move of +2.64 % in the short direction (clustered t 2.52). Over all windows step 5 found -0.02 % (t -0.04, 845 cases). So the later check windows must carry about 620 cases in which broad choppy rallies did not pull back, or kept rising.
- **F2:** Where the pullback shows in the explore half, it is graded.
- **F3:** Outside the choppy trend the same broad 3-day rise does not revert.
- **F4:** Inside choppy, the pullback is larger in calm than in agitated markets.
- **F5:** The explore-half pullback is concentrated in time and in the years with more coins.
- **F6:** In the explore half the reversal after a broad choppy rise is already there at shorter horizons. On the grid it is -1.18 % unusual the next day (393 cases, t -4.23) and -2.1 % over 3 days (127, t -2.81). On costs: over all windows the total move per case is -0.72 % against a 0.33 % round-trip cost, so the book lost before costs and costs add to the loss.

## Ideas
- `133-02.c2.c1_calm-choppy-broad-rise-pullback` (from F1, F2, F4): In a choppy, calm market, when a coin has risen over the last 3 days while most of the run's coins rose with it, it falls back over the next 5 days. The pullback is larger the larger the share of coins that rose alongside it.
- `133-02.c2.c2_agitated-bull-broad-rise-continues` (from F3): In a rising, agitated market, when a coin has risen over the last 3 days while most of the run's coins rose with it, it keeps rising over the next 5 days. The further rise is larger the larger the share of coins that rose alongside it.
- `133-02.c2.c3_choppy-broad-rise-next-day-giveback` (from F2, F6): In a choppy market, when a coin has risen over the last 3 days while most of the run's coins rose with it, it falls back over the next day. The pullback is larger the larger the share of coins that rose alongside it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
