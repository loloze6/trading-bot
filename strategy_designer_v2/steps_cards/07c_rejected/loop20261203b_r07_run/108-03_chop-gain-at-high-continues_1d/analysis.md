---
line: 7.c no effect
backtest: 108-03_chop-gain-at-high-continues_1d
idea tested: 108-03_chop-gain-at-high-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4195 USD
---
## Findings
- **F1:** The tested idea's grading is not in the market. Inside the choppy agitated regime, among the coins with a positive 20-day gain (the plan's cases), the Spearman correlation between the gain and the excess return is negative: -0.12 for the 20-day gain and -0.19 for the nearness to the 30-day high over 10 days (29 cases), and -0.42 and -0.68 over 20 days (13 cases). This matches step 5's Spearman of -0.02 over 157 cases.
- **F2:** What the market did instead is a split between sign and extremes rather than a graded rise. Across the 134 grid bars of the regime, the 5-day excess return by quintile of the 20-day gain was -0.76 %, -5.05 % (t -2.11), +5.15 %, +6.75 % and then only +1.98 % (t 0.72) in the top quintile. The largest gains stall and the moderate ones carry.
- **F3:** Nearness to the month's high adds nothing. By quintile of the close's position in its 30-day range, the 5-day excess return was +0.37 %, -6.45 % (t -4.22), +5.19 %, +2.50 % and +1.97 % (t 0.71). The top of the range is not the best place, and the second-lowest quintile is the clearest loser.
- **F4:** On the explore half, the bare sign of the gain did carry. Coins with a positive 20-day gain in the regime returned +5.16 % excess over 5 days (59 cases, 47 days, day-clustered t 2.15, strength 0.36), +6.25 % over 10 days (29 cases, t 1.82) and +10.1 % over 20 days (13 cases, t 1.31). Coins with no gain returned -2.36 % over 5 days (56 cases, t -0.94).
- **F5:** The full test reduces F4 to almost nothing, so the explore half overstates the effect. On every window, step 5 measured an unusual move of +0.40 % per case over 5 days (t 0.37, 118 days, strength 0.037). That is only 1.3 times the 0.30 % cost of a trade, so the later windows must have pointed the other way.
- **F6:** The explore-half gain is spread thin and leans on a few cases. Over 5 days every coin is positive but none is sure on its own: ETH +2.8 % (10 cases), LTC +5.5 % (23), XMR +1.1 % (14), XRP +13.0 % (6), ZEC +2.1 % (14), all with t ≤ 1.26. Over 10 days, XRP's 3 cases (+25 %) and one window (w16) lift the mean, while w15's 7 cases give -0.05 %.
- **F7:** The weak side behaves as the brief says, with no rebound. In the lowest tercile of the 20-day gain the 10-day excess return was -6.81 % (19 cases, t -1.94), and over 1 day the no-gain coins returned -2.36 % (t -2.01).
- **F8:** The positive overall relation between gain and return comes from weak coins falling, not strong coins rising more. Over all 134 regime bars, the Spearman between the 20-day gain and the excess return was +0.20 over 5 days, +0.30 over 10 days and +0.33 over 20 days. Inside the gainers alone it is negative (F1).

## Ideas
- `108-03.c1_chop-gain-above-usual-carries` (from F2, F3, F4, F7, F8): In a choppy, agitated market, a coin whose 20-day return stands above its own usual 20-day return of the past two months keeps rising over the next 10 days; the further above its usual it stands, the larger the rise.
- `108-03.c2_chop-gain-pullback-carries` (from F1, F2, F3): In a choppy, agitated market, a coin that gained over the past 20 days but closes below its 30-day high rises over the next 20 days; the further below the high it closes while its gain holds, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
