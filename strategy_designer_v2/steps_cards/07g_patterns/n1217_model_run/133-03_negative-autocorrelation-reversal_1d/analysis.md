---
line: 7.g patterns
backtest: 133-03_negative-autocorrelation-reversal_1d
idea tested: 133-03_negative-autocorrelation-reversal
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4509 USD
---
## Findings
- **F1:** In a choppy market, how far the coin falls on the day sets how much it rises the next day: the slope of the next day's excess return, in usual moves, on the day's return in usual moves is -0.263 (t -5.44, 1016 down days). After up days in the same market the slope is +0.008 (t 0.16, 1078 days), so the effect follows falls only.
- **F2:** The choppy-market rebound after a large fall is large against the cost of a trade and holds across the data. A choppy day between 1.5 and 2 usual moves down is followed by +2.04 % excess the next day (t 2.67, 69 cases), about 7 times the 0.28 % cost of a trade. All choppy days below 1.5 usual moves down are followed by +2.46 % (t 2.14, 116 cases). That cell gives +2.43 % in w1–w9 (t 2.84) and +2.38 % in w10–w18 (t 1.62), and is positive on 8 of 10 coins.
- **F3:** The tested reversal does not depend on the fitted coefficient in the way the theory says. Reversal payoff is +0.19 % (t 1.11) when the 60-day coefficient is below -0.15, and +0.03 % (t 0.24) between -0.15 and -0.05. The largest reversal payoff, +0.86 % (t 3.53, 852 cases), comes when the coefficient is mildly positive (0.05 to 0.15). Above 0.15 the payoff is +0.02 % (t 0.03). So the pattern does not rise steadily with the coefficient, and the coefficient is not what carries the reversal.
- **F4:** The rebound after falls appears in the choppy market only, not in the falling one. Down days of 1.5 to 2 usual moves are followed by +0.08 % (t 0.09) in a falling market and +0.97 % (t 1.31) in a rising one, against +2.04 % (t 2.67) in a choppy market.
- **F5:** In a rising market, up days continue in proportion to their size: the slope is +0.138 (t 4.45, 2054 days), and days above 2 usual moves up are followed by +2.38 % (t 2.30, 156 cases). The regime map already holds this, for example 135-01 "rising market shock next rise" and 122-01, so it is not new.
- **F6:** The tested book loses in the rising calm regime, -0.165 % per bar (t -1.94, 1052 bars). It gains in the two falling regimes: +0.108 % per bar in falling agitated (t 2.43, 655 bars) and +0.155 % per bar in falling calm (t 2.26, 1581 bars). These t-values are not taken per day, and the idea's own reversal payoff in the falling regimes stays under t 1.1.

## Ideas
- `133-03.g1_choppy-market-fall-rebounds` (from F1, F2, F4): In a choppy market, a down day is followed by a rise over the next day, and the rise is larger the larger the day's fall measured in the coin's usual daily move over the past 60 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
