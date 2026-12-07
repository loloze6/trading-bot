---
line: 7.g patterns
backtest: 103-01.b2_wide-range-day-3-day-rise_1d
idea tested: 103-01.b2_wide-range-day-3-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4230 USD
---
## Findings
- **F1:** In rising agitated bars (non-overlapping grids), the size of the day's lower shadow as a share of its range ((min(open, close) − low) / (high − low)) is graded against the next 3 days' excess return. By quartile from the smallest shadow (median 0.07) to the largest (median 0.58), the mean excess was +1.81 %, +0.52 %, −0.44 % and −1.02 %, with 151 cases each. The day-clustered rank t was −2.48 at 3 days (341 days) and −2.57 at 5 days (204 days). This stands out, but only modestly, against the roughly 60 feature-by-horizon readings examined.
- **F2:** Where the close sits in the day's range carries nothing on its own. The Spearman rho of close location against excess return was −0.009, 0.026, 0.007 and −0.067 at 1, 3, 5 and 10 days, with t between −0.88 and 0.64. So F1 is about the shadow below the body, not about a high or low close.
- **F3:** The tested range multiple is not graded in these bars. Its 5-day quintiles from narrowest to widest gave +1.24 %, +0.65 %, +1.43 %, −0.40 % and −0.07 % (about 60 cases each), with rho −0.097 (t −1.67). The day-clustered t was 0.77 at 3 days and −0.72 at 5 days. In the trades, the highest entry-forecast quartile (forecast 20) netted +1.89 % against +6.20 % for the second.
- **F4:** Wide days (top third of the range multiple) beat narrow days over 3 days whether they closed down (+1.39 %, n 79) or up (+1.18 %, n 90), against −0.65 % and +0.96 % for narrow days. This does not reproduce the verdict's wide-down-day check on all windows (−0.06 %, n 247), so it is not taken as a finding of an effect.
- **F5:** The other angles stayed within noise once cases on the same day were counted as one piece of evidence:

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `103-01.b2.g1_agitated-uptrend-short-lower-shadow` (from F1, F2): In a rising, agitated market, the smaller the share of a day's high-to-low range that lies below the lower of its open and close (its lower shadow), the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
