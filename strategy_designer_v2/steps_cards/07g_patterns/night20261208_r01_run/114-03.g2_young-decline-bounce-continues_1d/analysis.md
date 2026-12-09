---
line: 7.g patterns
backtest: 114-03.g2_young-decline-bounce-continues_1d
idea tested: 114-03.g2_young-decline-bounce-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3971 USD
---
## Findings
- **F1:** Inside the falling regime, the age of the falling state does not grade the next 10 days. On calm falling bars the slope of the 10-day excess return on age is +0.0003 per 10 days, averaged over the 10 grid offsets, and negative on only 30 % of them. On agitated falling bars it is −0.0016 and negative on 50 % of them. The correlations of excess return with age are +0.007 (calm) and −0.05 (agitated).
- **F2:** The age buckets of calm falling bars have no order. Over all offsets, the excess returns run −0.07 % (0–30 days), +0.9 % (30–45), −6.3 % (45–60), −1.5 % (60–80), −10.0 % (80–100, t −3.06) and −0.1 % (100–121). The one strong bucket sits between two flat ones, so it is not a slowing or speeding of the fall with age.
- **F3:** The calm old-against-young gap changes sign between halves of the data. Old falls minus young falls is −1.5 points in windows w1–12 (833 old against 163 young cases) and +8.6 points in w13–18 (164 against 140). By coin it is mixed: ZEC −17.5 points, BCH −0.7, LTC +2.8.
- **F4:** The 10-day rise does not grade the next 10 days in the falling regime. By quintile of the 10-day return, the excess returns are +1.4 %, −2.3 %, −1.7 %, +0.3 % and +1.9 % (42 cases each, every |t| < 1.2). The correlation with excess return is +0.003 on calm falling bars and +0.03 on agitated ones.
- **F5:** Falling agitated bars beat falling calm bars over 10 days. The excess return is +3.3 % (t 1.67, 59 cases) against −1.1 % (t −0.86, 136 cases). The book's next-day mean is 0.31 bps against 0.10 bps. Long positions in falling agitated markets are already held in the map (5 strategies).
- **F6:** The other patterns I saw do not stand out from about 60 cells looked at. Choppy bars in the lowest two 10-day-return quintiles show −4.4 % (t −1.92) and −5.3 % (t −2.68), and the top quintile +3.3 % (t 1.51). Falling bars show weekday cells from +4.6 % (Tuesday, t 1.99) to −8.0 % (Saturday, t −2.32). The lowest falling agitated quintile shows +20 % (t 2.34) on only 7 cases.

## Ideas
- No ideas: Neither the falling state's age nor the 10-day rise grades the next 10 days in this data (F1–F4); the one regime contrast repeats long strategies already held in falling agitated markets (F5); and the other patterns are not stronger than chance across about 60 cells of offsets, ages, quintiles, weekdays and regimes (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
