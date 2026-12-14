---
line: 7.c no effect
backtest: 062-02_falling-agitated-swing-scaled-close-fade_1d
idea tested: 062-02_falling-agitated-swing-scaled-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3954 USD
---
## Findings
- **F1:** In falling agitated bars (344 with a value), the swing-scaled distance of the close above the day's midpoint does not grade the next day. The top fifth (mean 1.46 usual moves) has a next-day short excess of -0.24 % (t -0.49), and the bottom fifth (-1.17) has -0.93 % (t -1.86). The Spearman correlation of the distance with the next-day short excess is 0.02.
- **F2:** Inside falling agitated markets, coins rose beyond their drift over every horizon tested, which is the opposite of the short bet. Next day: short excess -0.43 % (t -1.96, 363 bars). Over 3 days: -1.29 % (t -2.30, non-overlapping grid). Over 5 days: -2.25 % (t -2.03).
- **F3:** The widest days rose most afterwards, not least. The top fifth of range-over-swing (2.6 usual moves) had a short excess of -1.28 % next day (t -2.93, 69 bars), -2.90 % over 3 days (t -2.76) and -7.33 % over 5 days (t -2.51, 12 cases). The narrowest fifth also rose (-1.53 % next day, t -2.52), so width gives no fade on either end.
- **F4:** The brief's exact case, a high close on a wide day (top third of close location and top third of width, 39 bars), had a next-day short excess of -0.06 % against -0.66 % for low closes on wide days. Over 3 days it was -1.95 %. No give-back shows at any horizon.
- **F5:** Rallies inside the regime kept extending. After the top fifth of 10-day swing-scaled returns, the 5-day short excess was -6.74 % (t -3.56, 16 cases). After a 10-day rise, high closes were followed by -0.48 % next day (t -1.30, 122 bars).
- **F6:** The lack of an effect is not confined to one coin or period. Of the four coins with cases in the top two fifths, only BTC was positive (+0.27 %, t 0.51, 60 bars), and ATOM was -1.76 % (t -2.03). Only 2019 among the years was positive (+1.00 %, t 2.12, 25 bars). 2021, the year with most bars, was -0.80 % (t -1.80, 83 bars).
- **F7:** The tested idea's size is an unusual move of +0.06 % per case (t 0.22, 822 cases). That is 0.013 of a usual move and 0.2 times the 0.31 % cost of a trade, so no change of holding or threshold on this signal could pay.

## Ideas
- No ideas: The theme's effect is not in the data. In falling agitated markets, high closes on wide days were followed by further rises rather than a give-back, at 1, 3 and 5 days (F1–F5), and no coin, year or horizon shows a short-side fade a trader could act on (F6, F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
