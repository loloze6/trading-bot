---
line: 7.a not observable
backtest: 122-03.a1_persistent-selling-forecast-rebuilt_1d
idea tested: 122-03.a1_persistent-selling-forecast-rebuilt
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3196 USD
---
## Findings
- **F1:** The idea's situation is common, not rare. Of 12,662 recorded bars, 4,079 are in the falling regime (32 %). On 3,520 of those falling bars a 20-day share of down days could be computed from the closes, and on 53.8 % of them down days are the majority (mean share 0.529, quartiles 0.45 and 0.60, range 0.15 to 0.85). Falling bars occur in every coin, from TRX's 28 to LTC's 718, and in 14 of the 18 explore windows, with most of them in w8 to w14 and w17 to w18.
- **F2:** The 0 cases come from the strategy, not the data. All 4,079 falling bars were routed to the detector's `unknown` slot, which is the one slot carrying the down-share component, and the component was computed on 4,035 of them. Yet the forecast is non-zero on 0 of 12,662 bars and the position is non-zero on 0 bars, so step 5 saw "no active bar" and step 6 saw 0 trades. The falling state is sent to the slot named `unknown`, and the engine appears to hold that slot flat, or to zero the forecast there, even though the component runs.
- **F3:** This explore half alone holds about 4,079 / 10 ≈ 408 falling cells of the 10-day grid. With the down-majority share of 53.8 %, that gives roughly 220 cases. This is an estimate: the exact grid count failed in round 2 on a missing debug column. It is still above the plan's minimum of 100 cases, and the check half and the wider coin list add more.
- **F4:** The record did not run on the idea's coins. It ran on XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC and ETH (the brief's list, with FIL at 1 window, TRX at 3 and DOGE at 4). The idea names XMR, LINK, SOL, NEAR, UNI and AAVE, which were missing, and not FIL or BCH, which were added.

## Ideas
- `122-03.a1.a1_persistent-selling-rerun-properly` (from F1, F2, F3, F4): In a falling market, the larger the share of down days in a coin's past 20 days, the more it falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
