---
line: 7.d confirmed, not profitable
backtest: 133-02.g2_crowd-burst-move-continues_1d
idea tested: 133-02.g2_crowd-burst-move-continues
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5627 USD
---
## Findings
- **F1:** The book's whole gain comes from its long side and its short side loses. Long coin-days earn +30.3 bps a day (sum +7.12 over 2351 coin-days), while short coin-days lose -6.2 bps a day (sum -0.86 over 1390). On the 10-day grid, long cases have a signed excess return of +13.6 % (t 2.61, 85 cases) and short cases +1.6 % (t 0.45, 61 cases).
- **F2:** Both failed measures come from the shorts. In my rebuild, before fees, the book has a deepest fall of -73.9 % and a Calmar of 0.21. Its worst 30-day stretch lost -1.66 on short positions against -0.13 on longs, mostly shorts held in rising markets (-0.79) and in markets with no regime (-0.83).
- **F3:** Dropping the short side repairs both failed measures in the same rebuild, before fees. The long-only book has a Sharpe of 1.18 against 0.57, a Sharpe minus holding of +0.13 against -0.48, a deepest fall of -25.3 % against -73.9 %, a Calmar of 1.43 against 0.21 (the rule asks for 0.75), and a lowest one-window-left-out Sharpe of 0.86. The short-only book has a Sharpe of -0.57.
- **F4:** Inside the long side the effect is graded by the forecast's strength. The upper half of long forecasts has a 10-day excess return of +26.2 % (t 2.90, 42 cases) against +1.2 % (t 0.27, 43 cases) for the lower half. The top third of |forecast| on longs gives +25.9 % (t 2.60, 37 cases).
- **F5:** The long continuation is strongest in a rising market, and the regime alone does not earn it. Long signals in a rising market have a 10-day excess return of +22.6 % (t 2.06, 34 cases). Bars in a rising market without a signal have -3.6 % (t -1.37, 164 cases). Long signals in falling and choppy markets have +5.6 % (t 1.24) and -1.9 % (t -0.46). A rising market is where a crowd joining an established up-move fits the brief's theory of unfinished pressure.
- **F6:** A rising market alone does not save the book on calendar days. Long-only restricted to a rising market has a Calmar of 0.53 and a Sharpe minus holding of -0.23 on calendar days; that book was not re-read on its own regime days. Long-only on every regime keeps the better calendar book (F3).

## Ideas
- `133-02.g2.d1_crowd-up-burst-keeps-rising` (from F1, F2, F3, F4): A coin's three-day rise made while its number of trades rises above its own 30-day norm and its average trade size falls below its own norm continues upward over the following 10 days. The larger the trade-count excess and the trade-size shortfall together, the larger the rise.
- `133-02.g2.d2_crowd-up-burst-in-uptrend` (from F1, F4, F5, F6): In a rising market, a coin's three-day rise made while its number of trades rises above its own 30-day norm and its average trade size falls below its own norm continues upward over the following 10 days. The larger the trade-count excess and the trade-size shortfall together, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
