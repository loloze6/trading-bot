---
line: 7.g patterns
backtest: 103-03.e2_aged-decline-rebound-agitated_1d
idea tested: 103-03.e2_aged-decline-rebound-agitated
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3676 USD
---
## Findings
- **F1:** In the explore half, the in-regime cases on a 5-day grid are few. There are 71 cases on 42 days, from BTC 32, LTC 33 and XMR 6. Their mean 5-day return minus the coin's normal drift is +2.53 %, with a t of 2.26 that is not clustered by day. That is one regime-wide lift of 42 days, so it does not grade with anything inside the regime.
- **F2:** The age of the falling agitated stretch, which is the brief's own grade, points the brief's way but cannot be told from chance. Its rank correlation with the 5-day excess return is +0.21 (p 0.076, 71 cases). By quartile of age the mean excess runs -0.2 %, +0.8 %, +5.6 % and +4.1 %. The top quartile minus the bottom has a Welch t of 1.39.
- **F3:** The tested forecast, a count of days below the 200-day mean, sorts nothing. Its rank correlation with the 5-day excess return is -0.03 (p 0.79), and the top quartile minus the bottom has a t of 0.08. This matches step 5's slope t of -0.24 on 410 cases and its unusual move of +0.03 % per case (t 0.04), against a 0.34 % cost per trade.
- **F4:** None of the other in-regime gradings stands out from chance. Their rank correlations and top-minus-bottom-quartile t's on 62 to 71 cases are:
- **F5:** The weekday splits are small and uneven, with 7 to 14 cases per day on the 5-day grid. On all 366 in-regime days, the next-day return by weekday ranges from -0.41 % (Saturday) to +1.37 % (Friday), at about 50 days per cell. With about 13 angles looked at, a spread like this is expected by chance.

## Ideas
- No ideas: Across eleven gradings of the in-regime bars and the weekday splits, the best was the stretch's age itself (p 0.076 on 71 cases over 42 days, which is the brief's tested effect again). Nothing passes the bar that this many angles demands, and no move per case approaches the 0.34 % cost per trade with a usable t, so no finding supports a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
