---
line: 7.b inconclusive
backtest: 135-01_choppy-agitated-two-day-fall-reversal_1d
idea tested: 135-01_choppy-agitated-two-day-fall-reversal
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3629 USD
---
## Findings
- **F1:** The test's main measure points the way the idea predicts but stays short of the bar: forecast-weighted excess 10-day return +4.27 %, t 1.45 on 64 cases over 49 days. The choppy agitated regime is only 8.5 % of the coins' days, so few cases reach the test. Measured on every bar instead of the 10-bar grid, falls in that regime are followed by +4.74 % excess over 10 days (143 overlapping bars, naive t 2.26). On the grid, only 11 explore-half fall cases remain (+9.68 %, t 1.06).
- **F2:** The effect is graded as the idea says. Split into thirds by forecast, the regime's falls are followed by excess 10-day returns of +2.07 % (low third, n 48, t 0.43), +4.49 % (middle third, n 47, t 1.55) and +7.66 % (high third, n 48, t 2.77). The step-5 slope is also positive (+0.006).
- **F3:** Too few coins ever enter the regime, which is why the test is short of cases. In the explore half, only 5 of the 12 listed coins have choppy agitated days: LTC 167, XMR 65, XRP 47, ADA 33 and DOGE 15. Four of those five show a positive excess after positive forecasts (ADA +10.2 %, DOGE +21.4 %, LTC +5.6 %, XMR +5.8 %); XRP is the exception at −3.7 % (n 24).
- **F4:** The effect is uneven across periods. By window, w4 shows +11.4 % (n 33), w15 +9.5 % (n 23) and w10 +11.1 %, while w11 shows −9.1 %, w13 −4.0 % and w17 only +0.9 % (n 52). This spread drowns a mean of about +4 % at the present case count.
- **F5:** Only the fall side reverses; the mirror the brief also claims fails. Two-day rises in choppy agitated markets are followed by a further rise: the reversal measure is −6.9 % over 10 days (183 overlapping bars, naive t −3.38), and on the grid −0.7 % (n 25). The long side is therefore the only one worth testing again.
- **F6:** The idea is small against a usual move, but its move covers the cost of a trade. Its unusual move is +0.56 % per case (strength 0.028, t 0.44, 182 cases on 150 days) and its total move +1.52 %. A trade costs 0.31 %, so the unusual move is 1.8 times the cost and the total move 4.9 times.
- **F7:** The regime matters, consistent with the theme. Falls in calm regimes are followed by negative excess 10-day returns: choppy calm −2.4 % (t −3.11), falling calm −4.1 %, rising calm −5.7%. Falls in agitated regimes are followed by positive ones: choppy agitated +4.7 %, falling agitated +4.7 % (t 3.71).

## Ideas
- `135-01.b1_two-day-fall-reversal-more-coins` (from F1, F2, F3, F4, F6): In a choppy, agitated market, the larger a coin's two-day fall is against its usual daily move over the past month, the larger its rise over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
