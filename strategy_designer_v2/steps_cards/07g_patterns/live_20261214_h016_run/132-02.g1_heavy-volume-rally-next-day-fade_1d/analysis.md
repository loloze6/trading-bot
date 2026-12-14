---
line: 7.g patterns
backtest: 132-02.g1_heavy-volume-rally-next-day-fade_1d
idea tested: 132-02.g1_heavy-volume-rally-next-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4206 USD
---
## Findings
- **F1:** In choppy agitated coin-days (600 cases, 7.2 % of all coin-days), the short's next-day excess return rises with the day's return in units of its 20-day swing: slope +0.72 % per unit, t 2.51 over 555 cases with each day's cases taken together; the bins go from −2.9 % (t −1.78) after a −1 to −2 unit day to +1.3 % (t 1.29, 21 cases) after a day of 2 units or more.
- **F2:** Where the day closes in its own range also grades the next-day fade: slope +2.04 % per full range, t 2.16 over 600 cases. Days closing in the top fifth of their range give a short excess of +1.0 % (t 1.83, 121 cases). Days closing in the bottom fifth give −1.16 % (t −2.06, 118 cases), so the coin rises after those.
- **F3:** The fade after closes near the high shows in every year read. The short excess on days with a close location above 0.8 is positive in 2017, 2018, 2019, 2020 and 2021: +0.19 %, +0.92 %, +2.65 %, +0.31 % and +0.95 %, though no single year has a t above 1.7.
- **F4:** Volume does not grade the next day the way the brief says. The correlation of the volume ratio with the next-day short excess is 0.007, its quintiles show no order (from +0.19 % to −1.05 %), and on days with a 5-day rise its slope has t 1.60. Only the heaviest third of days rising one unit or more reaches +2.0 % (t 1.62, 26 cases).
- **F5:** The effect lasts one day only. Over 2 days on non-overlapping cases, the slopes on the day's scaled return and on the close location fall to t 1.70 and t 0.70. Over 3 days the bins by day size have no sign order.
- **F6:** Short closes and caveats. A strong 5-day rise combined with a close near the high gives +1.29 % next day (t 1.90, 43 cases). Days with neither give −1.02 % (t −2.37, 385 cases), so short exposure off these days loses. Many angles were read (weekday, coin, range width, 20-day range position, 3-, 5- and 10-day runs). Their other patterns, such as Tuesday's −2.4 % with t −2.78, have no reason behind them and are read as chance. F1 and F2 are the only graded slopes above t 2, and both are only modestly above it.

## Ideas
- `132-02.g1.g1_close-at-high-next-day-fade` (from F2, F3, F5, F6): In a choppy, agitated market, the higher a day closes within its own high-to-low range, the more the price falls over the next day.
- `132-02.g1.g2_scaled-rally-next-day-fade` (from F1, F4, F5): In a choppy, agitated market, the larger a day's rise against the coin's usual daily swing over the past 20 days, the more the price falls over the next day, whatever that day's volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
