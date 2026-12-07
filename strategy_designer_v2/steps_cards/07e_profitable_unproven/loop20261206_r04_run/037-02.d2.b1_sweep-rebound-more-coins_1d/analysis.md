---
line: 7.e profitable but not proven
backtest: 037-02.d2.b1_sweep-rebound-more-coins_1d
idea tested: 037-02.d2.b1_sweep-rebound-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3825 USD
---
## Findings
- **F1:** The book's whole gain comes from the signal day's one-day hold: in the regime, positions exist only on days with a forecast above 0 (226 coin-days, summed gain 0.966, next-day mean return +1.00 %, t 3.59), while the days after a signal carry no position and no gain, so the gain is not a trend ride.
- **F2:** The market's own rise explains little of the book: the position times the coin's all-window mean daily return sums to 0.167 of the 0.966 gain, about 17 %; the rest is timing. All four coins with regime days add to it (BTC 0.246, LTC 0.361, XRP 0.227, ZEC 0.133).
- **F3:** The gain is concentrated in a few days and two years: the top 10 of 192 days in a position carry 0.546 of 0.961, about 57 %. 2020 and 2021 carry 0.83, with window w17 alone at 0.467. Only 60 % of the days in a position are positive.
- **F4:** On down days in the regime, the next-day rise grows with the size of the fall. The two largest-fall quartiles (mean falls -6.1 % and -3.0 %) are followed by excess returns of +1.17 % (t 2.27, 57 cases) and +1.49 % (t 2.83, 56 cases). The two smallest quartiles give -0.13 % and +0.51 %, and the Spearman correlation of fall with the next-day excess is -0.13.
- **F5:** The tested idea's own ingredient, the range beyond the closing loss, does not grade the rebound. Its Spearman with the next-day excess is -0.003, and its quartiles are not monotone (+1.30 %, +0.31 %, -0.12 %, +1.54 %). This is why the idea read inconclusive: the main measure was +0.46 % with t 1.48, and on the explored half +0.73 % with t 1.75 over 128 days.
- **F6:** The day's range measured against the coin's own past 20-day mean range, the brief's own comparison that the plan did not test, picks out the strongest rebound. Down days in its widest quartile (range 1.38 times the recent mean) are followed by +1.86 % excess (t 3.27, 52 cases), against +0.58 % to +1.06 % in the three other quartiles. Those moves are several times the 0.29 % cost of a trade.

## Ideas
- `037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound` (from F1, F4, F5, F6): In a falling, agitated market, the larger a coin's one-day fall and the wider that day's high-to-low range against the coin's own daily ranges of the past 20 days, taken together, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
