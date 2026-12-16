---
line: 7.e profitable but not proven
backtest: 133-03.e2_extreme-up-volume-shift-rise_1d
idea tested: 133-03.e2_extreme-up-volume-shift-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4723 USD
---
## Findings
- **F1:** The book's gain does not come from the tested shift. It comes from the level of the 10-day up-day volume share. Its top fifth (share ≥ 0.68) sits in a position 95 % of the time and carries 2.48 of the 4.24 summed daily contributions on regime days. The next fifth carries 1.36. The bottom three fifths carry 0.41 together, with the coin's next-day return 119 bps in the top fifth against 9 to 65 bps below.
- **F2:** As a signal on the rising-calm grid, the level's top fifth has a 10-day excess return of +12.8 % (t 2.34, 18 independent days), against −0.4 % in the bottom fifth. Its Spearman rank correlation with the excess return rises with the horizon: 0.06 at 5 days, 0.15 at 10, 0.23 at 20. So the plan's 5-day horizon measured it where it is weakest.
- **F3:** The same holds for the book's own forecast. Its top quartile has an excess return of +6.1 % at 5 days, +14.6 % at 10 days and +20.5 % at 20 days, against +0.1 %, +0.1 % and +2.1 % for zero-forecast bars (n 29 and 142). The tested 5-day top-fifth measure gave t 0.28.
- **F4:** The level's 10-day edge holds in both halves of the explore period. The top fifth's excess return is +10.9 % against +4.7 % for the rest in w1-w10, and +14.1 % against −2.0 % in w11-w18. By coin it is positive in BTC (+7.2 % vs −0.2 %, 11 cases) and ETH (+14.8 % vs −1.3 %, 7 cases).
- **F5:** Much of the level is the price's own recent path. It correlates 0.80 with the vol-scaled 10-day return, and in a joint fit the return's coefficient on the 10-day excess return (2.29 % per standard deviation) is about twice the volume share's (1.06 %). The count of up days alone does about as well in the top fifth (+13.0 % at 10 days, t 2.46).
- **F6:** The part that is the brief's distribution footprint is the up-day volume share minus the share of up days. It ranks the 10-day excess return better than the up-day count does (Spearman 0.175 against 0.054). Its top fifth has +8.6 % at 10 days (t 2.02, 19 days), but only +4.2 % at 5 days (t 1.67) and +7.1 % at 20 days (t 0.52).
- **F7:** On the days of its regime the book earns 42.7 bps a day. Of that, 15.0 bps is the coins' own rise and 27.8 bps is timing: the next-day excess return is +48.8 bps on 659 coin-days in a position against −18.9 bps on 605 coin-days out. Holding the same coins makes more per day (68.7 bps) but with a lower Sharpe (2.64 against 3.06).
- **F8:** The gain is concentrated in BTC (1.97) and ETH (1.99) of the 4.88 summed contributions, plus XRP (0.95). It is concentrated in windows w11 (1.14), w14 (0.83) and w15 (1.27), with w18 negative (−0.28). The top 10 of 310 trades give 33 % of the net trade profit.

## Ideas
- `133-03.e2.e1_up-volume-share-ten-day-rise` (from F1, F2, F3, F4): In a rising calm market, the larger the share of a coin's last 10 days of volume that traded on up days, the more its price rises over the next 10 days.
- `133-03.e2.e2_up-volume-excess-over-up-days` (from F5, F6, F2): In a rising calm market, the more a coin's share of its last 10 days of volume on up days exceeds its share of up days in those 10 days, the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
