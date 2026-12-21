---
line: 7.g patterns
backtest: 133-02_low-funding-precedes-rise_1d
idea tested: 133-02_low-funding-precedes-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5211 USD
---
## Findings
- **F1:** The tested forecast does not predict the next 5 days. Its day-clustered t against the 5-day excess return is -1.31 on the explore windows. Its top quintile (mean forecast 10.9) is followed by -2.4 % excess (t -1.98, not clustered) and its zero quintile by +1.8 %, so the direction is the wrong way and not significant. This matches step 5's -0.023 slope t and its -0.30 % unusual move (t -0.90).
- **F2:** The brief's reversal does not show on the high-funding side either. The fr_z top quintile (funding about 2.2 deviations above its prior 90-day mean) is followed by +3.9 % excess over 5 days, but this rests on 107 cases on only 23 days, with a day-clustered t of 1.19. The linear slope of the excess return on fr_z is +0.011 with t 0.88 (533 cases, 71 days).
- **F3:** The positive excess after high funding sits mostly where the past 5 days also rose: +5.0 % on 84 cases against -0.1 % on 23 cases after a fall. That is a persistence reading built on about 20 days of evidence, too thin to tell from chance.
- **F4:** Raw funding, 3-day funding and the 5-day change in funding give no ordered pattern by quintile. Their middle quintiles are negative (-2.9 %, -2.4 %, -3.0 %) and their extremes are positive, and their day-clustered t's are all within ±0.6.
- **F5:** No other angle beat chance after this many looks:
- **F6:** The book is mostly holding the coin with less exposure. Its daily returns correlate 0.81 with holding, and it trails holding in every window (w16: 0.19 % against 1.42 % a day). Its total move per case, +0.17 %, is half of a trade's 0.32 % cost.

## Ideas
- No ideas: Across the forecast, raw, smoothed and changed funding, the past-return, volatility, regime and weekday groupings, and the book against holding, no pattern reached a day-clustered t of 2; the strongest candidates (high funding followed by gains, at t 1.19 on 23 days, and Friday starts, at t 1.76 on 14 days) are too thin to count as findings after so many looks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
