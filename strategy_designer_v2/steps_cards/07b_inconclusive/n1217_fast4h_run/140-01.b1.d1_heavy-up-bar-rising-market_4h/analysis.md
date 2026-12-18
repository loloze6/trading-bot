---
line: 7.b inconclusive
backtest: 140-01.b1.d1_heavy-up-bar-rising-market_4h
idea tested: 140-01.b1.d1_heavy-up-bar-rising-market
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6213 USD
---
## Findings
- **F1:** The effect shows only in a rising market. There, heavy up bars are followed over 6 bars by an unusual move of +0.62 % (t 1.68, 1592 cases, 898 days, strength 0.064); in choppy markets it is +0.03 % (t 0.12) and in falling markets +0.02 % (t 0.10), so the tested idea sits where the effect lives but stays short of the bar on the explore half.
- **F2:** The volume grading is weak and does not rise steadily. Across rising-market volume-ratio quintiles the unusual 6-bar move runs +0.12 %, +0.09 %, +0.95 % (t 2.02), +0.65 %, +1.28 % (t 0.89), and the Spearman correlation of the volume ratio with the move is only 0.03.
- **F3:** A few heavy-tailed outcomes carry the mean, not a steady drift. In the top quintile of the up bar's size against recent bars, the rising-market mean is +2.23 % but the median is only +0.43 %, with 52 % of cases positive. Within it, DOGE's 14 cases average +25.5 % while ADA (-0.35 %) and ATOM (-0.60 %) are negative.
- **F4:** The effect is mixed across coins. On 461 cases, BTC shows +0.33 % with t 1.95, and LTC shows +0.70 % (t 1.30) on 280 cases. ATOM (-0.04 %), BCH (-0.25 %), DOT (-0.91 %) and GRT (-5.06 %, 6 cases) are negative, so the coins with short histories add noise rather than evidence.
- **F5:** The effect is mixed across periods. Within the rising market, 2017 gives +1.62 % (t 2.46) and 2018 -1.02 % (61 cases), and 2016, 2019 and 2020 give between +0.05 % and +0.48 % with t under 1.3. The verdict's own check half reads -0.03 % against +0.40 % on every window, so the sign is too unstable for 12 coins to settle.
- **F6:** Coins of the data available were never tested. ETH, XMR, LINK, TRX, UNI, SOL, AVAX, NEAR, SUI, TAO and ONDO have 4h bars in the folds and were not in this test, so the tested idea can be run on more independent cases. Its result points the predicted way (+0.40 %, t 2.10) but failed the direction check.

## Ideas
- `140-01.b1.d1.b1_heavy-up-bar-more-coins` (from F1, F4, F5, F6): In a rising market, a rising 4-hour bar traded on volume heavy against the coin's average 4-hour volume of the past 5 days is followed by a further rise over the next 24 hours. The heavier its volume against that average, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
