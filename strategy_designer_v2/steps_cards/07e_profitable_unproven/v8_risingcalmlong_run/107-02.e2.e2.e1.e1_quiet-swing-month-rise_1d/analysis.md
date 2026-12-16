---
line: 7.e profitable but not proven
backtest: 107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d
idea tested: 107-02.e2.e2.e1.e1_quiet-swing-month-rise
step 5: mismatch
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5980 USD
---
## Findings
- **F1:** Inside rising calm the forecast never varied: all 1060 in-regime coin-days had a forecast between 4 and 6, and none fell in any other bin. The swing component added nothing after its standardise, negate and clip steps, so the book was a constant long on every rising-calm day, scaled only by the volatility-target sizing. This is why step 5 found 75 % of active bars in the plan's situation against the 90 % needed.
- **F2:** On its 684 regime days the book earned a mean 20.1 bps a day (t 3.74). Of that, 10.7 bps came from the market's own rise and 9.4 bps from timing (t 1.76). Holding the same coins earned 49.7 bps a day, and the mean position was 0.39 of the book. The gain is mostly being long a rising calm coin, plus a weak timing part that can only come from the sizing, which takes larger positions when the coin's recent volatility is low.
- **F3:** The gain is concentrated. BTC carries 1.008 of the 1.663 summed daily gains on 459 of 1060 coin-days, and BCH lost (-0.078 on 30 coin-days). The years 2016 and 2020 carry 0.666 and 0.694 of it. The top 10 of 52 trades make 738 of 997 net percentage points, with 67 % of trades won and a median hold of 20 days.
- **F4:** The raw swing ratio that the forecast failed to pass on does grade the next 20 days in rising calm. Its slope on the 20-day excess return has t -2.39 over 52 non-overlapping cases. By quartile the excess return falls from +14.3 % at a ratio of 0.48 to -9.5 % at 1.17, with 13 cases each. The relation is weaker at other horizons: t -1.67 at 10 days (104 cases), -0.74 at 5 days (209) and -1.38 at 40 days (29).
- **F5:** The quartile spread of the swing ratio, about 24 points over 20 days, is far larger than the 0.32 % one trade cost this backtest. A forecast that actually grades on the ratio would not be eaten by costs.

## Ideas
- `107-02.e2.e2.e1.e1.e1_quietest-month-calm-rise` (from F1, F4, F5): In a rising, calm market, the lower a coin's swing over its last 20 days compared with its own average swing over the past year, the more the coin rises over the next 20 days. The coin whose last month has been the quietest of its year rises most.
- `107-02.e2.e2.e1.e1.e2_low-recent-swing-lifts` (from F2, F4): In a rising, calm market, the smaller a coin's daily swing over its last 60 days, the more the coin rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
