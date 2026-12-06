---
line: 7.d confirmed, not profitable
backtest: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d
idea tested: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4368 USD
---
## Findings
- **F1:** The Calmar fails because of a few stretches where the coin itself kept falling. Rebuilt on the regime's days, the book has 332 days, a mean of +1.16 bps a day, a Sharpe of 0.12 and a deepest fall of −21.5 %. Inside that fall the book lost most on three coin-windows, each in a falling stretch: LTC in w8 lost −12.6 % while the coin fell −26 %, with a 20-day return before the days of −24 %. LTC in w4 lost −11.1 % while the coin fell −17 %. BTC in w13 lost −5.7 % while the coin fell −42 %.
- **F2:** The book's falls come from signals that follow a 5-day decline, and its gain from signals that follow a 5-day rise. Each position day was tagged by the coin's 5-day return at its latest signal.
- **F3:** The 5-day rise is not an effect of its own; it only sharpens the signal. On 2-day grid cases in the regime:
- **F4:** After a 5-day fall, the signal's lift is real but short, and the position held past it loses.
- **F5:** The effect is graded and lives within 2 days.

## Ideas
- `103-01.g2.d1.e1.e1.d1.d1_wide-low-close-after-rise` (from F1, F2, F3, F5): In a choppy, calm market, when the coin has risen over the past 5 days, the more a day's high-to-low range against the coin's average daily range of the past 20 days, times the nearness of its close to the day's low, stands above what that product usually was over the coin's past 60 days, the larger the coin's rise over the next 2 days.
- `103-01.g2.d1.e1.e1.d1.d2_wide-low-close-in-monthly-upswing` (from F1, F3, F5): In a choppy, calm market, when the coin has risen over the past 20 days, the more a day's high-to-low range against the coin's average daily range of the past 20 days, times the nearness of its close to the day's low, stands above what that product usually was over the coin's past 60 days, the larger the coin's rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
