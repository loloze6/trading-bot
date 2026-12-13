---
line: 7.c no effect
backtest: 123-01_weakness-without-climax-continues_1d
idea tested: 123-01_weakness-without-climax-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4122 USD
---
## Findings
- **F1:** The falling regime splits by agitation. In falling calm, coins that fell over 20 days ended the next 10 days 4.92 % below their normal drift (t −2.84, 107 cases on 43 days, total move −1.90 %). In falling agitated, the same situation ended 4.87 % above drift (45 cases on 17 days, total +7.23 %). The two opposite moves cancel, which is why the plan's pooled measure read +0.46 % per case with t 0.47.
- **F2:** In falling agitated, the deeper the 20-day drop, the larger the rebound over the next 10 days. The rank correlation of the 20-day return with the next 10-day excess return is −0.47. The deepest third rose 15.8 % above drift (t 2.53, 15 cases on 9 days), the middle third 1.7 %, and the shallowest third fell 3.2 %. The case count is small.
- **F3:** In falling calm, the smaller the biggest selling day of the past 20 days, the larger the further fall, as the brief claims. By third of that day's size (volume over its 90-day mean times range over its 90-day mean), the next 10 days ran −8.84 % against drift for the smallest (t −2.77, 34 cases on 16 days), −1.74 % for the middle and −4.17 % for the largest. Over 5 days the smallest third ran −4.85 % (t −3.07, 68 cases on 35 days).
- **F4:** In falling calm, the depth of the 20-day drop barely grades the continuation. The rank correlation over 10 days is only +0.13, and the thirds ran −4.99 % (deep), −6.36 % (mid) and −3.64 % (shallow). The idea's "larger drop, larger fall" part does not hold, while its climax part does (F3).
- **F5:** The calm continuation is not one episode, but it is not everywhere either. Over 10 days it was negative in w8 (−5.8 %, t −1.92), w9 (−7.5 %), w12 (−5.1 %, t −2.06) and w18 (−6.1 %). It was flat or positive in w3 (−0.4 %) and w10 (+0.4 %).
- **F6:** Across every quintile of the 20-day return in the falling regime, the next 10 days showed no grading. The deepest quintile ran +0.84 % against drift (t 0.37) while the middle quintiles ran −3.9 % and −3.3 %, and the overall rank correlation was +0.02. Over 5 days, though, the three deepest quintiles were all negative (−3.0 %, −3.3 %, −2.7 %, t −2.4 to −3.2). The continuation shows on shorter horizons than the plan's 10 days.

## Ideas
- `123-01.c1_calm-bear-no-climax-falls` (from F1, F3, F5): In a falling calm market, after a coin has fallen over the past 20 days, the smaller its biggest selling day of those 20 days (a day's volume against its 90-day average volume times its high-low range against its 90-day average range), the larger its further fall over the next 5 to 10 days.
- `123-01.c2_agitated-bear-deep-fall-rebound` (from F1, F2): In a falling agitated market, the larger a coin's 20-day drop, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
