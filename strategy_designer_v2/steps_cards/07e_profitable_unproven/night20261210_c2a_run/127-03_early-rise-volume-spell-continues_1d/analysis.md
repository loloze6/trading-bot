---
line: 7.e profitable but not proven
backtest: 127-03_early-rise-volume-spell-continues_1d
idea tested: 127-03_early-rise-volume-spell-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4056 USD
---
## Findings
- **F1:** The book's mean daily return of 4.01 bps splits into 2.42 bps from the market's own rise and 1.82 bps of timing. The timing is concentrated in two years, 2017 (+13,260 bps summed) and 2021 (+11,747 bps), and two coins, ETH (+9,190) and DOGE (+4,631). It is negative in 2016, 2018 and 2019.
- **F2:** The book does not earn where the idea's forecast is largest. Among the active 5-day grid cases in a rising market, the lowest forecast quartile, where the close is least near its mean, earns the most: +9.2 % excess over 5 days (t 2.06, 97 cases). The top two quartiles earn -1.3 % and -1.4 % (t -0.82 and -0.96). This is why step 5's slope came out negative (t -2.11) while its mean check passed.
- **F3:** In a rising market, the 5-day excess return rises with the close's stretch above its 20-day mean, measured in its 20-day swing. This is the opposite of the plan's nearness:
- **F4:** Heavy volume adds to the stretch rather than reversing it:
- **F5:** The stretch effect shows in both agitation states, and is not specific to either:

## Ideas
- `127-03.e1_stretched-rise-volume-burst-continues` (from F2, F3, F4): In a rising market, a 5-day spell traded on heavier volume than the prior 30-day average, with the close stretched far above its 20-day mean as measured in its 20-day swing, is followed by a larger rise over the next 10 days. The further the close stands above its mean, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
