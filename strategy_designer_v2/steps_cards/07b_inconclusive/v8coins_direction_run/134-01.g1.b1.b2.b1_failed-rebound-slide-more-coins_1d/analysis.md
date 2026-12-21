---
line: 7.b inconclusive
backtest: 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins_1d
idea tested: 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3971 USD
---
## Findings
- **F1:** Step 5's result points the way the idea predicts but falls just short of the bar: after the short bets, the mean signed excess 20-day return is +5.28 % with t 1.94 (101 cases on 54 days, 2 needed). The supporting check passes: the larger-short half beats the smaller-short half by +6.1 %.
- **F2:** In the falling calm regime, the effect sits in the cases where the coin closed two days later below the fall day's close. Those 17 cases (12 days) give a signed excess 20-day return of +18.2 % (t 3.28), and the same cases give +10.9 % at 10 days (t 3.18). The 15 cases that had recovered give +2.6 % (t 0.76).
- **F3:** The effect is graded by recovery, as the idea says, over falling calm sharp falls at 20 days:
- **F4:** The book's sizing dilutes the signal. Weak rebounds of 0 to 1 usual move are still shorted (mean forecast -2.1, allocation -0.26). Firm rebounds carry a mean allocation of -0.26 left over from earlier bets, although neither group shows an effect (t 0.58 and 0.56).
- **F5:** The evidence is thin because few coin-days qualify. In the explore half, only 32 falling calm sharp-fall cases on 22 days carry a 20-day return, nearly all on LTC and XMR. LTC gives +22.8 % (t 4.48, 7 cases) and XMR +14.3 % (t 2.00, 10 cases), both for recoveries under one usual move. By year, 2018 gives +22.3 % (t 3.22) and 2019 +10.6 % (t 2.20).
- **F6:** The backtest ran on the brief's 12 coins, and only 7 of them have records. BTC, ETH, ZEC, LINK, UNI, AAVE, SOL, INJ, SUI, TAO and ONDO are in the data and named in the tested idea, but were not tested. The idea's per-case size is +5.28 %, 17 times the 0.31 % cost of a trade, so the problem is too few cases, not too small a move.

## Ideas
- `134-01.g1.b1.b2.b1.b1_failed-rebound-all-coins` (from F1, F2, F3, F5, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the less the coin has recovered two days later (its close then against the fall day's close, in usual daily moves, from a strong rebound down to a further slide), the larger its fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
