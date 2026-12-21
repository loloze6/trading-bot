---
line: 7.g patterns
backtest: 134-02.b2_deep-fall-rise-more-coins_1d
idea tested: 134-02.b2_deep-fall-rise-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4171 USD
---
## Findings
- **F1:** The tested fall effect lives in choppy markets: after days falling more than 1.5 times the 20-day standard deviation, the next day's excess return in a choppy trend was +1.80 % (t 1.75, 40 cases on 33 days) in w1-9 and +2.20 % (t 1.81, 101 cases on 61 days) in w10-18. In falling markets it was +0.16 % and +0.13 % (t 0.19 and 0.13). In rising markets it was -0.90 % and then +3.74 % (t -0.82 and 1.24).
- **F2:** The premium is graded on the extreme tail only: next-day excess was +1.90 % below -2.5 std (t 1.30, 88 cases), +1.52 % for -2.5 to -1.5 (t 1.46), +0.71 % for -1.5 to -1.0 (t 1.74) and about 0 above -1.0. The whole graded book's unusual move was only +0.03 % per case against a 0.28 % cost, so the shallow falls carry no move and dilute the effect.
- **F3:** Large up days lift the next day only in rising markets: above +1.5 std, the excess was +1.40 % (t 1.79, 94 cases) in w1-9 and +1.56 % (t 1.88, 212 cases) in w10-18. In choppy markets it was -1.68 % and +0.01 %; in falling markets -0.65 % and -0.51 %. Rising calm on its own gave +2.00 % (t 2.16, 74 cases).
- **F4:** The two-sided size grading holds inside rising and choppy trends but not inside falling ones. The correlation of |z| with next-day excess was 0.064 in rising (approximate t 4.0, n 3969) and 0.081 in choppy (t 3.7, n 2102), against 0.020 in falling (t 1.0, n 2717); these t's are not clustered by day.
- **F5:** In falling calm markets the day after an up day fell: -0.70 % after 0 to +1 std (t -2.51) and -1.05 % above +1 std (t -2.45), negative in both halves (overall -0.66 % t -2.33, -0.37 % t -1.59). This is the relief fade the map already holds (070-01.*, 074-01.b1.g2), so it is not a discovery.
- **F6:** Large falls that close in the lowest third of the day's range carried the rebound: +2.03 % (t 1.85, 407 cases). Those closing in the middle or top third gave -0.12 % and -0.87 % (92 and 10 cases).
- **F7:** The book earned 10.1 bps a day against 36.6 bps for holding, with a correlation of 0.66 to holding, so most of its gain was market exposure on the long side.
- **F8:** Weekday, volatility level and volume of the fall showed no pattern that stood out. Every group's t was under 1.8 across about 20 groups looked at.

## Ideas
- `134-02.b2.g1_choppy-deep-fall-next-rise` (from F1, F2, F4): In a choppy market, the deeper the last day's fall against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.
- `134-02.b2.g2_rising-up-shock-continues` (from F3, F4): In a rising market, the larger the last day's rise against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.
- `134-02.b2.g3_low-closing-shock-fall-rebounds` (from F2, F6): The deeper the last day's fall against the coin's 20-day standard deviation of daily returns, and the nearer that day's close to its low, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
