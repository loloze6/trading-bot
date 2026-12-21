---
line: 7.g patterns
backtest: 134-01.g1.b1_calm-failed-rebound-more-coins_1d
idea tested: 134-01.g1.b1_calm-failed-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4740 USD
---
## Findings
- **F1:** In calm markets the cases after a sharp one-day fall are graded by the two-day recovery: across 47 grid cases, the 10-day excess return (raw, a rise is positive) rises with the recovery in usual daily moves (slope +0.0284, t 2.71). The 31 cases that recovered less than one usual move fell -7.39 % against the coin's normal drift (21 days, day-summed t -2.60). The 16 cases that rebounded one usual move or more ended +0.94 % (t 0.29).
- **F2:** The decline also follows mild rebounds, which the tested config's clip at the fall close shut out. In calm markets, excess 10-day returns by recovery bin were:
- **F3:** Split by trend instead (agitation pooled), the failed rebound falls in falling markets and not in rising ones:
- **F4:** The calm failed-rebound decline appears in both halves of the explore period: -10.0 % mean excess over 10 days in w1–w9 (13 cases) and -5.5 % in w10–w18 (18 cases). Rebounds of one usual move or more stayed near zero in both halves (-0.6 %, n 5; +1.7 %, n 11).
- **F5:** Calm bars as a whole carry a decline in this sample, so the brief's "no decline without a sharp fall" fails here. Calm bars with an ordinary day (z between -1 and 1) show -3.24 % excess over 10 days (159 cases, t -3.14). Calm two-day slides with no sharp fall show -3.08 % (159 cases, t -3.06). The failed rebound after a sharp fall (-7.39 %) is roughly twice that baseline, but I did not test the difference.
- **F6:** The depth of the fall day itself does not grade the later move. Among calm failed rebounds, the slope of 10-day excess on the fall's size in usual moves is +0.042 (t 1.04, n 31).
- **F7:** Saturday stands out across all bars:
- **F8:** The book's gain rests on a handful of days. The 5 best days carry 91 % of the summed mean daily return over 2,172 days, and the 5 worst days sum to -19.9 %. A few clustered losses therefore set the fall in Calmar's chain, consistent with its 0.07.

## Ideas
- `134-01.g1.b1.g1_falling-calm-weak-rebound-slide` (from F1, F2, F3, F4): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the lower the coin's close two days later sits against the fall day's close (measured in usual daily moves, from a firm rebound down to a further slide), the larger the coin's fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
