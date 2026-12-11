---
line: 7.g patterns
backtest: 071-01.b1_post-plunge-up-day-next-fade_1d
idea tested: 071-01.b1_post-plunge-up-day-next-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3632 USD
---
## Findings
- **F1:** In falling agitated markets the next day rose more than usual rather than falling. Over 267 coin-days the mean next-day return beat the coin's average by +0.40 % (t 1.64). The excess was positive on all three coins (BTC +0.25 % on 168 days, XMR +0.86 % on 36, ZEC +0.53 % on 63) and in three of four years (2019 the exception at -0.39 %), so a short side here starts against the drift.
- **F2:** The brief's graded fade is absent. Up days split into fifths by their swing-scaled size (z1) were followed by next-day excess returns of -0.32 %, +0.09 %, +0.01 %, +0.84 % and -0.20 %, with no steady order. Over all falling agitated days the Spearman correlation of the day's scaled move with the next day was -0.04 (p 0.55, 254 days).
- **F3:** The tested idea's own driver, the prior 5-day return, predicts no next-day fall. Its correlation with the next day's excess was +0.05 (p 0.38) for the 5 days ending the day before and +0.06 (p 0.31) for the 5 days to the day. In the calm falling half the same correlations were +0.03 and +0.02 (p above 0.5), so neither half shows the effect.
- **F4:** The book's shorts landed on the market's weaker days but still did not pay. Next-day excess was -0.39 % on days held short against +0.61 % on days flat, yet the mean position gain on the 56 days in a position was only +0.04 % before costs. Step 6 measured a cost of 0.31 % per trade.
- **F5:** The only patterns that stood out point long, not short. The longer a coin had been in falling agitated, the more it rose: next-day excess was -0.02 % in the first 10 days against +1.95 % on days 40 to 80 (33 days), and Spearman with the next 2 days was 0.18 (p 0.035, 132 cases). An opening gap up was followed by a larger 2-day rise (Spearman 0.26, p 0.003, top third +2.6 % against bottom third -0.9 %, 131 cases).
- **F6:** I looked at about 45 angles: 11 bar features at 1, 2, 3 and 5 days, weekday, year, the age of the regime and the book's positions. None reached a level that stands out from that many looks; the gap's p of 0.003 is above a Bonferroni level near 0.001, and weekday and year splits showed only isolated cells (Tuesday t 2.19).

## Ideas
- No ideas: Nothing in falling agitated markets favours a short: the next day's drift is up (F1), neither the up day's size nor the prior drop grades a fall (F2, F3), and the only patterns that stand out are long-side continuation that also fails the many-looks bar (F5, F6), so the brief's effect is not in this data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
