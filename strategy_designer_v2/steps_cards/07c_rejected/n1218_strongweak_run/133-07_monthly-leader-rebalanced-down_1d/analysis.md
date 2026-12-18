---
line: 7.c no effect
backtest: 133-07_monthly-leader-rebalanced-down_1d
idea tested: 133-07_monthly-leader-rebalanced-down
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4172 USD
---
## Findings
- **F1:** The tested setting shows no fade of the leaders. At a 7-day horizon on the 30-day lead, the rank correlation with the 7-day return beyond the coin's normal drift is -0.009 (p 0.80, 873 cases). The top lead quintile's excess return is +0.08 %, against +2.76 % for the bottom quintile. The slope is -1.6 % per standard deviation of lead, with a day-clustered t of -1.46 (167 days). Step 5's verdict t on the short-only cases is -0.81.
- **F2:** The give-back of a gap shows over a longer horizon and a shorter lead. Over the next 14 days, the slope of the excess return on the 3-day lead is -2.5 % per standard deviation (t -3.21, 512 cases, 99 days), and on the 7-day lead it is -3.4 % (t -2.26). Over the next 30 days, the 7-day lead gives -9.8 % (t -2.88, 204 cases, 39 days). The same leads read as a rank among the coins give t between +0.10 and -1.18, so the size of the gap matters, not the coin's place in the list.
- **F3:** The laggards carry the effect more than the leaders. Over the next 30 days, the bottom quintile of the 7-day lead earns an excess of +21.1 % and the top quintile -11.7 % (30-day lead: +13.3 % against -14.6 %). At 7 days in a falling market (the other coins' 30-day move below 0), the slope on coins behind the group is -2.3 % (t -2.40, 191 cases). On coins ahead of the group it is -0.4 % (t -0.39, 193 cases).
- **F4:** The 14-day give-back of the 7-day lead depends on the coin's trend. It is -3.0 % per standard deviation in a rising trend (t -2.11, 208 cases). It is -1.6 % in a choppy trend (t -0.57, 110 cases) and +1.2 % in a falling trend (t 0.63, 147 cases).
- **F5:** The short-only book lost because it was short against the coins' drift. Per case, the total move was -1.41 % against a trade cost of 0.34 %, of which -1.14 % was the coins' normal drift. The book's Sharpe was -1.19 and its yearly return -24.0 %.
- **F6:** The coins do not agree on the 30-day lead's 7-day effect. On DOGE, leaders earned -8.4 % against +5.2 % for laggards (rho -0.21). On DOT, leaders earned +5.9 % against -4.7 % for laggards (t +1.99). On LTC, XMR and XRP, the gap was within ±2 %.

## Ideas
- `133-07.c1_weekly-laggard-catches-up` (from F2, F3, F5): A coin whose 7-day return has fallen further below the average 7-day return of the other coins in its market rises over the next 14 days, and the wider that shortfall, the larger the rise.
- `133-07.c2_rising-market-weekly-gap-reverts` (from F2, F4): In a rising market, a coin whose 7-day return has moved away from the average 7-day return of the other coins in its market moves back toward them over the next 14 days. It falls after running ahead and rises after falling behind, and the wider the gap, the larger the move back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
