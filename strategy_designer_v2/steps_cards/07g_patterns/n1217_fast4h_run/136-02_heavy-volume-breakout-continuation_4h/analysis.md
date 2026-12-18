---
line: 7.g patterns
backtest: 136-02_heavy-volume-breakout-continuation_4h
idea tested: 136-02_heavy-volume-breakout-continuation
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6213 USD
---
## Findings
- **F1:** The move after a close above the prior 24 hours' high rises step by step with the bar's volume against its prior 30-bar mean. Over the next 3 bars, the excess return by volume octile runs -0.29 % (t -1.9, 873 cases), -0.04 %, -0.29 %, +0.02 %, +0.17 %, +0.42 % (t 2.1), +1.02 % (t 3.8, 518 days) and +1.42 % (t 2.4). The top three octiles move 1.4 to 4.6 times the 0.31 % cost of a trade, against 1.2 times for the tested book's average case.
- **F2:** Breakouts on light volume fall back, which the long-only book never bets on. On the 3-bar grid the lightest sextile (ratio under 0.67) gives -0.40 % (t -2.3, 433 cases, 323 days). All light breakouts (ratio ≤ 1) closing at 00:00–04:00, 16:00–20:00 and 20:00–24:00 UTC give -0.65 % (t -3.2, 410 cases), -0.50 % (t -2.1, 314) and -1.00 % (t -3.7, 393).
- **F3:** Among heavy-volume breakouts, the further the close sits below the bar's own high, the larger the 3-bar excess return. By quartile of close-in-range, from lowest to highest, it falls 0.95 % (t 2.2), 0.72 % (t 3.4), 0.49 % (t 2.8), 0.09 % (t 0.5), 1,126 cases each. The non-overlapping grid of round 1 repeats the order: 0.99 %, 0.76 %, 0.56 %, 0.02 %.
- **F4:** The heavy-volume breakout's follow-through depends on the trend regime. It is +0.87 % (t 2.7, 1,817 cases) in rising markets, +0.36 % (t 1.7) in falling ones and +0.02 % (t 0.1, 1,126 cases) in choppy ones. The book likewise earns 12–14 bps a day after rising days against -0.9 bps after choppy calm days. The rising long cell already holds several heavy-volume continuation books (122-01, 127-01, 127-03).
- **F5:** The heavy-volume effect is not even across the day. Heavy breakouts closing at 04:00 UTC lose -0.19 % (t -0.7, 772 cases), and the lightest tercile of them -0.82 % (t -2.4). Bars at 08:00–16:00 UTC gain +1.01 % (t 3.8) and +1.14 % (t 3.1). Hour is one angle among many, so I take this as context, not as a basis for an idea.

## Ideas
- `136-02.g1_light-volume-breakout-fades` (from F2, F1): After a 4-hour bar closes above the highest high of the prior 24 hours on volume below the coin's average 4-hour volume of the past 5 days, the price falls over the next 12 hours, more the lighter that volume is against usual.
- `136-02.g2_heavy-breakout-wick-continuation` (from F3, F1): After a 4-hour bar closes above the highest high of the prior 24 hours on volume above the coin's average 4-hour volume of the past 5 days, the price rises over the next 12 hours, more the further below the bar's own high it closed.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
