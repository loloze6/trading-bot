---
line: 7.c no effect
backtest: 108-01_chop-twenty-day-gain-continues_1d
idea tested: 108-01_chop-twenty-day-gain-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4013 USD
---
## Findings
- **F1:** Inside choppy agitated markets the grading the idea claims is absent. On the 5-day grid (115 in-regime cases on the explore half), the slope of drift-removed 5-day return on the 20-day gain has a t of 1.17. Pooled over the five grid offsets, the 20-day gain quintiles return -0.7 %, -1.9 %, +3.3 %, +7.1 % and +2.7 % beyond drift. The strongest fifth, with an average 20-day gain of +56 %, does worse than the moderate fourth fifth (+14 %). The full test agrees: slope t 0.92, unusual move per signal -0.26 % with t -0.27 over 136 days.
- **F2:** What does show is a split by sign rather than a grade. Cases with a positive 20-day gain beat drift by +5.2 % over 5 days, against -2.4 % for cases with a non-positive gain (59 positive cases, day-pooled t 2.13). The t stays between 1.91 and 2.33 on every one of the five grid offsets. It also holds on every coin (ETH +5.2 %, LTC +5.8 %, XMR +1.8 %, XRP +10.3 %, ZEC +3.4 %) and in every year (2017 +9.8 %, 2019 +2.8 %, 2020 +2.9 %, 2021 +6.0 %).
- **F3:** Strength over a longer past is better graded than over 20 days. Pooled 40-day gain quintiles return -0.3 %, -1.2 %, +0.4 %, +4.3 % and +4.9 % beyond drift over 5 days, rising up to the strongest fifth (average 40-day gain +75 %). The 20-day gain's top fifth instead falls back (F1).
- **F4:** Among coins with a positive 20-day gain, those that slipped over the last 5 days rise more over the next 5 days: +7.1 % beyond drift (92 cases, average 20-day gain +17 %). Those still rising over the last 5 days gain +3.8 % (189 cases, average 20-day gain +34 %). The 5-day gain alone is flat: its quintiles return +0.4 % to +3.9 % with no order.
- **F5:** Being near the top of the month's range is also hump-shaped, not graded. The 30-day range position quintiles return -0.1 %, -4.3 %, +3.7 %, +7.4 % and -0.4 % beyond drift. Closes at the very top (0.91 of the range) earn nothing.
- **F6:** The regime itself carried most of the gain. All in-regime cases beat each coin's all-window drift by +2.1 % per 5 days. The book's Sharpe of 0.90 trails holding by 0.23. The total move per signal (+0.77 %) is 2.6 times the 0.30 % trade cost, but the unusual move (-0.26 %) is below zero. The strength signal adds nothing beyond being in the regime.
- **F7:** The horizon matters. The positive-gain excess is +0.7 % at 1 day (t 1.59), +2.4 % at 3 days (t 1.92), +5.2 % at 5 days (t 2.13) and +6.2 % at 10 days (t 1.78). The slope on the 20-day gain is strongest at 10 days (correlation 0.18, t 1.35) and turns negative at 20 days (t -0.67).

## Ideas
- `108-01.c1_chop-forty-day-strength-carries` (from F3, F1, F2): In a choppy, agitated market, a coin with a larger 40-day gain keeps rising over the next 5 days, and the larger that gain, the larger the rise.
- `108-01.c2_chop-strength-pullback-rebounds` (from F4, F5, F2): In a choppy, agitated market, a coin with a 20-day gain that has fallen back over the last 5 days rises over the next 5 days, and the larger its 5-day fall within that gain, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
