---
line: 7.c no effect
backtest: 100-03_post-rebound-weeks-slide_1d
idea tested: 100-03_post-rebound-weeks-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3957 USD
---
## Findings
- **F1:** The test found no slide: the plan's short cases earned an unusual move of -0.61 % over days 3 to 20 (t -0.31, 187 cases on 141 days, 0.037 of the coin's 19.36 % usual move), so the coin rose slightly more than its drift after the cases. The book lost money with a Sharpe of -1.39 and a yearly return of -79.8 %. Its trades lost about the same in both forecast terciles (mean profit_loss_percent -25.7 and -26.8).
- **F2:** The plan's cases were mostly not large falls. In the rising calm bars, a fall of 1.5 usual daily moves or more happened on 42 of 809 measured bars. Yet the forecast, standardised over its past 60 values, gave 187 cases, so most bets came from ordinary down days.
- **F3:** The slide lives only in the large falls. Across all rising calm bars (overlapping), the 20-day return excess over drift was:
- **F4:** Taking each large fall (1.5 usual moves or more) once per 20 days per coin, the decline builds with time:
- **F5:** Inside the large falls the decline is not graded. Over 20 days it was +1.0 % for falls of 2 to 2.5 usual moves (5 events), -13.6 % for 1.5 to 2 (12 events) and -8.0 % beyond 2.5 (3 events).
- **F6:** The decline is concentrated in a few places, so it is fragile. Over 20 days it was -33 % in w11, -26 % in w13 and -8 % in w18, but +10 % in w14 and +9 % in w15. By coin it was -19 % on ETH and -6.7 % on BTC, but +1.1 % on XMR.

## Ideas
- `100-03.c1_large-fall-month-long-slide` (from F3, F4, F5, F6): In a rising, calm market, the larger a one-day fall is against the coin's 30-day usual daily move, the larger the coin's decline over the next 30 days from the close of the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
