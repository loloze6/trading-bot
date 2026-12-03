---
line: 7.g patterns
backtest: 087-02.b1_scaled-three-day-rise-continues_1d
idea tested: 087-02.b1_scaled-three-day-rise-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3791 USD
---
## Findings
- **F1:** In rising agitated markets, the scaled 3-day rise does not grade the next 3 days. On the non-overlapping 3-day grid (170 cases on ETH, XMR and XRP), the excess-return quintiles of the 3-day return in 30-day swing units run -1.20, 2.55, -0.28, -0.48 and 4.82 %. The rank correlation is 0.041 (p 0.60) and the clustered slope t is 0.25 for the 1-day version. This agrees with step 5's no effect (t -0.44, size +0.10 % with t 0.17, against a trade cost of 0.32 %).
- **F2:** In the same regime, the day's high-to-low range against the 30-day daily swing does grade the next 3 days. Excess-return quintiles run -1.51, -2.11, 0.09, 3.54 and 5.40 %. The rank correlation is 0.264 (p 0.0005, 170 cases) and the day-clustered slope is +2.40 % per standard deviation (t 2.40). Days above the median range beat days below it by 6.15 % (Welch t 3.92, 85 against 85).
- **F3:** The wide-range effect does not depend on the day's direction. Above-median-range days are followed by an excess of +4.27 % after a down day (44 cases) and +4.03 % after an up day (41 cases). Below-median days give -2.44 % and -1.70 %. The day's signed scaled return has rank correlation -0.039 with the next 3 days.
- **F4:** The wide-range split points the same way in every explore window and every coin.
- **F5:** The effect depends on where the 3-day grid starts, so it is weaker than F2 alone suggests.
- **F6:** A higher 30-day swing level is followed by lower excess returns in this regime. The rank correlation is -0.170 (p 0.027) at 3 days and -0.240 (p 0.015, clustered t -2.52) at 5 days, with a top-quintile excess of -5.24 %. This does not stand out enough against the number of angles checked to be written as an idea.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `087-02.b1.g1_agitated-rise-wide-range-continuation` (from F2, F3, F4, F5, F1): In a rising, agitated market, a coin whose last day's high-to-low range is wide against its 30-day daily swing rises more than its usual drift over the next 3 days, whichever way that day closed, and the wider the range the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
