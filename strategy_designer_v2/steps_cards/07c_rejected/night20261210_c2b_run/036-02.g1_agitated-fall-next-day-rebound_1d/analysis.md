---
line: 7.c no effect
backtest: 036-02.g1_agitated-fall-next-day-rebound_1d
idea tested: 036-02.g1_agitated-fall-next-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4143 USD
---
## Findings
- **F1:** On down days in a falling agitated market, the next-day excess return rises with the raw size of the day's fall measured in 30-day swings (slope 0.017, t 1.74 with the cases of one day taken together, 154 cases on 102 days), while the test's standardised forecast gave a slope t of -0.22. Standardising the fall over its own past 60 values, inside a regime full of large falls, removed most of the grading that the raw measure carries.
- **F2:** The effect is graded and sits in the largest falls: the top quartile of falls (mean 1.10 swings) is followed by +1.51 % excess over one day, +3.19 % over two and +3.68 % over three, against -0.05 % to +0.14 % over one day for the two smallest quartiles (about 39 cases per quartile, overlapping and for information only).
- **F3:** For the largest falls the rise is not finished after the first day: the second day alone adds +1.65 % excess in the top quartile (slope of the second day alone on the fall, t 1.44, 154 cases), and the two-day slope is 0.040 (t 1.85, 75 cases on 48 days). The three-day slope depends on the sampling grid (t 1.11, 3.48 and 0.66 on the three grids, 47 to 54 cases).
- **F4:** The one-day slope is positive on every coin with enough cases (ATOM t 1.25, ETH t 0.39, LTC t 1.55, XMR t 1.32). The fall-to-return correlation is positive in 2019 (0.25, 53 cases), 2020 (0.08, 34) and 2021 (0.29, 61); 2018 has only 6 cases.
- **F5:** The one-day bet barely pays: per case its total move is +0.35 % against a 0.34 % cost per trade. The top quartile's two-day excess of about +3.2 % is roughly 9 times that cost, so the money is in the largest falls held over two days.

## Ideas
- `036-02.g1.c1_agitated-fall-two-day-rebound` (from F1, F2, F3, F4, F5): In a falling, agitated market, the larger a coin's one-day fall against its 30-day daily swing, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
