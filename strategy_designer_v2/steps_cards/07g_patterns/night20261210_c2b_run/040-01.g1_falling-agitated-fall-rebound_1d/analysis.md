---
line: 7.g patterns
backtest: 040-01.g1_falling-agitated-fall-rebound_1d
idea tested: 040-01.g1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5840 USD
---
## Findings
- **F1:** In falling agitated bars, on down days only, the size of the fall against the 20-day swing grades the next two days (Spearman rho 0.285, p 0.013, 75 cases on a non-overlapping 2-day grid), and more weakly the next day (rho 0.159, p 0.048, 154 cases); the effect fades by three days (rho 0.171, p 0.25, 47 cases). With day-clustered t of 1.6 to 1.7, it is marginal, not proven.
- **F2:** The quarter of falling agitated down days with the largest scaled falls (mean z of −1.26) is followed by +1.76 % over the next day and +3.9 % over the next two days above the coin's mean. The smallest quarter (mean z of −0.10) is followed by −0.51 % and −0.49 %. Over the next day, the four quarters fall in order (+1.76 %, +0.65 %, +0.51 %, −0.51 %).
- **F3:** On the 2-day grid, the top-quarter falls average +6.2 % above the coin's mean over two days (19 cases, day-clustered t 1.95). They point the same way in every explore window that has them: w10 +4.8 % (12 cases), w13 +1.2 % (4), w14 +1.2 % (4), w17 +4.6 % (19, all-bar count). That move is about 18 times the 0.34 % cost of a trade.
- **F4:** The tested forecast does not carry this grading on its own bars. Scaled one-day return quintiles against the next day show rho −0.054 (p 0.33, 338 cases), and the verdict's slope is −1.0e-5. Up days in falling agitated add noise, not signal: their largest quarter is followed by −0.14 % against +0.79 % for the smallest. So the one-day horizon and the 60-value standardisation dilute what the raw fall size shows over two days.
- **F5:** The book's gain rests on a few days. Its mean daily return is +1.07 bps, its median day is 0, and its 10 best days carry 103 % of its summed daily return.
- **F6:** In falling agitated bars, Friday's close is followed by +1.17 % above the coin's mean over the next day (55 cases on 30 days, day-clustered t 3.37). Saturday's close is followed by −1.50 % (58 cases on 31 days, t −2.03). Both point the same way in w10, w13, w14 and w17 and in all four coins. Outside this regime, Friday gives +0.26 % (t 1.06) and Saturday +0.14 % (t 0.55). This is a calendar condition with no grading (graded by the 4-day return, rho is 0.17, p 0.26), so it yields no idea, and after looking at seven weekdays it is noted only.
- **F7:** Other angles in falling agitated bars stood out nowhere once the number of looks is counted: close location, range width, 3- to 20-day returns, distance to the 20-day high and low, volume ratio, swing ratio and streak lengths. All had |rho| ≤ 0.18 at p > 0.1, except down-streak length over 5 days (rho −0.233, p 0.04) and up-streak length over 5 days (rho 0.259, p 0.02), which are isolated among about 40 tests.

## Ideas
- `040-01.g1.g1_agitated-fall-two-day-rebound` (from F1, F2, F3, F4): In a falling, agitated market, the larger a coin's one-day fall compared with its usual daily swing, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
