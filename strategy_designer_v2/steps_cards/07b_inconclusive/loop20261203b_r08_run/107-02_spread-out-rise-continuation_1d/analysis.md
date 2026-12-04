---
line: 7.b inconclusive
backtest: 107-02_spread-out-rise-continuation_1d
idea tested: 107-02_spread-out-rise-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3656 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: the slope's day-clustered t is 1.80 against the 2 needed, the forecast-weighted excess return is +4.16 % (check passed), and there are only 40 grid cells with a forecast above 0, on 33 days.
- **F2:** The sample is very thin. The explore half shows only 60 rising-calm 10-day grid cells on 5 coins (ETH 31, XMR 11, XRP 11, LTC 5, BCH 2), and just 12 of them have a forecast above 0.
- **F3:** The forecast is close to all-or-nothing. It is 0 on 48 of 60 cells, and 8 of the 12 positive cells sit at the +20 cap. The graded test therefore mostly compares "steady" against "not steady", and its precision depends on the count of the few steady cases.
- **F4:** On those few cases the effect is on the idea's side at every horizon checked. Unclustered slope t is 2.82 at 5 days (116 cells, 27 positive), 3.44 at 10 days (60 cells, 12 positive) and 2.19 at 20 days (31 cells, 7 positive). The 10-day excess return is +14.5 % on positive-forecast cells against -5.1 % on zero cells (Welch t 2.16).
- **F5:** The mean is lifted by one extreme case, an XRP cell in w15 with +96.8 % excess. Without it the effect still holds:
- **F6:** Steadiness adds to the size of the rise rather than standing in for it, as the brief's third test asks.
- **F7:** The idea's per-case size as step 5 measured it is close to zero: unusual move +0.10 % (t 0.05, 73 days, 75 cases) against a total move of +1.52 %, which is 4.8 times the 0.31 % cost of a trade. With so few cases, the size is not yet distinguishable from noise in either direction.

## Ideas
- `107-02.b1_steady-rise-more-coins` (from F1, F2, F3, F4, F5, F6): In a rising, calm market, the smaller the part of a coin's 20-day rise that comes from its three largest up days, the more the coin rises over the next 10 days. A rise spread evenly over many days is followed by more gain than one made in a few jumps.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
