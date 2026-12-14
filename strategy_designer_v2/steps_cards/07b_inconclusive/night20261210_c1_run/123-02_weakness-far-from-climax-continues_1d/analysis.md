---
line: 7.b inconclusive
backtest: 123-02_weakness-far-from-climax-continues_1d
idea tested: 123-02_weakness-far-from-climax-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3873 USD
---
## Findings
- **F1:** The tested measure is on the predicted side but indistinguishable from zero: a |forecast|-weighted short excess 10-day gain of +0.26 % with t 0.21 over 795 grid cases on 184 days, and on the explore half the active falling-market cases earn +0.65 % (t 0.32, 236 cases, 72 days). The test already used all four folds, so there is no further data to add.
- **F2:** Climax age does not grade the effect. By quartile of days since the biggest volume-and-range day, the short excess 10-day gains are +4.9 % (t 1.91), −2.5 % (t −0.52), +5.0 % (t 2.39) and +1.3 % (t 0.26) for mean ages of 9, 22, 39 and 56 days. The Spearman correlation of age with the gain is +0.016 on active cases and −0.080 on weak cases.
- **F3:** The effect lives in calm falling markets and reverses in agitated ones. On weak coins (20-day return below 0), the calm cases give +6.1 %, +6.9 % and +6.1 % short excess over 10 days for deep, mid and shallow falls (t 1.21, 2.49, 1.52; 74 cases). The agitated deep-fall cases rebound, at −21.4 % (t −1.67, 11 cases).
- **F4:** The calm continuation is broad. In calm falling markets, weak coins give a positive short excess 10-day gain on all 8 coins with cases (for example ETH +8.4 %, t 4.01, 12 cases; LTC +4.4 %, 16 cases) and in every year with more than three cases (2018 +6.6 %, 2019 +6.8 % t 2.08, 2021 +12.3 % t 2.43).
- **F5:** Inside the calm falling cases the effect is barely graded by the depth of the fall: the Spearman correlation of the 20-day return with the short gain is −0.077, so a deeper fall goes with a slightly larger further fall.
- **F6:** The brief's climax mechanism shows the opposite way. Weak coins in a falling market whose biggest volume-and-range day was within the last 10 days fall further: +8.8 % short excess over 10 days (t 2.33, 32 cases, 15 days) and +6.8 % over 5 days (t 2.35). Weak coins with no climax in the last 10 days give +0.4 % (t 0.11, 100 cases).

## Ideas
- `123-02.b1_calm-bear-weakness-continues` (from F1, F3, F4, F5): In a calm falling market, a larger 20-day drop is followed by a larger further fall over the next 10 days.
- `123-02.b2_fresh-climax-extends-decline` (from F2, F6): In a falling market, a coin with a 20-day drop falls further over the next 5 days, by more the fewer days have passed since its biggest volume-and-range day of the past 60 days. A day's size is its volume against the coin's 90-day average volume times its high-low range against its 90-day average range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
