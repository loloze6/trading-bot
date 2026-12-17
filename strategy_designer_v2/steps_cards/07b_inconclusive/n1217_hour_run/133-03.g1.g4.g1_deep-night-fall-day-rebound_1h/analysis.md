---
line: 7.b inconclusive
backtest: 133-03.g1.g4.g1_deep-night-fall-day-rebound_1h
idea tested: 133-03.g1.g4.g1_deep-night-fall-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5749 USD
---
## Findings
- **F1:** On the explore windows, the night falls (closes at 01:00 or 02:00 UTC, one case per coin-day) are followed by an excess 24-hour return of +52.5 bps (t 2.32, 4979 cases on 1487 days), and the slope on the scaled fall is +72.5 bps per usual move (t 2.33); step 5's full-data slope t is 1.55 with a positive mean (t 2.86 by day), so the result sits on the predicted side but just short of the bar.
- **F2:** The effect lives in agitated markets: there, night falls are followed by +97.0 bps (t 2.55) with a slope of +115.8 bps (t 2.60, 1068 cases on 468 days), and the top fall quartile earns +274 bps against +12 to +56 bps in the lower three; in calm markets the mean is +3.8 bps (t 0.17) and the slope +22.5 bps (t 1.03, 1466 cases).
- **F3:** The slope is positive on 8 of the 10 coins, significant on ADA (t 2.49), ATOM (t 5.21), LTC (t 2.16), XMR (t 2.40) and XRP (t 2.27), negative only on DOGE (t -0.66, 334 cases), so more coins would add cases with the same sign.
- **F4:** The grading is concentrated in the largest falls: the top fall quintile is followed by +120.9 bps over 24 hours and +75.3 bps over 12 hours, against -12 to +73 bps in the four lower quintiles; 24 hours is the strongest horizon in agitated markets (slope t 2.60 against 1.66 at 12 hours and 2.16 at 48 hours).
- **F5:** The reversal is not specific to the quiet hours: falls ending at busy closes also show positive slopes (09:00 t 3.72, 14:00 t 3.11; busy 13–14h closes in agitated markets +74.4 bps, slope t 2.28), so the night window adds no clear premium over any 4-hour fall.
- **F6:** Per case the unusual move is +0.09 % (t 0.90, 2971 days) and the total move +0.26 %, which is 0.3 and 0.8 times the 0.31 % cost of a trade; only the agitated, largest-fall cases (+274 bps) clear that cost.

## Ideas
- `133-03.g1.g4.g1.b1_deep-night-fall-more-coins` (from F1, F3): A coin's fall over the four hours ending one to two hours after the UTC day turn is followed by a rise over the next 24 hours, larger the larger that fall is compared with the coin's usual four-hour move.
- `133-03.g1.g4.g1.b2_agitated-deep-night-fall-rebound` (from F2, F4, F6): In an agitated market, a coin's fall over the four hours ending one to two hours after the UTC day turn is followed by a rise over the next 24 hours, larger the larger that fall is compared with the coin's usual four-hour move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
