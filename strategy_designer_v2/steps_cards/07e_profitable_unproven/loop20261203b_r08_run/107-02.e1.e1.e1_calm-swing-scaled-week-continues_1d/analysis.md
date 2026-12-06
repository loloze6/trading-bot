---
line: 7.e profitable but not proven
backtest: 107-02.e1.e1.e1_calm-swing-scaled-week-continues_1d
idea tested: 107-02.e1.e1.e1_calm-swing-scaled-week-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4107 USD
---
## Findings
- **F1:** On the 388 rising calm days, the book's mean daily gain is 45.6 bps (t 2.07). Of that, 17.0 bps is the market's own rise, as the workflow measures it. The remaining 28.6 bps is timing, and it is not sure (t 1.31). Holding the same coin-days earns 35.7 bps a day.
- **F2:** A few trades carry the profit. The book closed 145 trades summing +860 %, and its top 10 trades sum +911 %, more than the whole. Only 45.5 % of trades win, and the median trade is −0.75 %.
- **F3:** One period carries most of the gain. Window w14 (2020) adds +0.70 in summed daily gain and w11 (2019) adds +0.44, while w18 (2021) loses −0.25. By year, 2020 gives +0.63 against a total of about +0.89.
- **F4:** The gain also sits in a few coins. ETH (+0.69 over 317 days), XRP (+0.64) and XMR (+0.37) earn, while LTC (−0.44) and BCH (−0.37) lose. XRP earns +60 bps a day while holding XRP on the same days loses −11.7 bps.
- **F5:** The largest positions carry the profit. Coin-days held at 1.5 to 2 times the book average +4.4 % a day, with the coin rising 2.8 % a day (29 days). Positions up to 1.0 lose slightly (−0.17 % and −0.11 % a day over 376 days).
- **F6:** Over the full range of the scaled 5-day move, the next 10 days are graded. The rising calm grid cases are split into thirds by the unstandardised 5-day return over the 60-day daily swing. The lowest third (mostly falls) ends −10.7 % against holding and the top third +8.7 % (top minus bottom t 2.66, 43 cases). Over 5 days the same split gives t 1.50 (87 cases).
- **F7:** The share of up days over 20 days, the brief's own measure, grades the next 10 days much more weakly. Top minus bottom third is +5.1 % against −0.8 % (t 0.78, 47 cases). The plain 20-day return also grades weakly (t 1.33).
- **F8:** The tested forecast removes the part of F6 that carries the grading. Step 5's slope on that forecast has t 0.55 on 248 grid cases. The forecast is standardised against the indicator's own past 61 readings and then clipped at 0, which drops every falling week.

## Ideas
- `107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range` (from F6, F8, F1): In a rising, calm market, the larger a coin's move over the last 5 days measured in units of its own usual daily swing over the past two months, the more it rises over the next 10 days. This runs from its weakest weeks, falls included, which are followed by the smallest rise, to its strongest weeks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
