---
line: 7.b inconclusive
backtest: 114-01_smooth-rise-keeps-rising_1d
idea tested: 114-01_smooth-rise-keeps-rising
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5355 USD
---
## Findings
- **F1:** Step 5's main slope is on the idea's side but below the bar: slope 0.00157 with t 1.77 on 2,152 grid cases over 271 days, and the ordinary-day slope is positive at 0.00319. The size is a +2.02 % unusual move per 14-day case (t 2.81, 1,002 days, strength 0.080), so a real but small effect that these cases cannot separate from noise. The test ran on only 12 coins, while ETH, ADA, LINK, UNI, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO also have daily data in the folds.
- **F2:** In the explore half (w1 to w18) the pooled slope is only 0.00152 with t 0.98 on 816 cases over 158 days. The long side (0.00133, t 0.53) and the short side (0.00137, t 0.60) point the same way, so the effect is weak but not one-sided.
- **F3:** The effect is mixed across years, which dilutes the pooled t. In 2018 the slope is -0.0084 (t -2.28) and in 2021 it is +0.0057 (t 1.76). The directional excess return is +14.4 % in 2017 and +5.4 % in 2021, against -3.3 %, -2.8 % and -2.0 % in 2018, 2019 and 2020.
- **F4:** The 28-day move's size carries what shows, not its smoothness. In a joint regression the clipped 28-day return has coefficient +0.235 (t 2.13) and its product with the efficiency ratio has -0.456 (t -2.18). Inside the 2nd to 4th quartiles of move size, jumpy paths continue by +8.2 %, +4.6 % and +6.6 % against +0.9 %, 0.0 % and +0.3 % for smooth ones (about 76 cases per cell). This mixes the forecast's two parts against each other.
- **F5:** No regime or horizon holds the effect clearly. By trend: rising has slope 0.0046 (t 1.48, 331 cases), choppy 0.0015 (t 0.93) and falling -0.0012 (t -0.53). By horizon on raw returns: 7 days t 1.22, 21 days t 1.68 and 28 days t 1.37, none above the plan's 14-day reading.

## Ideas
- `114-01.b1_smooth-rise-more-coins` (from F1, F2, F3, F5): The more a coin has risen over the past 28 days and the more smoothly it rose, its net 28-day gain being a larger share of the sum of its daily moves in either direction, the more it keeps rising over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
