---
line: 7.c no effect
backtest: 087-01.b1_scaled-burst-continues-more-coins_1d
idea tested: 087-01.b1_scaled-burst-continues-more-coins
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3669 USD
---
## Findings
- **F1:** In rising agitated bars on the explore windows, the 3-day push barely predicts the next 3 days, and the relation is not graded. All 3-day grid cases average an excess of +0.93 % (t 1.05, n 153), the Spearman between the scaled push and the excess is 0.10 (p 0.22), and the quintiles are not monotonic (−2.16 %, +1.71 %, +0.11 %, −1.03 %, +5.97 %). This agrees with the verdict's +0.21 % unusual move (t 0.32), which is under the 0.32 % cost of a trade.
- **F2:** The continuation lives only in the largest pushes. Cases whose 3-day return exceeds one swing unit gain +5.91 % excess over 3 days (t 2.21, n 29) and +8.06 % over 5 days (t 3.76, n 17). Pushes of 0 to 0.5 and 0.5 to 1 units gain about nothing over 3 days (+0.06 % and +0.30 %).
- **F3:** The plan's 3-day horizon is too short; 5 days carries the graded effect. At 5 days the Spearman rises to 0.24 (p 0.023, n 91), from 0.10 at 3 days. Rising pushes gain +4.16 % excess over 5 days (t 1.94, n 52), against −2.64 % after falling ones (n 39).
- **F4:** The effect is concentrated in one window, w16 (the year 2021), which carries 22 of 31 top-band cases at 3 days (+8.56 %, t 2.64). Without w16, the Spearman falls to −0.03 at 5 days and −0.06 at 3 days. In w17, rising pushes gave back −4.85 % over 3 days (t −2.80, n 12), so the check half must show the effect outside that run.
- **F5:** Inside the top band, every coin points the same way over 5 days: ETH +4.14 % (t 1.64, n 6), XMR +11.2 % (t 3.45, n 8) and XRP +8.7 % (n 4).
- **F6:** Longer pushes predict less than the 3-day push. The 5-day and 10-day scaled returns have 3-day Spearman values of 0.003 and 0.008, and their top bands gain +6.03 % (t 2.50) and +3.01 % (t 1.38) over 5 days.
- **F7:** Outside rising agitated bars, the scaled 3-day push predicts nothing: the Spearman is 0.013 at 3 days (n 593) and −0.067 at 1 day (n 1813).

## Ideas
- `087-01.b1.c1_scaled-push-continues-five-days` (from F2, F3, F5, F4): In a rising, agitated market, a coin whose 3-day return is large against its usual daily swing (the standard deviation of its daily returns over the last 30 days) keeps rising over the next 5 days, and the larger that swing-scaled rise, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
