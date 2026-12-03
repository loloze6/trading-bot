---
line: 7.g patterns
backtest: 081-01_falling-calm-high-close-fade_1d
idea tested: 081-01_falling-calm-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3914 USD
---
## Findings
- **F1:** Across the whole falling calm regime (936 coin-days, explore windows), the next-day short-direction excess over the coin's drift is not distinguishable from zero (day-clustered t 1.07). The book's per-case total move is −0.16 % against a 0.32 % cost per trade, so even the full regime carries no fall a short book could earn from.
- **F2:** The tested close-location gradient appears only weakly in the explore half. The rank correlation of the close's place in its range with the next-day short excess is 0.092 (p 0.005, 928 days). The top fifth of closes gives 0.48 % with a day-clustered t of 1.77, and the middle fifth gives 0.56 % (t 1.95), so it is not graded toward the high. On the 3-day grid the correlation is −0.02 (p 0.72), consistent with step 5's no-effect verdict (t −0.33 over all windows).
- **F3:** The brief's second gradient, depth of the few-week decline, shows no grade either. Next-day short excess by 20-day return quintile is 0.06 %, 0.86 %, 0.24 %, 0.52 % and −0.07 % (Spearman 0.02, p 0.55). In the close × depth table the high-close / deep-decline cell gives 1.0 %, but its neighbours do not step down in order.
- **F4:** The strongest pattern seen is a continuation after a sharp 5-day fall. The 3-day short excess by 5-day z-score quintile is 2.89 % (t 2.59, 53 cases), 1.57 %, 0.18 %, 1.06 % and −0.49 % (Spearman −0.127, p 0.04, 265 grid cases). After about 40 tables of angles, a p of 0.04 does not stand out, and the falling calm short cell already holds this family (070-01.b1.b1 "calm decline depth fade", 074-01.b1.d1.d1 "run break fade after sharp leg").
- **F5:** The other patterns found are spikes in single middle quintiles with no grade, and they look like chance. These are the distance above the 20-day low (1.03 %, t 3.00, second quintile only), range width (t 2.30 and 2.39 in the middle quintiles, −1.11 next to them) and volume (t 2.20 in one quintile). Weekdays swing from −0.40 % to +0.84 % on about 130 cases each.
- **F6:** The regime's short excess is not stable through time, so no pattern in it can be relied on. It is positive in 2018 (0.69 %, 414 days) and 2019 (0.42 %) and negative in 2020 (−0.96 %) and 2021 (−0.50 %). By window it goes from +0.81 % (w9) to −1.18 % (w13), and most of the data comes from BTC and LTC (730 of 936 coin-days).

## Ideas
- No ideas: No pattern stands out from chance: the brief's close-location and decline-depth gradients do not hold, the one graded pattern (5-day fall continuation, p 0.04 after about 40 angles) repeats an idea the map already holds in falling calm short, and the regime's next-day move changes sign from year to year.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
