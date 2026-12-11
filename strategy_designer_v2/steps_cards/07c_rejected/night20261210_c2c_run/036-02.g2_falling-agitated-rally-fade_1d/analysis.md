---
line: 7.c no effect
backtest: 036-02.g2_falling-agitated-rally-fade_1d
idea tested: 036-02.g2_falling-agitated-rally-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4004 USD
---
## Findings
- **F1:** In falling agitated markets, after a positive range-scaled 3-day return (non-overlapping grid), the short loses rather than gains: mean unusual short gain -0.70 % over 1 day (t -1.85, 187 cases, 106 days), -2.04 % over 3 days (t -1.97, 63 cases, 36 days) and -3.67 % over 5 days (t -1.87, 35 cases, 18 days). Scaled rallies keep rising, the opposite of the fade.
- **F2:** The move is not graded with the rally's size. Spearman rho between the scaled 3-day return and the next unusual move is 0.035 over 3 days (p 0.72, 104 cases) and -0.30 over 10 days (p 0.10). The largest-rally quintile is the flattest: +0.45 % unusual over 3 days (t 0.24) and -0.56 % over 5 days (t -0.18). The middle quintiles carry the rise: q3 +3.77 % over 3 days (t 2.20, 86 % up) and q2 +5.44 % over 5 days (t 2.73). This matches step 5's failed supporting check (larger half minus smaller half -0.19 %).
- **F3:** Among positive standardised rises, the top tercile is also the weakest continuation: short gain -1.25 % over 3 days (t -0.68) against -4.12 % (t -2.77) for the middle tercile. The largest rallies are flat, not falling.
- **F4:** The continuation shows in every coin and almost every year over 3 days. Unusual move after rises: ATOM +1.43 % (t 1.28), BTC +1.01 % (t 0.91), XMR +3.34 % (t 1.74), ZEC +3.48 % (t 1.96). By year: 2018 +1.9 %, 2020 +5.7 %, 2021 +1.4 %. Only 2019 is negative, at -0.50 % (t -0.25, 8 cases). No coin or period gives the short a place to earn.
- **F5:** Falls in the same regime also rebound: lowest quintile +0.93 % over 1 day (t 1.11) and +1.31 % over 3 days (t 0.82). In this sample, falling agitated markets rose after both rallies and drops, so no short signal from the scaled 3-day move appears.
- **F6:** No subgroup of rallies turned the short positive; the best halves were only flat:
- **F7:** The test's own size is tiny against cost: unusual move +0.18 % per case (t 0.29), 0.022 of a usual move, total move -0.19 %, against a 0.31 % trade cost.

## Ideas
- No ideas: In falling agitated markets, range-scaled rallies of every size, coin and year were followed by flat or higher prices (F1, F4, F5), and even the best subgroups only reached flat (F2, F3, F6). The theme's short effect is not in the data. What the market did instead is a long-side continuation, which lies outside this research's short-only box.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
