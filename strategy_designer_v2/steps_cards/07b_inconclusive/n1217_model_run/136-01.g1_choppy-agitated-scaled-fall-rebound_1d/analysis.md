---
line: 7.b inconclusive
backtest: 136-01.g1_choppy-agitated-scaled-fall-rebound_1d
idea tested: 136-01.g1_choppy-agitated-scaled-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2443 USD
---
## Findings
- **F1:** The test's result points the idea's way but falls short of the bar: the slope of the 2-day excess return on the forecast is +0.00108 with a day-clustered t of 1.67 over 316 days, and the size is an unusual move of +0.80 % per case (t 1.92, 395 days, strength 0.109), so the total move of +1.10 % is 4.0 times the 0.28 % cost of a trade.
- **F2:** The effect is spread across every coin but too thin on each to show: all 7 coins that ran in the explore half have a positive mean excess 2-day return (BTC +0.76 % n 30, LTC +2.05 % n 47, ZEC +1.54 % n 40, XRP +0.51 % n 20, ADA +3.61 % n 7, ATOM +2.95 % n 4, DOGE +3.42 % n 4), yet none reaches t 2 (highest LTC 1.89), and the pooled 152 grid cases give +1.59 % with t 2.13.
- **F3:** The rebound grows with the fall, as the idea says, and is carried by the deepest falls: in choppy agitated bars, falls of 1 to 2 usual daily moves are followed by +6.50 % over 2 days (t 3.42, n 26), while falls of 0.5 to 1 give +0.23 % (n 47) and falls under 0.5 give -0.01 % (n 62); the forecast's top tercile gives +3.91 % (t 2.92, n 51) against -0.44 % for the middle one.
- **F4:** The graded slope is clear on the down days of the explore half: the excess 2-day return on the fall depth has a slope of 0.0333 with t 2.38 (n 138) in choppy agitated, and 0.0165 with t 2.49 (n 392) across all choppy days, calm and agitated together.
- **F5:** The rebound does not depend on where the day closed, as the idea claims: the mean excess 2-day return is +1.11 % for closes in the lowest third of the range (n 65), +1.77 % for the middle third (n 76) and +3.13 % for the top third (n 11).
- **F6:** The effect varies by year, which is what drowns it on this sample: 2021 gives +3.20 % (t 2.32, n 58), while 2020 gives -0.12 % (n 49).
- **F7:** Only 7 of the 12 listed coins ran (only BTC and LTC over all 18 windows; ATOM, LDO, GRT and NEAR are not in the data or did not run), and the choppy agitated regime covers 7 % of the coins' days, so the test is short of cases, not short of effect; the data offers 19 coins, including ETH, XMR, LINK, UNI, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO, which were not tested.

## Ideas
- `136-01.g1.b1_choppy-agitated-fall-rebound` (from F1, F2, F3, F4, F7): In a choppy, agitated market, the deeper a coin's one-day fall measured in units of its 20-day swing of daily returns, the larger its rise over the next two days, wherever the day closed in its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
