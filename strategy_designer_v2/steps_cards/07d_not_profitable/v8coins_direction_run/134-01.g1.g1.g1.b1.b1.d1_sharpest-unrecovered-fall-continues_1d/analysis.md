---
line: 7.d confirmed, not profitable
backtest: 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d
idea tested: 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6592 USD
---
## Findings
- **F1:** The book fails on its falls, not its gain. On the explore half, its daily returns average +0.086 % (sd 1.37 %, 676 days) against a deepest fall of 12.0 %. That fall lasted 86 days across w9 to w10 while the book held a position on only 15 % of them. The next deepest, 8.4 % over 142 days across w8 to w9, came while the coins fell (summed coin return -33 %). So the losses come from individual short trades that went wrong, not from the market's direction (yearly +10.5 % against Calmar 0.24 in step 6).
- **F2:** The idea's move is carried only by the cases where the coin did not bounce at all. I rebuilt 26 non-overlapping signal cases in falling calm; this is fewer than step 5's 146, so the counts are small. When the close two days after the fall sat at or below the fall day's close, the 10-day unusual short move was +11.6 % (t 3.72, 15 cases), with 13 % losers and a worst total of -5.5 %. When it had already bounced above the fall day's close, the move was +0.7 % (t 0.37, 11 cases), with 55 % losers, a worst total of -13.9 % and a worst adverse path of -15.9 %.
- **F3:** The bounced cases make the book's falls. A half-size chain of the no-bounce cases ends at ×2.02 with a deepest fall of 2.8 %. The bounced cases end at ×0.95 with a 12.4 % fall. Six of the book's eight worst trades entered with the close two days later above the fall day's close (slide +0.67 to +0.94 usual moves; losses of -3.7 % to -6.1 %).
- **F4:** The no-bounce condition is not an effect of its own. A two-day slide at or below zero with no sharp fall before it, in the same regime, earned +2.8 % (t 2.24, 109 cases). With the sharp fall it earned +11.6 %, so the condition only sharpens the idea. This is the brief's own theory: the failed bounce shows the seller is still working.
- **F5:** The size the book uses, the fall day's depth, does not grade the move: by tercile of fall depth the move is +10.4 %, +3.0 % and +7.1 %. The slip after the fall does grade it, deeper slip giving a larger fall: slope -0.043 per usual move (t -2.59). By slip tercile the move is +12.8 % (deepest), +8.8 % and -0.4 % (shallowest).
- **F6:** How far the coin had already fallen over the 10 days before also grades the move. Signal cases whose 10-day return was at least one usual 10-day move down earned +10.9 % (t 3.44, 15 cases); the others earned +1.6 % (t 0.73, 11 cases). The slope is -0.089 (t -2.77). That prior fall alone, without the signal, earned +2.7 % (t 1.32, 50 cases), so it is not an effect of its own. Trades in the third of entries that had fallen most over the prior 10 days averaged +7.1 % net, against +0.5 % for the third that had fallen least.

## Ideas
- `134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip` (from F1, F2, F3, F4, F5): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move and that the coin has not recovered two days later, the further the coin's close two days after the fall sits below the fall day's own close (in usual daily moves), the larger the coin's fall over the next ten days.
- `134-01.g1.g1.g1.b1.b1.d1.d2_unrecovered-fall-after-slide` (from F1, F3, F6): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move and that the coin has not recovered two days later, the further the coin's 10-day return sits below zero (in its usual 10-day moves), the larger the coin's fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
