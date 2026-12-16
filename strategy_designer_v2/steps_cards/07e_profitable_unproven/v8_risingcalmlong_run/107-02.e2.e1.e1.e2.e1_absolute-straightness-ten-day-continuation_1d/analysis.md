---
line: 7.e profitable but not proven
backtest: 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation_1d
idea tested: 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6195 USD
---
## Findings
- **F1:** On the 1,264 rising-calm coin-days, the book earned a mean of 44.9 bps a day (t 4.16); 21.8 bps of that is the market's own rise (position × the coin's mean daily return) and 23.2 bps is timing, while simply holding the coins on those days earned 49.8 bps. Rebuilt on the 801 days of the regime, the book's Sharpe was 2.68 against holding's 2.64, so about half the gain is the calm uptrend itself.
- **F2:** The timing half comes through sizing. Split by position size, the coin's next-day return was 16 bps in the smallest third (mean position 0.11), 52 bps in the middle third (0.55) and 82 bps in the largest third (1.35). The book earned 1.5, 24.6 and 107 bps on the same days.
- **F3:** On a 10-day grid, cases with a positive 10-day return show a clear straightness gradient in excess 10-day return. The least straight third (ratio 0.11) lagged by -5.1 % (t -2.36, 21 cases), the middle third gained +2.0 %, and the straightest third (0.71) led by +9.0 % (t 1.72, 21 cases). On the 5-day grid the same thirds read -2.0 %, +3.9 % and +4.7 % (43 cases each).
- **F4:** Straightness's slope on excess return grows with the horizon on climbing cases in rising calm. Its t is 1.02 at 1 day (738 cases), 0.57 at 3 days (246), 2.09 at 5 days (141) and 2.90 at 10 days (69). The effect is a multi-day one, not a next-day one.
- **F5:** At 10 days, with straightness, the size of the 10-day rise and the share of up days in one regression, straightness keeps t 2.26. The rise's size gets t -1.42 and the up-day share t 0.49. On its own the rise's size reaches only t 1.02. Straightness carries the effect, not how far the coin rose, and it absorbs the brief's up-day share (up-day share alone: t 2.28, correlation with straightness 0.71).
- **F6:** The gain is concentrated. BTC and ETH carry 39 % and 38 % of the summed coin-day gain, and three windows (w11, w14, w15) carry 60 %. The top 30 coin-days give 82 % of the net sum. The window w18 earned -0.03 over 232 coin-days while holding earned +0.32. Leaving out ETH lowers the regime-day Sharpe from 2.68 to 2.22; leaving out any other coin keeps it between 2.59 and 2.74.
- **F7:** Within coins at 10 days, the gap between more-straight and less-straight climbs holds in the two coins with enough cases. BTC reads +5.6 % against -2.2 % (14 and 14 cases) and ETH reads +9.8 % against -8.4 % (10 and 13 cases).

## Ideas
- `107-02.e2.e1.e1.e2.e1.e1_straight-climb-five-day-continuation` (from F3, F4, F5): In a rising, calm market, the straighter a coin's climb over its last 10 days (its 10-day net rise as a share of the sum of its 10 absolute daily moves), the more the coin rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
