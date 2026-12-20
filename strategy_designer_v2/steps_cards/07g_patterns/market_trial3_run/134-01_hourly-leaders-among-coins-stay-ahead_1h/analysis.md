---
line: 7.g patterns
backtest: 134-01_hourly-leaders-among-coins-stay-ahead_1h
idea tested: 134-01_hourly-leaders-among-coins-stay-ahead
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6054 USD
---
## Findings
- **F1:** Over the next 6 hours, a coin's last-hour move against the market reverses, and the reversal grows with the size of that hour's move. On 44,328 grid cases, sorted into deciles of the last-hour relative move scaled by its 7-day hourly swing, the move against the market over the next 6 hours falls step by step from +19.3 bps (t 6.36) after the largest lag to −14.4 bps (t −3.61) after the largest lead.
- **F2:** The last-hour reversal is broad across market types and periods. In the two extreme deciles, the contrarian 6-hour relative move is positive in every trend (choppy +14.4 bps t 3.44, falling +13.4 t 4.74, rising +18.3 t 4.14) and in both agitation states (agitated +19.1 t 4.28, calm +9.6 t 3.28), and in 17 of 18 explore windows (w18 is the exception at −2.7 bps).
- **F3:** After the largest one-hour lag (bottom decile), the coin itself rises, not only against the market. Its own 6-hour return beats its average by +20.5 bps (t 3.29, 4,433 cases), and the relative move keeps building to +26.1 bps by 24 hours. After the largest one-hour lead, the coin's own move is only −4.1 bps (t −0.55).
- **F4:** Even in the extreme bottom decile, the 6-hour move (+19 to +20 bps) is smaller than one trade's cost of 0.28 %. Only a stronger situation or a longer horizon can make this pattern pay.
- **F5:** The tested idea's 24-hour average place is only weakly graded over all markets. Over the next 6 hours, the top quintile of the 24-hour mean rank gains +7.3 bps against the market (t 2.75), but the bottom quintile shows −0.8 bps (t −0.43) and the second quintile −5.1 bps (t −2.91), so the gain is not monotonic.
- **F6:** The 24-hour relative-strength effect lives in rising markets. In the rising trend, the 6-hour relative move goes from −8.6 bps in the weakest 24-hour relative-strength quintile to +15.5 bps in the strongest, with a correlation of +0.072 on 19,444 cases. In falling and choppy markets the sign is reversed (falling: +3.6 bps at the bottom to −8.7 bps at the top; correlations −0.022 and −0.025).
- **F7:** The book never traded, because its band was out of reach. On grid bars the 24-hour mean place stayed between 0.23 and 0.80, so the band at 0.2 or 0.8 was almost never met. The backtest made 0.000124 trades a day and was in a position on 0 % of days, giving only 1 to 2 cases.

## Ideas
- `134-01.g1_rising-market-daily-leaders-continue` (from F6, F5, F7): In a rising market, a coin whose move against the other coins over the last 24 hours (scaled by its usual relative swing) is strong keeps beating the market over the next 6 hours. A coin whose 24-hour move is weak keeps lagging it. The larger the 24-hour lead or lag, the larger the further lead or lag.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-01.g2_sharp-lagging-hour-rebounds` (from F1, F2, F3, F4): A coin that falls sharply against the other coins in one hour (its last-hour move minus the market's, scaled by its usual hourly relative swing) rises over the next 24 hours. The sharper that one-hour fall against the market, the larger the rise.
- `134-01.g3_one-hour-relative-reversal` (from F1, F2): A coin's last-hour move against the other coins (scaled by its usual hourly relative swing) is followed by the opposite move against the market over the next 6 hours. The larger that hour's lead or lag, the larger the reversal.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
