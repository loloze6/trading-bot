---
line: 7.g patterns
backtest: 133-02.c1_positive-autocorrelation-day-reverses_1d
idea tested: 133-02.c1_positive-autocorrelation-day-reverses
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4129 USD
---
## Findings
- **F1:** The day after a large move in either direction, the coin rises more than its usual drift, and the rise grows with the move's size in 60-day standard deviations: +49 bps for |z| 1.5–2 (t 1.40, 483 cases), +75 bps for |z| 2–3 (t 1.53, 315 cases) and +280 bps above 3 (t 1.81, 123 cases), against about 0 for |z| under 1.5. The rank correlation of |z| with the next day's excess is 0.045 (p 5e-5, n 8173).
- **F2:** After a day beyond 1.5 standard deviations, the next-day excess is +134 bps after a down day (t 2.30, 389 cases over 145 days) and +54 bps after an up day (t 1.15, 532 cases over 319 days).
- **F3:** The large-day rise is positive in all 6 years seen (+12 to +146 bps) and on 9 of 10 coins (GRT −28 bps on 19 cases is the only negative), so it is not one period or one coin.
- **F4:** The brief's own bet adds nothing in any trend: the sign of the 60-day autocorrelation times the last move's sign gives +17 bps (t 0.94) in choppy, −8 bps (t −0.73) in falling and −11 bps (t −0.96) in rising markets.
- **F5:** The one-day continuation after the last move is negative in every autocorrelation bucket, including the most positive (AC > 0.1: −26 bps, t −0.83; AC 0–0.1: −40 bps, t −2.13).
- **F6:** The large-day rise depends on the trend:
- **F7:** In rising markets the last 3-day move continues the next day: +35 bps (t 2.42, 3606 cases over 1209 days). This is a rising-market continuation, a cell the regime map already holds with 27 long strategies, so it is left out as not new.
- **F8:** Two other patterns did not hold up:

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-02.c1.g1_large-day-shock-next-day-rise` (from F1, F2, F3): After a day whose move is large in the coin's 60-day standard deviations, up or down, the coin rises over the next day, and the rise is larger the larger that day's move in standard deviations.
- `133-02.c1.g2_rising-market-shock-rise` (from F1, F6): In a rising market, after a day whose move is large in the coin's 60-day standard deviations, up or down, the coin rises over the next day, and the rise is larger the larger that day's move in standard deviations.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
