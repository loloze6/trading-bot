---
line: 7.g patterns
backtest: 106-01.b2.d3_recent-deep-fall-holding_1d
idea tested: 106-01.b2.d3_recent-deep-fall-holding
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4296 USD
---
## Findings
- **F1:** In choppy agitated bars, a down day's size grades the next 3 days. Among down days only, the larger the fall (r1 more negative), the larger the 3-day excess return. The day-clustered slope t of excess return on r1 is −4.15 on the workflow's grid (90 cases), −2.83 averaged over the three grid offsets, and no worse than −2.11 on any offset (mean Spearman −0.174). On up days the same slope is weaker: −1.42 averaged over offsets, 126 cases.
- **F2:** The tested forecast, the largest one-day fall of the past 10 days, has no stable link to the next 10 days in the regime. Its slope t averages −0.18 over the ten grid offsets (range −2.90 to +2.56, 59 cases on the main grid). Its Spearman sign flips by coin (ETH −0.42, XRP +0.50, LTC −0.01) and by year (2017 +0.53, 2020 −0.16). This matches step 5's t of 0.006.
- **F3:** A fresh fall's grading fades with distance. The same sizes that grade 3 days ahead for a down day just made (F1) lose it when read up to 10 days later: maxfall10 against 3-day excess has a mean offset t of +0.17, and against 5-day excess +0.29.
- **F4:** The brief's own situation, a down day closing low in its 10-day range, points the brief's way only weakly. Among down days, pos10 against 3-day excess has slope t −2.26 on the main grid but −1.50 averaged over offsets (87 cases). Its 5-day Spearman is negative in every coin (−0.08 to −0.53) and in 3 of 4 years. It is not a finding that stands out after the many angles looked at.
- **F5:** The book captured less than the coins inside its own regime, coin by coin. Its mean daily return in regime was below the coin's in all five coins: LTC 0.61 % vs 1.00 %, ETH 0.19 % vs 0.78 %, XRP −0.14 % vs 0.80 %, XMR 0.21 % vs 0.69 %, ZEC 0.17 % vs 0.57 %. This agrees with step 6's Sharpe minus holding of −0.28.
- **F6:** Tuesdays stand out but are not used. In the regime, the next-day return after a Tuesday close averaged +2.80 % (t 3.96, 93 days), positive in all 5 coins and all 4 years. Over all regimes it is only +0.52 %. It is one of seven weekdays tested, ungraded and off the theme's situation, so it is not used for an idea.

## Ideas
- `106-01.b2.d3.g1_down-day-depth-short-rebound` (from F1, F2, F3): In a choppy, agitated market, the larger a coin's fall on a down day, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
