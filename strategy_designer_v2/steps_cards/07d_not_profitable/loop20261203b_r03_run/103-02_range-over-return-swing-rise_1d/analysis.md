---
line: 7.d confirmed, not profitable
backtest: 103-02_range-over-return-swing-rise_1d
idea tested: 103-02_range-over-return-swing-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5681 USD
---
## Findings
- **F1:** The Calmar failure comes from two windows. On the regime days the book lost 11.5 bps a day in w15 and 23.7 bps a day in w17, where the coins' mean 20-day return was −6.7 %. It earned 37.1 and 53.3 bps a day in w14 and w16. The deepest per-coin falls are all in those windows: XMR w17 −35.3 %, ETH w17 −27.9 %, XRP w15 −22.4 %, XRP w17 −18.8 %.
- **F2:** The book's worst 10 % of regime days came after wider days, with a raw scaled range of 2.30 against 1.55 on the other days. The coin stood further below its 20-day high on those days (−13.2 % against −10.7 %), and the book held a larger position on them (0.49 against 0.39). The coin then fell 9.97 % the next day on average, so the forecast was largest just before the losses.
- **F3:** The range effect lives only while the coin has been rising over the last 20 days. With a positive 20-day return, the drift-adjusted 5-day return rises across the range terciles: +0.23 % for narrow days, +3.96 % for middle days and +4.82 % for wide days (wide minus narrow t 2.32, n 328, every-bar returns). With a negative 20-day return, wide days return −1.89 % against −1.45 % for narrow days (t −0.17, n 176).
- **F4:** Other ways of saying "the coin is not sliding" split the same way. Above the 20-day mean, the wide-minus-narrow t is 2.52 (wide days +5.52 %); below it, the t is 0.14. Within 7 % of the 20-day high, wide days return +6.35 % against +1.94 % for narrow days (t 2.08, n 247). More than 15 % below the high, the mean is −0.54 %. These measures use every bar's overlapping return. On the non-overlapping 5-day grid the split by 20-day return holds in sign (+3.25 % against −1.62 %), but the gradient inside it does not show (t 0.07, n 61). The evidence is therefore thin and needs the check half.
- **F5:** The condition is not an effect of its own. Narrow-range days with a positive 20-day return earn +0.23 % over 5 days against the coin's drift, while wide days earn +4.82 %. It also belongs to the brief's theory: a burst absorbed inside an intact uptrend, against a wide day during a slide, which is a breakdown and not a flush.
- **F6:** Trading only while the condition holds changes the measure that failed. The base chain on regime days has a Calmar of 1.85, a deepest fall of −28.4 % and a Sharpe of 1.14. With a position only while the 20-day return is positive, the Calmar is 9.41, the deepest fall −12.0 % and the Sharpe 2.76. With a position only within 10 % of the 20-day high, the Calmar is 10.06 and the deepest fall −9.2 %.
- **F7:** The effect grows with the horizon. Over 10 days the coin's raw return rises from +1.7 % after narrow days to +10.4 % after wide days (t 3.15, n 488). Over 5 days the drift-adjusted gradient has t 2.40 (n 504). This matters because the idea's 5-day total move (−0.36 %) is below the 0.32 % cost of a trade.

## Ideas
- `103-02.d1_wide-day-in-intact-uptrend` (from F1, F2, F3, F5, F6): In a rising, agitated market, while the coin's close stands above its close of 20 days earlier, the wider a day's high-to-low range is against the standard deviation of its daily returns over the past 20 days, the larger the coin's rise over the next 5 days.
- `103-02.d2_wide-day-near-recent-high` (from F2, F4, F5, F6): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of its daily returns over the past 20 days, and the closer the coin's close stands to its highest close of the past 20 days, the larger the coin's rise over the next 5 days.
- `103-02.d3_wide-day-ten-day-hold` (from F3, F5, F7): In a rising, agitated market, while the coin's close stands above its close of 20 days earlier, the wider a day's high-to-low range is against the standard deviation of its daily returns over the past 20 days, the larger the coin's rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
