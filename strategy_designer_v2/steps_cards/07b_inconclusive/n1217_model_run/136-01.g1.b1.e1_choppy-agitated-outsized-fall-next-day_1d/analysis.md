---
line: 7.b inconclusive
backtest: 136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day_1d
idea tested: 136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2590 USD
---
## Findings
- **F1:** The test's main measure is on the side the idea predicts but just short of the bar: +1.03 % unusual next-day move per case, with t 1.95 over 190 days and 262 cases. That is 0.20 of a usual day and 3.7 times the 0.28 % cost of a trade, but the test drew on choppy agitated days only, 7 % of the coins' days and 94 periods, on 8 coins in the explore half.
- **F2:** In choppy agitated bars on a 1-day grid, the rebound appears once the fall exceeds one usual day. Falls of 1 to 1.5 usual days give +3.16 % (t 2.02, 31 cases) and falls of 1.5 to 2 give +3.20 % (t 2.14, 15). Falls of 0 to 0.5 give only +0.49 % (t 0.85, 118), falls of 0.5 to 1 give +0.09 % (t 0.13, 93), and up days give -0.04 % (313). The idea's grading holds there.
- **F3:** The negative slope that also failed the test (-1.4e-05) comes from how the forecast caps large falls. Regressed on the raw fall in usual days, the unusual move rises with the fall: slope +0.0145 (p 0.016) in choppy agitated and +0.0142 (p 0.000004) across all choppy bars. The forecast puts every fall of two usual days or more at 20, and the 2-to-3 bin is weak (+0.73 %, 11 cases), so the slope on the forecast flattens.
- **F4:** The effect is strongest in the brief's own regime. After falls of one usual day or more, the next day gives +3.14 % (t 3.01, 63) in choppy agitated, against +0.76 % (t 1.40, 85) in choppy calm, +0.20 % (t 0.48, 179) in falling calm and -0.11 % (103) in rising calm.
- **F5:** The effect is spread out rather than carried by one coin or one year. Choppy agitated falls of one usual day or more rebound on 6 of 7 coins: ZEC +2.35 % (23), LTC +2.88 % (15), XRP +6.98 % (9), BTC +3.33 % (8). The only negative coin is ATOM, with 3 cases. Every year but 2017 is positive (-0.36 %, 6 cases), with 2020 at +4.29 % (t 2.44, 22) and 2021 at +3.48 % (t 1.66, 24).
- **F6:** The effect does not depend on a close pinned at the low. Days closing in the low third of their range give +2.49 % (t 2.45, 51) and days closing mid-range give +5.90 % (t 1.74, 12). The cases are few per coin, which is why the day-clustered t stops near 2.
- **F7:** Over two days the effect is also positive. Choppy agitated falls of 1 to 1.5 usual days give +5.68 % (t 2.37, 19) and falls of 1.5 to 2 give +8.62 % (t 3.07, 7). This supports the brief's two-day horizon, but on fewer independent cases.

## Ideas
- `136-01.g1.b1.e1.b1_choppy-agitated-fall-more-coins` (from F1, F2, F4, F5, F6): In a choppy, agitated market, the further a coin's one-day fall exceeds its 20-day swing of daily returns, the larger its rise over the next day. The rise grows faster than the fall, so falls of a fraction of a usual day add little and falls of more than a usual day add most, wherever the day closed in its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
