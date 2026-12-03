---
line: 7.e profitable but not proven
backtest: 087-01.b1_scaled-burst-continues-more-coins_1d
idea tested: 087-01.b1_scaled-burst-continues-more-coins
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5912 USD
---
## Findings
- **F1:** The book's gain comes from one period: on the regime's coin-days, window w16 sums +1.053 in book returns against a total of +0.904, while w14 (-0.019), w15 (+0.003) and w17 (-0.133) earn nothing or lose; by year that is 2021 at +0.920 against 2020 at -0.016, and the coins rose 132 bps a day in w16.
- **F2:** A few days carry the gain: the top 5 of 585 regime coin-days hold 88 % of the book's total and the top 10 hold 135 %; the book's mean is 15.45 bps a day with t 1.64.
- **F3:** About a third of the book's mean is the market's own rise and the rest is timing: the market part is 4.77 bps and timing is 10.68 bps a day. On held days the coin rose 58.69 bps against 8.02 bps on flat regime days (Welch t 0.86, 264 and 321 days).
- **F4:** All the trade profit comes from positions held longer than the plan's 3-day horizon: 92 trades held up to 3.5 days net +0.004 % on average, while 32 trades held 3.5 to 6.5 days net +9.7 %, 22 trades held 6.5 to 12 days net +17.6 %, and 2 longer trades net +65 %.
- **F5:** One coin carries half the trade profit: XRP's 27 trades net +15.7 % on average, summing 424 of the 830 total, against +3.3 % for ETH and +3.4 % for XMR. XRP's regime days give the book 36 bps a day while the coin rose only 5.8 bps.
- **F6:** The idea's effect shows best at 5 days, not 3: on the non-overlapping regime grid, cases with a positive forecast then rose 5.46 % against -1.25 % with no forecast (Welch t 2.19, 52 vs 39 cases). At 3 days it was 2.86 % against 0.23 % (t 1.47, 87 vs 66), and at 10 days 10.95 % against -0.51 % (t 1.56, 25 vs 21).
- **F7:** At 5 days the rise is graded by the swing-scaled 3-day return: the top quintile then rose 9.61 % against -2.91 % in the bottom quintile (Spearman 0.24, p 0.02, 91 cases). At 3 days the grading is weak (Spearman 0.10, p 0.21, 153 cases).
- **F8:** Nearness to the 20-day high also grades the next moves in this regime: the top quintile rose 11.76 % over 5 days and 28.3 % over 10 days, against -4.64 % and -8.60 % in the second quintile (Spearman 0.26, p 0.014; 0.35, p 0.016). This repeats the held idea 034-01 (rising, nearness to high), so it is not a discovery.

## Ideas
- `087-01.b1.e1_scaled-burst-five-day-continuation` (from F4, F6, F7): In a rising, agitated market, a coin whose 3-day return is large against its usual daily swing (the standard deviation of its daily returns over the last 30 days) keeps rising over the next 5 days, and the larger that swing-scaled rise, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
