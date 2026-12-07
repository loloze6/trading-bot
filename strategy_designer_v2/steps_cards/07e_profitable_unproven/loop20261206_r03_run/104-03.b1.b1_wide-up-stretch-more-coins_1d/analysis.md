---
line: 7.e profitable but not proven
backtest: 104-03.b1.b1_wide-up-stretch-more-coins_1d
idea tested: 104-03.b1.b1_wide-up-stretch-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4633 USD
---
## Findings
- **F1:** Most of the book's gain comes from the market's own rise, not from timing: on 1025 regime days it earns 14.5 bps a day (t 2.52), of which 9.95 bps is the position (mean 0.28) times the coins' mean daily return; timing adds only 5.18 bps (t 0.90).
- **F2:** The gain sits in a few rising stretches. 2017 alone gives +2.27 of the summed daily returns (+3.10 over all years), and windows w5 (+1.36) and w16 (+1.15) give 2.51 of it. Those are the windows where the coins themselves rose most (coin sums +3.40 and +4.01), and w17, w18, w7 and w12 are all negative.
- **F3:** Two coins carry the book: BTC (+1.58) and ETH (+1.21) give 2.78 of +3.10. ATOM (-0.23, timing -0.48) and DOGE (-0.03) lose.
- **F4:** At the plan's 5-day horizon the stretch does not grade the move:
- **F5:** Over 10 days the same up-close stretch does grade the rise: slope t 2.11 (77 cases), against t -0.31 after down-closes (68 cases). Over 20 days the slope is t 1.84 (34 cases).
- **F6:** Over 10 days in the regime, the past return carries more than the width of the range:
- **F7:** The swing-scaled 10-day return's link to the next 10 days is positive:

## Ideas
- `104-03.b1.b1.e1_wide-up-stretch-ten-days` (from F4, F5): In a rising, agitated market, when a coin's close is higher than it was 3 days ago, the wider its high-to-low range over those 3 days against its average daily range over the past 20 days, the larger its rise over the next 10 days.
- `104-03.b1.b1.e2_agitated-swing-scaled-short-push` (from F1, F6): In a rising, agitated market, the larger a coin's 3-day return measured in units of its daily swing over the past 20 days, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
