---
line: 7.g patterns
backtest: 060-01.d1.b2_wide-up-day-high-close-fade_1d
idea tested: 060-01.d1.b2_wide-up-day-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2431 USD
---
## Findings
- **F1:** In falling agitated coin-days (363 cases on 1-day horizon), where the close sits in the day's range shows no graded next-day fall: the top quintile (close at 0.92 of the range) is followed by +0.50 % excess (t 1.13) and the middle quintile by −0.10 % (t −0.23), with Spearman −0.037 (p 0.49), so the tested effect is absent before any cost of 0.31 % a trade.
- **F2:** Across the ten features examined (close location, 1-, 3-, 10- and 20-day returns, range against swing, body, volume against its 20-day mean, distance to the 20-day high and low), at 1 and 5 days, 81 of the 100 quintile cells show a positive mean excess return (the coin rising more than its usual drift), the opposite of the short side.
- **F3:** The few negative cells are within noise and fewer than chance would give across 100 cells: 20-day-high distance quintile 2 −0.59 % (t −1.18, 67 cases), volume quintile 4 −0.35 % (t −0.83), and the 5-day reading of range-against-swing quintile 3 −1.62 % (t −0.61, 13 cases).
- **F4:** The cells that do stand out point long, off this research's side: the largest one-day falls (mean −4.9 %) are followed by +1.43 % excess (t 2.74, 73 cases), and the most negative bodies by +1.61 % (t 3.21, 73 cases).
- **F5:** Weekdays give no short edge: no weekday is followed by a mean excess below −0.49 % (Wednesday, t −0.75, 54 cases), and by year the excess is negative only in 2019 (−0.22 %, 93 cases).
- **F6:** The sample is thin: the falling agitated regime covers 364 coin-days on only 4 coins (BTC 169, XMR 80, ZEC 63, ATOM 52), about 10 % of the coin-days. At 5 days there are only 13 to 15 independent cases per quintile.

## Ideas
- No ideas: Across ten features, two horizons, weekdays and years in falling agitated markets, no short-side pattern stands out from noise (the strongest negative cell has t −1.18 among about 100 cells, against a positive excess drift on 81 of them), and the patterns that do stand out (rebounds after sharp down days) are on the long side, outside this research's box.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
