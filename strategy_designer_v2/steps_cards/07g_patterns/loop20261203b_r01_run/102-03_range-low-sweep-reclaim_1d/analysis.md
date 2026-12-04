---
line: 7.g patterns
backtest: 102-03_range-low-sweep-reclaim_1d
idea tested: 102-03_range-low-sweep-reclaim
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4120 USD
---
## Findings
- **F1:** In choppy agitated markets the brief's situation does not rebound. The tested sweep-and-reclaim cases moved -1.85 % against the coin's drift over 3 days (t -0.94, 53 case-days, 65 cases). On the 225 non-overlapping 3-day grid cells, the quintile with the longest lower shadow (mean 0.68 of the 20-day average range) gave -0.08 % (t -0.06 over 41 days).
- **F2:** The grading runs against the brief. On those 225 cells, the lower shadow against the 20-day average range correlates negatively with the excess 3-day return (Spearman -0.148, p 0.027). Four of the five yearly correlations are negative (2017 -0.30, 2018 -0.41, 2020 -0.09, 2021 -0.19; 2019 +0.12).
- **F3:** The quintile with almost no lower shadow (mean 0.03 of the average range, 64 % up days, open in the lowest 27 % of the day's range) was followed by +3.96 % excess over 3 days (t 2.93 over 31 case-days, 45 cases). This is about 15 times the 0.27 % cost of a trade. It is positive in every year it appears (2017 +2.9 %, 2020 +3.8 %, 2021 +4.3 %) and in 5 of 6 coins (only ETH, 2 cases, negative). This is one bin among about 11 features and a weekday split looked at, so it stands out only moderately.
- **F4:** Among up days, the half with the shorter lower shadow beat the half with the longer one: +3.69 % against -1.05 % (Welch t 2.08, 130 cases). Among down days the difference is nil: +0.63 % against +0.25 %, Welch t 0.19.
- **F5:** Holding the shadow's effect alongside the close location, the 1-day return and the range in one regression, the lower shadow's coefficient stays negative but weaker (t -1.58, 225 cases). The close location adds nothing (t 0.30). The signal is the absence of an intraday dip, not where the day closed.
- **F6:** The other angles show nothing beyond chance. The upper shadow, the 1-, 5- and 20-day returns, the distance to the 20-day low and high, the relative range and the relative volume all have |Spearman| ≤ 0.09 and p ≥ 0.19. The weekday split (Monday +4.6 %, t 3.04) is not stable by year (2018 -1.0 %).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `102-03.g1_choppy-agitated-no-dip-rise` (from F3, F4, F2, F5): In a choppy, agitated market, a day that rises from an open at or near its low, with little or no dip below the open, is followed by a rise over the next 3 days. The rise is larger the smaller the day's open-to-low distance against the coin's average daily range over the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
