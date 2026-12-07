---
line: 7.e profitable but not proven
backtest: 103-02.d1.b1_wide-day-uptrend-more-coins_1d
idea tested: 103-02.d1.b1_wide-day-uptrend-more-coins
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5834 USD
---
## Findings
- **F1:** The book's mean of 13.95 bps a day over 1025 days of its regime is mostly the market's own rise. Holding the position against the coins' mean daily return accounts for 10.81 bps, and timing for only 3.75 bps, with a t of 0.58.
- **F2:** The gain sits in two bull years and two coins. Windows w5 and w16 summed +1.26 and +0.94, against a total of about +2.7 over all windows. 2017 earned 44.5 bps a day, while 2016, 2018 and 2019 lost. ETH (sum +1.36) and BTC (+1.03) carry it, and ATOM lost (timing −23.9 bps).
- **F3:** The idea's own grading runs the wrong way. On the regime's non-overlapping 5-day grid (297 cases, 176 days), the width slope on the 5-day unusual return is negative: t −0.94 by day, and −1.36 at 10 days. The two narrowest width quartiles had +1.26 % and +1.82 % over 5 days, against −0.32 % and −0.60 % for the two widest. On the book's active cases, the top forecast quartile had −1.54 % against +3.80 % for the bottom.
- **F4:** Among the active grid cases, wide days that closed down were followed by a 5-day unusual return of −1.74 % (98 cases). Wide days that closed up were followed by +1.07 % (122 cases). This is the up-day split the brief named as refuting its theory.
- **F5:** In the regime, the coin's past 5-day return scaled by its 20-day swing grades the next days monotonically. The quartiles' 5-day unusual returns were −1.35 %, −0.19 %, +1.22 % and +2.61 %, and their 10-day ones −1.92 % to +5.55 %. The top half minus the bottom half has a Welch t of 1.91 (148 cases in the top half). The difference is positive in 4 of 6 years and in 4 of 6 coins, but the day-clustered slope t is only 0.68 at 5 days and 1.54 at 3 days.
- **F6:** On the day itself, the close-to-close move scaled by the swing grades the next 3 days. The top quartile was followed by +3.22 %, against −1.15 % for the bottom quartile, with a day-clustered slope t of 1.67 at 3 days. The effect fades at 5 days (t −0.30).

## Ideas
- `103-02.d1.b1.e1_agitated-uptrend-strong-close-continues` (from F3, F4, F6): In a rising, agitated market, the larger a day's close-to-close gain against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days. A wide day that closes up carries on, by more the stronger its close.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `103-02.d1.b1.e2_agitated-uptrend-weekly-push-continues` (from F1, F2, F5): In a rising, agitated market, the larger the coin's 5-day return against the standard deviation of its daily returns over the past 20 days, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
