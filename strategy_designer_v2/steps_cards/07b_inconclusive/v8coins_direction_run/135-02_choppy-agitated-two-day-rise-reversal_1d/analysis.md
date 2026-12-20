---
line: 7.b inconclusive
backtest: 135-02_choppy-agitated-two-day-rise-reversal_1d
idea tested: 135-02_choppy-agitated-two-day-rise-reversal
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2408 USD
---
## Findings
- **F1:** Step 5's result is on the predicted side but short of the bar. The slope's t is 1.86 on 93 cases over 66 days, against 2 needed, and the mean short-direction excess move is +2.5 %. The size reads the same way: an unusual move of +1.16 % per case, strength 0.067, with t 0.95 over 145 days.
- **F2:** The effect is graded as the idea says but rests on very few cases. On the explore half, the choppy-agitated rises on the 10-day grid number only 26 cases on 22 days, with a slope of -0.037 (t -1.67). By tercile of the two-day rise, the next 10 days' excess return goes from +9.5 % (smallest rises, 9 cases) to -1.2 % (middle, 8) to -5.9 % (largest, 9).
- **F3:** The shortage comes from the regime and the coin coverage, not from the effect. Choppy agitated is 7 % of the coins' days and spans 86 periods. Of the 12 coins named, only 7 ran, and LTC alone supplies 15 of the 26 explore-half rise cases (slope -0.057, t -1.82).
- **F4:** The same reversal shows on the fall side in this regime, so both sides together reach the bar on the explore half. Two-day falls in choppy agitated are followed by a 10-day excess of +14.9 % (13 cases, slope -0.19, t -1.32). Rises and falls pooled give a slope t of -2.01 at 10 days (39 cases, 33 days) and -2.86 at 5 days (80 cases, 67 days).
- **F5:** The effect is specific to choppy agitated. In the other regimes the rise-side slope at 10 days is flat or of the wrong sign: rising calm +0.198 (t 1.35), choppy calm +0.043 (t 0.88), all bars together +0.020 (t 0.68, 213 cases).
- **F6:** The book cannot pay with this move size. The total move per case is +0.21 %, 0.7 times the 0.31 % cost of a trade, because the coins' normal drift runs -0.95 % against the short. The book's Sharpe is -0.82.

## Ideas
- `135-02.b1_two-day-rise-reversal-more-coins` (from F1, F2, F3): In a choppy, agitated market, the larger a coin's two-day rise is against its usual daily move over the past month, the larger its fall over the next ten days.
- `135-02.b2_choppy-agitated-two-day-reversal` (from F2, F4, F5): In a choppy, agitated market, the larger a coin's two-day move against its usual daily move over the past month, the larger its move back the other way over the next ten days: a rise is followed by a fall and a fall by a rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
