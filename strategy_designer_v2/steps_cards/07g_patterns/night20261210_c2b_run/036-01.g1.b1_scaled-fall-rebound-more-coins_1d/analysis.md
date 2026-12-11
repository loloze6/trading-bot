---
line: 7.g patterns
backtest: 036-01.g1.b1_scaled-fall-rebound-more-coins_1d
idea tested: 036-01.g1.b1_scaled-fall-rebound-more-coins
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5618 USD
---
## Findings
- **F1:** Inside falling agitated markets the explore half has only 111 non-overlapping 3-day grid cases. Their mean excess 3-day return is +1.31 % (t 1.91), so the regime alone carries most of the measured move. The day's scaled return does not grade the following 3 days on this grid (Spearman rho +0.033, p 0.73; lowest quintile +2.2 %, highest +0.9 %).
- **F2:** On that grid, down days and up days show the same two-step path. Down days (n 47) give +0.23 % on day 1 and +1.74 % on days 2-3. Up days (n 64) give +0.18 % on day 1 and +2.36 % on days 2-3. The "rise keeps building" shape is therefore the regime's drift, not something that follows falls in particular.
- **F3:** The book's trades rise with the entry forecast up to the third quartile. Net per trade is +0.45 %, +1.52 %, +3.39 % and +1.89 % across the quartiles (49 trades each, 196 trades, 62 % winners). This is the tested idea's own grading, already confirmed by step 5 (slope t 2.32).
- **F4:** Trades held more than 8 days lose -1.98 % net (28 trades), while trades of up to 8 days earn +2.28 % to +3.04 % (167 trades). Long holds are the repeated signals of a slide that keeps going. With 28 trades and no t-statistic, this cannot be told apart from chance.
- **F5:** No other angle stands out beyond chance after about 40 groupings, all on 47 to 111 cases. These were:

## Ideas
- No ideas: In falling agitated markets the explore half shows no pattern beyond the tested idea that stands out from chance. The only gradings seen are the idea's own forecast grading (F3) or effects too thin to count among the ~40 angles looked at (F4, F5), and the regime's drift accounts for the multi-day rise (F1, F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
