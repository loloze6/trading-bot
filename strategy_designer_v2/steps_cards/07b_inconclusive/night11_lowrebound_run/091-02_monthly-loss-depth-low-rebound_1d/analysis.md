---
line: 7.b inconclusive
backtest: 091-02_monthly-loss-depth-low-rebound_1d
idea tested: 091-02_monthly-loss-depth-low-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4558 USD
---
## Findings
- **F1:** Step 5's slope is on the side the idea predicts but short of the bar (t +1.59 over 1377 cases on 352 days). In the explore half the evidence comes from a few crowded days: on down-month closes within 5 % of the 30-day low (139 cases on 66 days), the slope of the 5-day unusual move on the 30-day fall is +0.12 with a day-clustered t of 0.47 (10 days: +0.19, t 0.73). The same slopes counted case by case read t 2.58 and t 3.36, because the cases bunch on the same days across coins.
- **F2:** The effect is drowned by one market trend. Near-low cases in a falling 60-day trend have a mean 5-day unusual move of +1.5 % (98 cases, t 0.70). In a choppy trend they lose -8.3 % (26 cases, t -3.16), and in a rising trend -2.1 % (15 cases, t -0.50). The overall unusual move is therefore -0.27 % (t -0.62, 790 days).
- **F3:** The grading by depth of fall is not monotonic. By quartile of the 30-day fall, the mean 5-day unusual moves are +0.36 %, -1.56 %, -0.83 % and -0.86 %. Over 10 days, only the deepest quartile (falls of 36 % to 81 %) is positive at +0.55 %, against -3.4 % for the third quartile.
- **F4:** The effect is mixed over periods. In windows w1 to w14 the 10-day slope on the fall is +0.38 (t 1.20, 73 cases, 44 days). In windows w15 to w18 it is -0.11 (t -0.47, 61 cases on only 18 days).
- **F5:** Closeness to the low matters on its own. A new closing low is followed by +0.01 % over 5 days (73 cases, t 0.00), while closes 2.5 % to 5 % above the low are followed by -2.75 % (70 cases, t -2.45).
- **F6:** Per case, the total move of +0.28 % is 0.8 times the 0.37 % cost of a trade, so the book cannot pay at this size (Sharpe -0.04).

## Ideas
- `091-02.b1_monthly-loss-depth-rebound-more-coins` (from F1, F4): When a coin closes at or near its lowest close of the past 30 days, the more it has fallen over those 30 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
