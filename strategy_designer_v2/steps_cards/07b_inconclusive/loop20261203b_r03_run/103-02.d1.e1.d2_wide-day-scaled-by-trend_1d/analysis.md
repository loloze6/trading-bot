---
line: 7.b inconclusive
backtest: 103-02.d1.e1.d2_wide-day-scaled-by-trend_1d
idea tested: 103-02.d1.e1.d2_wide-day-scaled-by-trend
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2124 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar. The pooled slope is +0.00057 with t 1.34 on 929 regime grid bars, and the forecast-weighted mean excess is +0.44 %. The size is +0.87 % unusual move per case (strength 0.125, t 1.00 over 139 days), only 163 to 229 cases, with half of the 12 brief coins absent from the explore record (only ADA, ETH, XMR, XRP ran).
- **F2:** The effect is mixed across coins and years. On grid bars with forecast > 0 the 3-day excess return is +5.85 % on XRP (11 cases), +0.74 % on XMR (23) and −0.56 % on ETH (29). By year it is +1.36 % in 2021 (51 cases) and −0.34 % in 2020 (12).
- **F3:** The day's width alone points the idea's way more clearly than the product with the 20-day rise. In the regime the 3-day excess return rises steadily over range quartiles (−1.35 %, +0.44 %, +1.20 %, +3.92 %; slope t 1.91, 170 cases), while the forecast's slope has t 0.86 on the same grid.
- **F4:** Width works on both up and down days. The widest quartile gains +4.38 % after down days (23 cases) and +3.40 % after up days (20 cases).
- **F5:** The 20-day-rise factor sets the forecast to zero on about two thirds of the regime grid bars (130 of 193), and on its own it shows no slope (t −0.08). Its quartiles rise only from −0.29 % to +2.01 %. So the multiplier mostly thins the cases rather than sharpening them.
- **F6:** The effect shows at 3 days and fades at other horizons. The forecast's slope has t 1.29 at 1 day, 0.86 at 3 days, 0.00 at 5 days and −0.06 at 10 days.

## Ideas
- `103-02.d1.e1.d2.b1_wide-day-trend-more-coins` (from F1, F2): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days, the larger the 20-day return is above the coin's usual 20-day return, so that wide days after a stalled 20-day rise carry the least rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
