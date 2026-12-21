---
line: 7.g patterns
backtest: 133-05.g3.d3_outsized-rise-in-uptrend_1d
idea tested: 133-05.g3.d3_outsized-rise-in-uptrend
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4202 USD
---
## Findings
- **F1:** The tested idea's slope is concentrated in calm markets. On up days with a positive 20-day return, the slope of the 5-day excess return on the scaled rise is +0.035 per unit with t 2.81 (102 grid cases, 65 days) when the agitation is calm. It is +0.025 with t 0.48 (129 cases, 74 days) when agitated, and +0.029 with t 1.25 over all regimes (394 cases, 163 days).
- **F2:** The calm result does not depend on the 20-day filter. On every grid day in a calm market, the scaled daily return predicts the 5-day excess return with slope +0.012 and t 2.25 (459 cases, 188 days). In agitated markets the same slope is +0.018 with t 0.97 (468 cases, 188 days).
- **F3:** The book does best against holding in calm regimes, the place F1 points to. Its mean daily return beats the coin's in rising calm (17.1 against 5.5 bps) and falling calm (6.7 against −1.6 bps). It trails the coin in every agitated regime: rising agitated 23.5 against 55.4, choppy agitated 19.5 against 57.9, falling agitated 14.4 against 60.7 bps.
- **F4:** Falling calm bars are followed by below-usual 5-day returns. The mean excess is −2.7 % with t −3.9 over 224 cases, negative in 2018 (−4.0 %), 2019 (−2.4 %) and 2021 (−2.1 %). This is the falling-calm short already held by 8 strategies on the regime map, so it is not a discovery.
- **F5:** Several other angles did not stand out against the roughly 60 cells examined, so none counts as a finding:
- **F6:** The idea's size is small against cost. The unusual move is +0.48 % per case (t 1.22), only 1.5 times the 0.32 % cost of a trade. A version that keeps only its stronger calm part is the one way the per-case move can grow.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-05.g3.d3.g1_calm-outsized-rise-continues` (from F1, F2, F3, F6): In a calm market, the larger a coin's last daily rise compared with its mean absolute daily move over the last 20 days, while its 20-day return is positive, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
