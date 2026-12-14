---
line: 7.c no effect
backtest: 122-01.c1_calm-falling-weakness-continues_1d
idea tested: 122-01.c1_calm-falling-weakness-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6038 USD
---
## Findings
- **F1:** The tested idea shows no effect: step 5 found a weighted excess short gain of -2.11 % over 20 days (t -0.58, 203 cases on 71 days), with a leave-one-window-out minimum of -3.52 %, and the size step found an unusual move of -0.64 % per case (t -0.34, 343 cases, 228 days). That is a strength of -0.016, against a trade cost of 0.26 %.
- **F2:** In falling calm, the 20-day drop does not grade what follows on the explore half. The coins fell more than their drift whatever the drop: quartile excess returns over 20 days were -11.7 %, -8.1 % and -9.7 % for the three falling quartiles, and +1.1 % for the risers. Among cells with a 20-day fall, the correlation between the drop and the excess return is -0.03 (53 cells).
- **F3:** That falling-calm decline comes from one bear stretch. The step-5-like short measure is +13.6 % in 2018 (t 2.33, 29 cases) and +3.0 % in 2019 (t 0.42). It is negative in 2016, 2017 and 2020. By window, short gains come only from w8, w9 and w12 (+12.0 %, +16.7 %, +12.5 % per 20-day cell). The other nine windows with falling calm cells were negative, with w13 at -23.8 % and w14 at -16.9 %. This is the brief's "single collapse" case, and it explains why the full test turned null.
- **F4:** In falling agitated, a deeper 20-day drop is followed by a larger rebound, the opposite of the theory. Excess return by drop tercile was +15.9 % / +0.5 % / -1.8 % over 10 days (13, 13, 14 cases; mean drops -25 %, -14 %, -6 %) and +36.2 % / +0.9 % / -3.7 % over 20 days (7, 6, 6 cases). The correlation between drop and excess return was -0.39 at 10 days and -0.60 at 20 days.
- **F5:** The falling-agitated rebound, weighted by the size of the drop, gives a long excess of +8.8 % over 10 days (t 1.36, 40 cases, 15 days) and +23.7 % over 20 days (t 1.95, 19 cases, 8 days). It stays positive with any one window left out (minimum +7.0 % and +11.2 %). It is positive on all six coins with cases at 10 days (+6.4 % to +12.2 %). It is strongest in 2020 (t 6.16), positive in 2021, and flat in 2019.
- **F6:** The rebound is large against costs. Its total move is +7.4 % per case over 10 days and +17.8 % over 20 days, a strength of 0.26 and 0.44 of a usual move. That is tens of times the 0.26 % trade cost, though it rests on few independent days (15 and 8).

## Ideas
- `122-01.c1.c1_agitated-fall-deep-drop-rebound` (from F4, F5, F6, F1): In a falling, agitated market, the more a coin has dropped over its past 20 days, the more it rebounds over the next 10 to 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
