---
line: 7.c no effect
backtest: 133-02.c1_positive-autocorrelation-day-reverses_1d
idea tested: 133-02.c1_positive-autocorrelation-day-reverses
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4540 USD
---
## Findings
- **F1:** Over one day the fade the plan tested is not there at a size that pays. In step 5 the main measure is -0.48 bps with t -0.09 over 10825 cases on 2938 days, and the unusual move is +0.11 % per case (t 0.91), 0.016 of a usual move and 0.4 times the 0.28 % cost of a trade. On the explore half, the book's own in-regime position gain is +16.2 bps (t 1.59, 2454 cases, 1135 days).
- **F2:** The brief's "continuation where the coefficient is positive" points the wrong way. On the 1-day grid of the explore half, the next-day move signed in the last day's direction is -37.0 bps (t -1.42, 1445 cases, 673 days) when the 60-day lag-one autocorrelation is positive and +1.6 bps (t 0.13, 3930 cases) when it is negative. A regression of the signed next-day move on autocorrelation × the last day's move in 60-day deviations has slope -0.0165 with t -3.34 (5375 cases), the opposite sign to the theory.
- **F3:** The failure is mirror-shaped. With a positive autocorrelation, moves of 1.5 to 2 deviations reverse by +209 bps (t 2.84, 107 cases, 90 days), and fade gain rises with autocorrelation × |move| (slope 0.025, t 2.38, 1445 cases). With a non-positive autocorrelation, moves above 2 deviations continue the next day: the fade loses -131 bps (t -1.92, 213 cases, 143 days).
- **F4:** Only the highest autocorrelation fifth carries the fade: +57.6 bps (t 1.91, 1075 cases, mean coefficient 0.10). The other four fifths range from -22.6 to +17.5 bps with no order. The 30-day coefficient shows no gradient across its fifths (+14 to +26 bps, all t under 1.1).
- **F5:** Where the coefficient is positive, the fade holds in a falling trend: +75.7 bps (t 2.23, 349 cases, 198 days). It is weaker in a rising trend (+31.8 bps, t 0.98) and in a choppy trend (+26.4 bps, t 0.35). In agitated markets it turns negative (-24.0 bps, t -0.55), against calm +48.4 bps (t 1.54).
- **F6:** The positive-autocorrelation reversal is spread over time rather than one episode. Its fade mean is positive in 14 of the 17 explore windows with at least 12 cases. Both sides contribute: long after a down day +48.7 bps (t 1.08), short after an up day +26.7 bps (t 0.82).
- **F7:** The reversal after a positive coefficient builds past one day, to sizes that would cover a trade's cost. The move signed in the last day's direction on non-overlapping grids is -69 bps over 2 days (t -1.50, 703 cases) and -97 bps over 3 days (t -1.44, 470 cases), against the 0.28 % cost. It is gone by 5 days (+49 bps, t 0.40).

## Ideas
- `133-02.c1.c1_fitted-autocorrelation-flips-next-day` (from F2, F3): When a coin's last day's move times its rolling 60-day lag-one autocorrelation of daily returns is positive, the next day moves against the last day's move. When that product is negative, the next day carries the last day's move on. In both cases the move is larger the larger the coefficient times the last day's move in its 60-day standard deviations.
- `133-02.c1.c2_falling-market-positive-autocorrelation-fade` (from F5, F3): In a falling market, when a coin's rolling 60-day lag-one autocorrelation of daily returns is positive, the next day moves against the last day's move. The reversal is larger the larger the last day's move in its 60-day standard deviations.
- `133-02.c1.c3_positive-autocorrelation-three-day-reversal` (from F7, F1, F6): When a coin's rolling 60-day lag-one autocorrelation of daily returns is positive, the coin moves against the last day's move over the next three days. The reversal is larger the larger the last day's move in its 60-day standard deviations.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
