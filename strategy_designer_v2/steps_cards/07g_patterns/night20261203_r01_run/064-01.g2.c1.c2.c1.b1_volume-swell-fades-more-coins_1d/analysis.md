---
line: 7.g patterns
backtest: 064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins_1d
idea tested: 064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3647 USD
---
## Findings
- **F1:** In rising agitated markets, the tested volume ratio does not predict the next 10 days. Its Spearman rho with the 10-day return minus the drift is -0.18 (p 0.17, 58 cases), and the lowest-ratio tercile's +11.6 % against the highest's +0.7 % is the side the idea bets against. The verdict agrees: slope t -0.087 over 371 cases.
- **F2:** The book lost on its shorts in this regime. On the 25 % of its 1,184 regime coin-days spent short, it lost 7.6 bps a day. On the 54 % spent long, it gained 3.1 bps a day.
- **F3:** The coin does not fall after the regime's strong up-days. Next-day returns are +80 bps after the top fifth of 20-day-scaled daily moves and +30 bps after the bottom fifth, so no quintile is on the short side.
- **F4:** Recent strength continues rather than reverses over 5 days. The tercile closest to its 20-day high has a 5-day strength of +0.39 against -0.06 for the farthest (t 2.41, 231 cases). The 3-day-return terciles show +0.31 against -0.10 (t 2.44). This is the rising-market nearness-to-high continuation the map already holds (034-01, 034-01.b1, both sides, rising agitated).
- **F5:** The only short-side reading is a long upper wick before a weaker next 3 days, and it is not stable across horizons. The 3-day strength is -0.15 in the top tercile against +0.16 in the bottom (t -2.20, 462 cases). Over 5 days it reverses to +0.08 against +0.04 (t 0.24). With about 20 features tested at two horizons, plus weekdays and windows, a single t near 2.2 is what chance gives.
- **F6:** Results swing by window and weekday without a pattern. The mean 10-day excess return is +9.9 % in w16 (41 cases) and -11.7 % in w17 (22 cases). Weekday 3-day strengths range from -0.19 to +0.27 and change sign between the 3- and 5-day horizons.

## Ideas
- No ideas: In rising agitated markets, no short-side pattern stands out beyond what the many angles tested would give by chance. These angles were volume ratio, past returns, range, wicks, close position, volume spikes, distance to the 20-day high, up-day counts, weekdays and the book's own days. The patterns that do stand out are long-side continuations the map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
