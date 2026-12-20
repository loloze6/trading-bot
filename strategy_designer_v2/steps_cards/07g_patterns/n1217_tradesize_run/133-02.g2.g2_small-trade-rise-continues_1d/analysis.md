---
line: 7.g patterns
backtest: 133-02.g2.g2_small-trade-rise-continues_1d
idea tested: 133-02.g2.g2_small-trade-rise-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4110 USD
---
## Findings
- **F1:** Among three-day rises, the forward 10-day excess return grows with the trade-count jump (the 3-day trade count over its 30-day norm), from the lowest quintile to the highest: -3.8 %, -2.7 %, -1.2 %, +10.4 % (t 1.94) and +14.5 % (t 1.98). Each quintile has 51 cases on 31 to 38 days, and the Spearman correlation between the jump and the excess return is 0.198. The ats ratio, the tested idea's grading variable, shows no such gradient (OLS slope -0.002 in step 5).
- **F2:** Rises made on more trades and smaller trades than usual (trade count above its norm, ats below) were followed by +20.9 % excess over 10 days (t 2.57, 58 cases, 30 days). With the top 5 % of cases removed the mean is still +9.7 %, and the hit rate is 0.70 in 2021. These are the brief's "crowd" moves, and they continued instead of being given back.
- **F3:** The gain in F1 and F2 is heavily skewed. The medians of the top two trade-count quintiles are only +0.16 % and +0.24 %, against means of +10 % to +15 %. One coin carries a large share: DOGE's 5 cases average +78 % with a median of +12 %. The pattern is real only as an occasional large continuation, and the noise is large.
- **F4:** Three-day falls on the strongest trade-count jump (top quintile) were followed by a further -8.5 % excess over 10 days (t -2.91, 51 cases, 32 days, median -9.1 %, hit 0.25). This is the mirror of F1, with the median agreeing this time. On falls the gradient is not clean: the second quintile is also -7.4 % (t -2.37).
- **F5:** The tested idea's own cut is flat. The case mean is +0.20 % with t 0.31 over 1034 days, which is 0.010 of a usual move and 0.6 times the 0.34 % trade cost. Rises split by ats quintile give t between -1.2 and +1.6 with no monotone order. Small trade size alone does not separate continuing rises.
- **F6:** The book earned most where the coin rose most. On days after a rising-agitated label it made 21.9 bps against the coin's 52.9 bps, and after rising-unknown 19.5 against 49.7. After rising-calm it lost 4.1 bps against the coin's +9.9 bps, and after choppy-calm it lost 1.1 bps against +5.5. Its 0.67 Sharpe is mostly market exposure: it beats holding's Sharpe by only 0.004.
- **F7:** I looked at about 60 groupings. The weekday pattern (Saturday coin return +72 bps, t 3.4 on coin-days that share dates) and the regime splits do not stand out once that number of looks and the cross-coin overlap are counted. I leave them as observations, not ideas.

## Ideas
- `133-02.g2.g2.g1_trade-count-burst-move-continues` (from F1, F2, F4, F5): A coin's three-day move made while its number of trades over those three days jumps above its own 30-day norm continues in the same direction over the next 10 days: a rise is followed by a further rise and a fall by a further fall, and the larger the jump in trade count, the larger the further move.
- `133-02.g2.g2.g2_crowd-rise-keeps-rising` (from F1, F2, F3): A coin's three-day rise made while its number of trades over those three days jumps above its own 30-day norm and its average trade size drops below its own 30-day norm keeps rising over the next 10 days, and the larger the jump in trade count, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
