---
line: 7.g patterns
backtest: 100-02.g1_calm-uptrend-fall-short-week_1d
idea tested: 100-02.g1_calm-uptrend-fall-short-week
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4208 USD
---
## Findings
- **F1:** In rising calm markets the plain short loses against the coins' drift on the non-overlapping grid, so there is no base effect for a short to build on: mean short-side excess of -0.32 % over 5 days (t -0.40, 208 cases), -0.67 % over 10 days (t -0.41, 101 cases) and -2.01 % over 20 days (t -0.57, 49 cases).
- **F2:** The brief's own situation, the one-day fall in 30-day usual moves, grades the short only weakly and unstably. Its slope on the short excess has a day-clustered t of 1.82 over 5 days (171 cases, 100 days), 1.63 over 10 days and 1.04 over 20 days. Its Spearman correlation is 0.471 in windows w1 to w12 but 0.023 in w13 to w18, which agrees with step 5's t of 0.98 for the tested idea.
- **F3:** The depth of the close below its 20-day high, in usual moves, grades the short excess more consistently than the one-day fall. Day-clustered slope t is 2.27 over 5 days (171 cases, 100 days), 2.16 over 10 days (84 cases, 49 days) and 3.19 over 20 days (41 cases, 24 days). The 30-day high gives 2.70, 2.54 and 3.01.
- **F4:** That gradient is not monotonic, and most of it comes from the shallow end, which is the long side. Over 10 days the quartiles from shallow to deep give short excess of -7.54 %, -4.32 %, -2.50 % and +4.88 % (21 cases each). Over 5 days they give -4.77 %, -0.84 %, -1.57 % and +2.17 %. So only about a quarter of rising-calm days carry a positive short excess.
- **F5:** The same depth gradient appears outside rising calm, with a smaller spread. Over 10 days the other regimes go from -4.64 % in the shallow quartile to +1.48 % in the deep quartile (about 129 cases each), so the effect does not live in rising calm.
- **F6:** None of the other angles stood out, given about 60 comparisons across three horizons. Close location (q5 minus q1 t -1.16 over 5 days), range width (-0.84), volume ratio (-0.84 over 5 days, -2.22 over 20 days on 41 cases), the 10-to-60-day volatility ratio (-0.62), the age of the rising calm run (-0.18) and weekday (Friday and Saturday -3.9 % and -4.3 % on about 28 cases each) all failed to stand out. Windows and coins also point different ways, for example BTC's deep half at -0.67 % against ZEC's at -9.28 % over 10 days, each on 6 to 15 cases.

## Ideas
- No ideas: The only pattern that survives the many angles is depth below the recent high (F3), but it is mostly the long side's "near the high keeps rising" (F4). It is not specific to rising calm (F5), and it repeats the "nearness to high" and "range position" books the map already holds for rising calm shorts (034-01.b1, 034-01, 035-01.b1, 058-02.b1.b2.b1.b2.b1). The brief's one-day fall shows no graded short effect that is stable across windows (F1, F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
