---
line: 7.c no effect
backtest: 039-02.d2_falling-market-low-close-rebound_1d
idea tested: 039-02.d2_falling-market-low-close-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4201 USD
---
## Findings
- **F1:** The tested idea is not in the data: over all windows its timing gain has a t of -0.16 over 972 days. Its size is +0.01 % per case (t 0.07, 782 days), against a trade cost of 0.33 %. In the explore half, close location ranks next-day excess return only weakly: Spearman -0.104 over 452 falling-agitated bars, low-minus-high quintile +0.78 % vs -0.60 %, Welch t 2.33. So the effect that does show is too small, and it disappears once the check windows are added.
- **F2:** The weak effect splits by period. It is negative (the idea's direction) in w10 (rho -0.204), w13 (-0.282) and w14 (-0.325), i.e. 2019 and 2020. It turns positive in w17 (rho +0.095, 188 bars), the 2021 falling-agitated stretch, where late-day pressure continued instead of reverting.
- **F3:** The whole close-location effect sits on days whose high-low range is wide against the coin's own past 20 days. In the widest third, rho is -0.248, low closes earn +1.93 % next-day excess and high closes -0.91 % (Welch t 3.51, day-clustered t 2.24, 80 days). In the narrow and middle thirds, rho is -0.010 and -0.065 (day t 0.21 and 0.22).
- **F4:** Wide-range low closes rebound in every year (+0.53 % in 2019, +2.28 % in 2020, +1.02 % in 2021; 67 cases). They rebound on 4 of 5 coins (BCH +2.04 %, LTC +1.71 %, XRP +1.88 %, ZEC +0.78 %; XMR -1.40 % on 5 cases). The move carries to +2.16 % excess over two days, about 6 times the cost of a trade.
- **F5:** Among down days, a low close rebounds more the larger the day's fall: +1.45 % next-day excess after the biggest third of falls (49 cases), +1.15 % after the middle third (41), -0.66 % after the smallest third (15).
- **F6:** Only the long side earns anything: in the explore half the book's gross gain per bar is +0.389 % on 196 long bars and -0.004 % on 254 short bars. The idea's short half (high closes) adds turnover (mean |allocation change| 0.47 a bar) and no gain.
- **F7:** Past one day the relation does not persist: at 5 days high closes outrun low closes (quintile means +6.38 % vs -1.87 %, t -2.46, 91 cases). Rho is near zero at 2, 3 and 10 days (-0.014, -0.046, -0.015).

## Ideas
- `039-02.d2.c1_wide-day-low-close-rebound` (from F3, F4, F6, F1): In a falling, agitated market, the lower a coin closes within a day's high-low range and the wider that range is against the coin's own ranges of the past 20 days, the larger its rise over the next day.
- `039-02.d2.c2_big-fall-low-close-rebound` (from F5, F6, F2): In a falling, agitated market, the larger a coin's one-day fall into a close near the day's low, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
