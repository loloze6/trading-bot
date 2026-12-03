---
line: 7.c no effect
backtest: 104-02.d2_range-stretch-ten-day-rise_1d
idea tested: 104-02.d2_range-stretch-ten-day-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3799 USD
---
## Findings
- **F1:** Measured on its own, the 3-day range against the 20-day volatility does not grade the next days' excess return in rising agitated bars. The slope t is -1.10 at 1 day (516 cells), 0.10 at 3 days (170), 1.04 at 5 days (101) and 0.51 at 10 days (50). The step-5 size for the plan's 10 days is an unusual move of -1.37 % per case (t -1.00, 189 days), which is -0.083 of a usual move of 14.55 %, so the tested idea's effect is not there.
- **F2:** The 10-day quintiles do not climb with the range. From the narrowest quintile up, the excess returns are +0.2 %, +8.3 %, -2.6 %, +2.4 % and +8.1 % (10 cells each). By coin the widest tercile reverses: ETH +7.9 % and XMR +12.9 % against XRP -8.3 %. By year it is mixed: 2020 widest +1.3 % against middle -11.8 %, and 2021 widest +7.3 % against middle +12.5 %.
- **F3:** The range grades the next days only when the 3 days closed up.
- **F4:** Over 10 days the same split holds. After a 3-day rise the range terciles give -5.7 %, +14.4 % and +12.9 % (7, 10 and 8 cells). After a 3-day fall they give +2.6 %, -11.0 % and -0.4 %.
- **F5:** What the market rewarded instead is the coin's 20-day climb against its volatility.
- **F6:** At 20 days the range slope is t 2.38. That reading rests on only 21 cells and is carried by 3-day rises (t 4.65 against -0.21 after 3-day falls), so it is the same up-side split seen in F3, not a separate horizon effect.
- **F7:** The cost of a trade does not rescue the tested signal. Its total move per case is -0.44 %, which is -1.4 times the 0.32 % cost of a trade. The book's Calmar is 0.48, below the 0.75 bar.

## Ideas
- `104-02.d2.c1_wide-range-closed-up-continues` (from F3, F4, F6, F1): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against the volatility of its daily returns over the past 20 days, the larger its rise over the next 5 days, only while the coin closed those 3 days higher than it started them.
- `104-02.d2.c2_wide-range-in-strong-climb` (from F5, F2, F1): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against the volatility of its daily returns over the past 20 days, the larger its rise over the next 10 days, only while its 20-day return, measured against that volatility, is strong.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
