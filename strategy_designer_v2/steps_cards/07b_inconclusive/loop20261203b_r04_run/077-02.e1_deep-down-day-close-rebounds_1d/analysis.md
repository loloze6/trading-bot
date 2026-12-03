---
line: 7.b inconclusive
backtest: 077-02.e1_deep-down-day-close-rebounds_1d
idea tested: 077-02.e1_deep-down-day-close-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6717 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: the slope of the next-day excess return on the forecast is +0.00072 with a day-clustered t of 1.78, over 1187 cases on 576 days. The idea's size is small and unsure: the unusual move is +0.12 % per case, t 0.51 over 446 days, a strength of 0.023 of the coin's usual 4.73 % daily move.
- **F2:** The explore half holds few of those cases, only 161 down closes in the falling agitated regime over 71 days. They come from 5 coins (LTC 62, XRP 36, BCH 26, ZEC 21, XMR 16) and 4 windows (w10, w13, w14, w17). The years are 2019, 2020 and 2021 only. This is too little to grade a slope on, and the per-coin t's run from -0.98 to +0.17.
- **F3:** On those 161 cases the gradient by depth is flat at every horizon. The forecast slope has t -0.49 at 1 day, +0.28 at 2 days, +0.17 at 3 days and +0.68 at 5 days. The raw depth slope has t -0.27 at 1 day and +0.54 at 3 days.
- **F4:** By forecast quintile the next-day excess move does not grow with depth. It is +2.1 % and +1.7 % in the two shallowest quintiles, against +0.6 %, +0.8 % and +0.7 % in the three deepest.
- **F5:** What this half does show is that down closes in the regime rebound on average, without grading by depth: a mean next-day excess move of +1.18 %, t 2.00 over 71 days. That rebound grows with the size of the day's own fall rather than with the depth below the 20-day high. The 3-day slope on the fall in 20-day standard deviations has t 2.77, and on the raw fall t 2.54. The largest fall quartile is followed by +4.5 % over 3 days, the smallest by -1.1 %.
- **F6:** Per case, the total move (+0.22 %) is 0.7 times the 0.33 % cost of a trade. The unusual move is 0.4 times that cost. Even if the effect is confirmed on more data, a book on this one-day horizon cannot cover its costs.

## Ideas
- `077-02.e1.b1_deep-down-close-rebound-more-coins` (from F1, F2, F3): In a falling, agitated market, when a coin closes down on the day, the further that close sits below its highest high of the past 20 days, measured in its 20-day standard deviation of daily returns, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
