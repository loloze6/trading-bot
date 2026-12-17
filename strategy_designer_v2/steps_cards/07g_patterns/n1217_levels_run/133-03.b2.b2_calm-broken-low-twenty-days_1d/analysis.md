---
line: 7.g patterns
backtest: 133-03.b2.b2_calm-broken-low-twenty-days_1d
idea tested: 133-03.b2.b2_calm-broken-low-twenty-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4230 USD
---
## Findings
- **F1:** The tested idea's grading is absent: in calm bars, the recorded broken-low strength sorted into terciles gives 20-day excess returns of -1.2 %, -11.8 % and +1.7 % (7 to 8 cases each, t -0.14, -1.59 and +0.18) and 5-day excess returns of -1.7 %, -1.0 % and -2.9 % (t -0.81, -0.64 and -1.90). The step 5 slope was also negative (-0.74).
- **F2:** The book loses most on the days that follow a choppy calm close. It averages -12.3 bps a day there over 906 coin-days, while the coin rose +23.8 bps a day. On the days after a falling calm close the book is +1.3 bps against -0.4 bps for the coin, over 1424 coin-days. Short trades on XRP lost a mean of -16.2 % over 41 trades, and on LTC -8.3 % over 27 trades.
- **F3:** In calm bars, where the close sits in its 20-day high-low range sorts the next move in the same direction:
- **F4:** The F3 slope is clear only in rising calm, where it is +0.13, +0.24 and +0.49 over 5, 10 and 20 days (t 2.93, 2.81 and 2.90). In choppy calm it is only +0.04 to +0.07 (t 0.50 to 1.30). That rising-calm continuation near the range top is already held on the regime map (for example 107-01.e1 "calm rise near recent high" and 058-02 "calm rising range position").
- **F5:** The calm range-position effect is not stable:
- **F6:** Choppy calm on its own, the one thin short cell (2 strategies) where a short-side discovery could sit, shows a 20-day excess of -5.5 % (t -1.91, 45 cases). Its range-position slope has t of 1.30, 1.19 and 0.50 over 5, 10 and 20 days, which is not separable from chance after the many angles examined.
- **F7:** The weekday splits of 20-day returns (Monday +13.3 %, t 2.93; Saturday -10.9 %, t -3.29) are not meaningful. They only mark the start day of 20-day stretches, they reverse sign across neighbouring days, and the same weekday split over 5 days shows nothing beyond |t| 1.86.

## Ideas
- No ideas: The only pattern that stands out after looking at regimes, recent returns, volatility, range position, weekdays, years and coins is the calm range-position continuation (F3–F4). It is already held in rising calm and is unstable by year and coin elsewhere (F5–F6), and the tested idea's own touch-count grading shows nothing (F1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
