---
line: 7.c no effect
backtest: 087-02.b1_scaled-three-day-rise-continues_1d
idea tested: 087-02.b1_scaled-three-day-rise-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3723 USD
---
## Findings
- **F1:** Over the plan's 3-day horizon the tested idea shows no effect: the mean excess return on the 466 cases with a positive forecast was -0.29 % (t -0.44, 235 days), and the idea's size was +0.10 % per case (strength 0.017, t 0.17), against a trade cost of 0.32 %.
- **F2:** In rising agitated bars the further rise is carried by the largest scaled 3-day rises only. Rises above one swing unit were followed by +5.9 % excess over 3 days (29 cases, 21 days, day-clustered t 2.22). Rises between 0 and 1 unit gave +0.15 % (58 cases, t 0.14). Rises at or below 0 gave -0.58 % (66 cases, t -0.33).
- **F3:** Two thirds (0.67) of the bars with a positive forecast had a scaled 3-day rise of at most one swing unit. This dilutes the measured mean toward zero, even though the forecast tracks the scaled rise closely (correlation 0.86). By forecast tercile the 3-day excess was +0.3 % (low), -1.2 % (mid) and +7.1 % (high, mean scaled rise 1.55), 29 cases each.
- **F4:** Over 5 days the large-push effect is stronger than over 3 days. Rises above one swing unit were followed by +8.1 % excess (17 cases, 13 days, t 3.46), and by bins: 1.0–1.5 units gave +6.9 % (t 3.31), above 1.5 units gave +10.2 % (t 2.06). Rises at or below 0 gave -2.6 % (t -0.98).
- **F5:** The 3-day result is fragile to the grid. The slope of the excess return on the scaled rise was 0.046 (t 2.80) on offset 0, 0.011 (t 0.65) on offset 1 and -0.006 (t -0.37) on offset 2. The mean after rises above one unit was +5.9 %, +0.4 % and +2.2 % on those offsets.
- **F6:** The large-push continuation is uneven across years and coins. After rises above one unit, 2020 gave -0.5 % (8 cases) and 2021 gave +8.3 % (21 cases). By coin, XRP gave +16.2 % (6 cases), XMR +4.2 % (12 cases) and ETH +2.1 % (11 cases); all three coins were positive.
- **F7:** Outside the rising agitated regime, scaled 3-day rises above 1.5 units were followed by +1.9 % over 3 days (49 cases). Inside it, the same rises gave +9.3 % (10 cases). The continuation is specific to this regime.

## Ideas
- `087-02.b1.c1_large-scaled-push-five-days` (from F2, F3, F4, F7): In a rising, agitated market, a coin whose 3-day return is large against its 30-day daily swing keeps rising over the next 5 days, and the larger that scaled 3-day rise, the larger the further rise, the gain growing steeply so that pushes of several usual daily swings carry most of it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
