---
line: 7.g patterns
backtest: 133-01.c1_lag-rebounds-next-day_1d
idea tested: 133-01.c1_lag-rebounds-next-day
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4340 USD
---
## Findings
- **F1:** The tested lag rebound is far too small to trade: per case the unusual move is +0.08 % (t 0.87 over 3270 days), only 0.017 of a usual 5.50 % daily move; the total move is +0.21 %, against a trade cost of 0.34 %. The book's Sharpe of 0.42 trails holding by 0.36.
- **F2:** The rebound comes from the market's shared fall, not from the coin's own gap, which is the reverse of the brief. Next-day excess return on the standardised market fall gives 79.7 bp per standard deviation (day-clustered t 2.33, 7760 coin-days on 1813 days). With the coin's own fall added beside it, the market keeps 74.3 bp (t 1.21) and the coin's own fall adds 6.8 bp (t 0.14).
- **F3:** The gap does not reverse on its own side; its size simply comes before a rise either way. On the absolute standardised gap the slope is 35.0 bp (t 1.69). Split, a lag gives +39.6 bp (t 1.84) and a lead gives +33.3 bp (t 1.47), where reversal would have made the lead's slope negative.
- **F4:** The market-fall rebound is positive in 5 of 6 years, at 28.7 to 116.9 bp per standard deviation; 2016 is the exception at −30.5 bp. Only 2020 clears t 2 on its own (t 2.11, about 302 days per year).
- **F5:** The market-fall rebound is largest in falling agitated markets, 226.5 bp per standard deviation (t 2.76, 186 days), and in choppy markets of unsettled agitation, 202.6 bp (t 3.01, 448 days). It is near zero in rising agitated markets (1.4 bp, t 0.03).
- **F6:** Over the deciles of the market's day, the falls pay: the deepest decile is followed by +1.33 % excess (t 2.33 over 777 coin-days), but only t 1.33 with each day's coins taken together. The lag measured by itself shows no clean grading across deciles: +0.49 % in the deepest lag decile against +0.64 % in the largest-lead decile. No other angle stood out beyond chance: weekday, the coin's own volatility, relative volume, the size of the market's move, 3- and 10-day gaps, or coin by coin.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c1.g1_market-wide-fall-rebounds-next-day` (from F2, F3, F4, F5, F6): When the crypto market's average one-day move is a fall, a coin rises over the next day, and the larger the market's fall against its own usual daily swing over the past two months, the larger the coin's rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
