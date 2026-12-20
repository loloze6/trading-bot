---
line: 7.e profitable but not proven
backtest: 140-01.b1.d1_heavy-up-bar-rising-market_4h
idea tested: 140-01.b1.d1_heavy-up-bar-rising-market
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6605 USD
---
## Findings
- **F1:** The book's gain is narrow. On rising coin-days it earns 16.3 bps a day: 6.5 bps come from the market's own rise and 9.8 bps from timing. The 20 best coin-days carry 67.5 % of its summed gain, and the 50 best of its 2819 trades carry 59.8 % of the trades' net (median trade +0.54 % against a mean of +2.39 %). On the same days its Sharpe is 1.53 against holding's 1.48.
- **F2:** One coin and one window carry much of the book. DOGE has 270 of 4585 coin-days but gives 32.5 % of the summed gain (89.7 bps a day, t 2.31), and w16 gives 44.7 % (38.7 bps, t 2.86). Without w16 the Sharpe is 1.29 against holding's 1.06. ATOM, BCH, DOT and GRT are negative.
- **F3:** The gain sits where the agitation is unsettled ("unknown": the 90-day swing has crossed its median within 20 days). Those coin-days give 52.7 % of the gain at 29.3 bps a day (t 3.08, Sharpe 1.86 against holding's 1.47). Agitated days give 10.4 bps (t 2.41) and calm days 11.9 bps (t 1.34).
- **F4:** In a rising trend the 6-bar unusual move after up bars grows with volume, but it is sure only in one band. Light up bars (volume ratio under 0.7) give −0.38 % (t −2.17, 3242 cases). Ratios of 1.5–2 give +0.33 % (t 1.08), 2–3 give +0.92 % (t 2.43) and above 3 give +1.39 % (t 1.30).
- **F5:** Among heavy up bars (ratio at least 1.5) in a rising trend, the size of the bar decides the follow-through. The bar's return scaled by its 30-day swing, in its largest tercile, is followed by +1.29 % over 6 bars (t 2.98, 516 cases, 350 days). The smallest tercile gives −0.04 % (t −0.14) and the middle +0.24 % (t 0.67).
- **F6:** The same heavy rising up bars carry further when the swing is expanding. With the 5-day swing against the 90-day swing in its top tercile they give +3.00 % (t 2.77, 144 cases, 88 days), against +0.58 % (t 0.82) when it is contracting. Expanding swing adds nothing in choppy (+0.44 %, t 0.52) or falling trends (+0.45 %, t 0.43).
- **F7:** The effect belongs to the one-day horizon and is not stable over time.

## Ideas
- `140-01.b1.d1.e1_wide-heavy-up-bar-carries` (from F5, F4, F7): In a rising market, a 4-hour up bar on heavy volume whose rise is large against the coin's usual 4-hour move over the past 30 days is followed by a further rise over the next 24 hours. The larger that bar's rise against its usual move, the larger the rise that follows.
- `140-01.b1.d1.e2_expanding-swing-heavy-up-bar` (from F6, F3, F1): In a rising market, a heavy-volume 4-hour up bar is followed by a further rise over the next 24 hours. The rise is larger the more the coin's swing over the past 5 days has grown against its swing over the past 90 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
