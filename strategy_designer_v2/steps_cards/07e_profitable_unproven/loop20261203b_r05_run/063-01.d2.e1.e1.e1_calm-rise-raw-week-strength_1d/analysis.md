---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength_1d
idea tested: 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4038 USD
---
## Findings
- **F1:** Half of the book's gain on its rising-calm coin-days is the market's own rise: of 34.2 bps a coin-day (956 coin-days, t 2.75), 17.5 bps is the position times the coin's mean daily return, and the timing part, 16.8 bps, cannot be told from 0 (t 1.35).
- **F2:** The gain rests on a few coin-days and a few periods: the top 10 coin-days sum to 2.12 of the 3.27 total and the top 30 to 4.05, more than the total. By window, w14 (1.34), w11 (0.84) and w15 (0.83) carry most of it, while w18 loses 0.16. By year, 2020 alone gives 2.09 and 2021 gives -0.04.
- **F3:** Coins differ widely in timing: XRP (+37.5 bps a day, its 3 top-15 days in w15 summing 0.86) and ZEC (+69.5 bps on only 57 coin-days) give the most, BTC gives +13.7 bps and XMR -4.4 bps.
- **F4:** The book earns almost only in its largest positions: in the top third by position the gain is 121.9 bps a day (coin +85.8 bps, mean 5-day scaled rise 1.35 swings), against 12.8 bps in the middle third and 1.7 bps in the smallest (coin -8.3 bps).
- **F5:** The effect is clearer at a longer horizon than the plan's 5 days. On the non-overlapping grid in rising calm, with the cases of one day taken together, the 5-day scaled rise against the next 10 days' excess return has a slope t of 1.98 (73 cases, 42 days), and 2.18 on rising weeks only (39 cases). At the plan's 5 days the same t is 1.65 (149 cases, 85 days).
- **F6:** At the 10-day horizon the top third of 5-day scaled rises leads the next 10 days' excess return in ETH (+4.9 % against -3.7 % for the bottom third), XMR (+2.9 % against -7.3 %) and 2020 (+9.5 % against +0.4 %). XRP's top third (+61 %) is a single episode.
- **F7:** A 10-day lookback also predicts the next 5 days: the scaled 10-day rise has a slope t of 2.02 (149 cases, 85 days), and 2.04 on rising stretches (99 cases). The 1-day move of the brief does not predict the next 3 days (t -1.50).
- **F8:** The very strongest weeks are followed by the largest next-day rises: after a 5-day scaled rise above about 2 swings the coin's next-day mean is +228 bps (61 coin-days, overlapping, information only), against +40 bps after weeks that fell. In between the pattern is uneven (-31 bps for small rises, +62 bps for rises of about 0.5 to 1 swing).

## Ideas
- `063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation` (from F5, F6, F4): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swings, the larger its rise over the next 10 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues` (from F7, F4): In a rising, calm market, the larger a coin's rise over the last 10 days measured in its usual 10-day swings, the larger its rise over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
