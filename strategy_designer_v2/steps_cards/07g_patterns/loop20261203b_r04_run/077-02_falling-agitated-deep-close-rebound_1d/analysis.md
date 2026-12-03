---
line: 7.g patterns
backtest: 077-02_falling-agitated-deep-close-rebound_1d
idea tested: 077-02_falling-agitated-deep-close-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4005 USD
---
## Findings
- **F1:** The tested depth does not grade the rebound. On the 3-day grid in falling agitated bars, the slope of excess return on depth has t 0.58 (125 cases), and the depth quintiles' mean excess 3-day returns are flat at +1.13, +1.11, +0.49, +2.35 and +1.72 %. The regime as a whole shows a mean excess of +0.80 % per case with t 1.49 over 150 cases, which matches step 5's inconclusive verdict (slope t 1.41).
- **F2:** The longer the coin has already been in its falling agitated stretch, the larger the rise that follows, and this holds on every grid and horizon tried. The slope of excess return on the stretch's age in days has t 2.11, 2.70 and 2.80 on the three 3-day grid offsets, t 2.58 on 1 day, and t 2.76, 2.43, 2.63, 1.50 and 1.74 on the five 5-day offsets (all positive). Its quintiles give mean excess 3-day returns of −1.20, −0.04, +0.61, +2.90 and +1.75 %, rising from the youngest to the oldest stretches.
- **F3:** The day's range in 20-day standard deviations looks graded on one grid only, so it is not a finding. On the 3-day grid its slope t is 2.85 at offset 0 but 0.15 at offset 1 and 2.23 at offset 2. Its pooled quintiles are U-shaped (+2.14, +1.00, −0.93, +1.90, +3.38 %), and its slope is negative in w13 (t −0.43) and in XMR (t −0.38). Among the 10 features looked at, a pattern this uneven can be chance.
- **F4:** The book's daily return after a falling agitated day is also U-shaped across the previous day's range quintiles (25.6, 13.3, 5.3, 29.1 and 41.3 bps, about 76 days each). Its gain is therefore not carried by the depth it sizes on.
- **F5:** The rebound is broad but uneven over time. All five coins with in-regime cases have a positive mean excess 3-day return (+0.38 % to +3.34 %, 11 to 57 cases each). By window, w14 is negative (−1.40 %, 42 cases) against w10 +2.31 %, w13 +2.60 % and w17 +1.02 %. The weekday means (−4.06 % to +4.11 %, about 20 cases each) are not distinguishable from noise.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `077-02.g1_aged-agitated-decline-rebounds` (from F2, F1, F5): In a falling, agitated market, the more days a coin has already spent in its current falling, agitated stretch, the larger its rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
