---
line: 7.c no effect
backtest: 133-02_lower-sweep-reclaim-reversal_4h
idea tested: 133-02_lower-sweep-reclaim-reversal
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4373 USD
---
## Findings
- **F1:** Over the plan's own 12 hours (3 bars) the lower sweep-and-reclaim bar has no lean either way: its mean excess return is -0.05 % (t -0.33, 2280 cases on 934 days). At 24 and 48 hours it is +0.09 % (t 0.29) and +0.24 % (t 0.38), so no horizon out to two days shows the claimed rebound.
- **F2:** What the market does instead is continue the sweep over the next 4 hours (1 bar). After a lower sweep-and-reclaim the coin falls 0.14 % more than its drift (t 2.39, 6440 cases on 1514 days). Both sides together continue in the sweep's direction by 0.10 % (t 2.89, 13132 cases on 2073 days), and the move has faded by 8 hours (t 0.81) and 12 hours (t 0.04).
- **F3:** The 4-hour continuation after a lower sweep-and-reclaim grows with how firmly the bar closed back above the prior 24-hour low. By close-margin tercile it is 0.08 % (t 1.43), 0.06 % (t 0.92) and 0.29 % (t 2.25), which is the opposite of the theory's claim that a firmer close back means a larger rebound.
- **F4:** The 4-hour continuation grows with the sweep bar's volume against its prior 20 bars. On the lower side it is 0.27 % (t 2.27) in the top volume tercile against 0.11 % and 0.05 % in the lower two. On the upper side it is 0.19 % (t 2.78) in the top tercile against -0.01 % and -0.03 %. Heavy volume marks follow-through, not exhaustion.
- **F5:** The 4-hour continuation points the same way across the coins tested: all 11 coins have a positive mean, from 0.04 % to 0.25 %. BTC (t 2.13), LTC (t 1.97) and ZEC (t 2.08) are the strongest.
- **F6:** It also points the same way in all six years (2016 to 2021), from 0.00 % (2019) to 0.22 % (2016, t 3.60), and in both odd and even windows (lower side 0.19 % t 1.95 and 0.10 % t 1.38).
- **F7:** The 4-hour continuation is found in rising markets (agitated 0.18 % t 2.05, calm 0.10 % t 1.80) and choppy calm markets (0.19 % t 2.49). It is absent in falling markets (agitated -0.07 %, calm -0.01 %).
- **F8:** The continuation is small next to what a trade costs. At about 0.14 % to 0.29 % per case it is under the 0.31 % round-trip cost, so a book on it pays only if the move per case is larger, as it is on the heaviest-volume, firmest-close sweeps (F3, F4).

## Ideas
- `133-02.c1_lower-sweep-reclaim-continues-down` (from F2, F3, F4, F5, F6, F8): When a 4-hour bar's low goes below the lowest low of the coin's previous 24 hours and the bar closes back above that low, the price falls over the next 4 hours. The fall is larger the heavier the bar's volume against its recent bars and the further above that low the bar closed.
- `133-02.c2_heavy-volume-sweep-follow-through` (from F2, F4, F5, F6): When a 4-hour bar pushes beyond the highest high or lowest low of the coin's previous 24 hours and closes back inside that range, the price moves on in the direction of the push over the next 4 hours. The move is larger the heavier the bar's volume against its recent bars.
- `133-02.c3_rising-market-sweep-continuation` (from F2, F3, F7): In a rising market, when a 4-hour bar pushes beyond the highest high or lowest low of the coin's previous 24 hours and closes back inside that range, the price moves on in the direction of the push over the next 4 hours. The move is larger the further the bar closed back inside the range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
