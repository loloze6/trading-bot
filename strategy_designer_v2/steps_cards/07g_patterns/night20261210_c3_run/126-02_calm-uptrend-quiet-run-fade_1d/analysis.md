---
line: 7.g patterns
backtest: 126-02_calm-uptrend-quiet-run-fade_1d
idea tested: 126-02_calm-uptrend-quiet-run-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4008 USD
---
## Findings
- **F1:** The fall grows with run length in rising calm, but the grading is too weak to tell from chance. The coin's excess 2-day fall in the short direction, on the 2-day grid (597 cases), rises across run-length bins: run 0 −0.68 % (t −1.61, 247), run 1 −0.19 % (91), run 2 +0.02 % (80), runs 3–4 +0.59 % (86), runs 5–7 +1.22 % (t 1.48, 55), runs of 8 or more +0.68 % (38). The linear slope on run length capped at 20 is +0.136 % per day, t 1.37 (p 0.17), Spearman 0.064.
- **F2:** Depth of thinness grades the fall better than run length does. Take the mean of log(volume / its 20-day mean) over the last 5 days. On the 2-day grid in rising calm, excess falls by quintile run from thinnest to thickest: +1.05 % (t 2.20, 116), +0.64 % (t 1.25), −0.50 %, −0.63 %, −0.77 %. That is close to monotone, with the thickest stretches followed by rises.
- **F3:** The same 5-day thinness grades the 5-day horizon even more widely, though on few cases. The thinnest quintile is followed by an excess 5-day fall of +2.27 % (t 2.13, 45 non-overlapping cases), the thickest by −4.54 % (t −1.55, 45). By run length, the 5-day horizon shows no order: +0.37 %, −1.60 % and +0.25 % for runs 1–2, 3–5 and 6 or more.
- **F4:** The book loses before costs even though the idea's measured move is positive. In rising calm its gross gain is −0.072 % per bar and its net −0.090 %. On held days the coin's next-day move in the short direction averages only +0.027 %. 27 % of the held days fall after the quiet run has already ended (run 0). Held days in runs 3–4 lose −0.69 % per day over 181 days. So the 60-day standardised run-length sizing and the holding put the book on the wrong bars.
- **F5:** The effect is not stable across years, a sign that the quiet-run signal is not a regular feature. On the 2-day grid in rising calm, the excess fall is −4.61 % (t −2.01, 41 cases) in 2017, +1.29 % (t 2.25, 115) in 2019, −0.61 % (t −1.60, 203) in 2020 and +0.94 % (t 2.05, 148) in 2021.
- **F6:** The Monday pattern does not hold up as a finding. The excess fall after Mondays is +1.84 % (t 2.86, 85), but it carries on BTC only +0.33 % (32 cases) and on ETH −0.65 % (28). Among about 15 angles examined, a single t near 2.9 is not a finding.

## Ideas
- `126-02.g1_calm-uptrend-thin-week-depth` (from F2, F1, F4): In a rising, calm market, the lighter a coin's volume has been over its last 5 days against its own 20-day average volume (the mean of the daily ratios on a log scale), the more its price falls over the next 2 days, and the heavier that volume, the more it rises.
- `126-02.g2_thin-week-five-day-fade` (from F3, F2): In a rising, calm market, the lighter a coin's volume has been over its last 5 days against its own 20-day average volume, the more its price falls over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
