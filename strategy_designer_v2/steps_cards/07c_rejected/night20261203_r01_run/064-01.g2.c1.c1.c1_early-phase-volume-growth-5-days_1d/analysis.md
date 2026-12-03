---
line: 7.c no effect
backtest: 064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days_1d
idea tested: 064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7136 USD
---
## Findings
- **F1:** In rising agitated markets the coin's 5-day return was above its usual drift in every band of the 30-day volume change, so a short on grown volume had nothing to capture. Mean excess was +2.2 % per 5 days (t 1.74, 121 cases) and +1.5 % per 3 days (t 2.09, 205 cases). The top quarter of volume growth (log ratio +0.51) still showed +0.2 % at 5 days (t 0.08) and +0.9 % at 10 days (t 0.14). Outside this market the excess was -0.25 % (t -0.39, 338 cases).
- **F2:** The negative slope of 5-day excess on the window's log volume ratio (-0.068, t -2.80, 121 cases; at 10 days -0.17, t -3.16, 58 cases) is carried by the long side. The most-shrunk quarter (log ratio -0.68) gained +7.0 % at 5 days (t 2.09, 31 cases) and +16.6 % at 10 days (t 1.84, 15 cases), while the other three quarters sat between +0.2 % and +0.8 %.
- **F3:** On the strategy's own input the relation is absent. On the plan's standardised and negated forecast inside the trending slot, the 5-day slope was +0.00067 (t 0.57, 115 cases). On the recorded raw log ratio, the top half of volume growth returned +0.03 % in excess, so a short there earned -0.03 % (115 cases, 72 days). Step 5's slope t was +0.12 in the idea's direction (177 independent cases).
- **F4:** The "entered the market within six weeks" condition does not isolate a short. In early runs (age at most 62 days), the top volume-growth quarter gave a short excess of only +0.66 % at 5 days (t 0.30, 36 cases), +0.71 % at 3 days (t 0.56, 60 cases) and -0.76 % at 10 days (t -0.15, 19 cases).
- **F5:** The slope of 5-day excess on the volume ratio changes sign by coin, run age and year:
- **F6:** The only short-side gradient in this market came from price, not volume, and points to continuation of a pullback, not exhaustion of crowded buying. The coin's 10-day return predicted short excess with a slope of -0.108 at 5 days (t -1.78, 148 days) and -0.274 at 10 days (t -2.09, 74 days). After the deepest 10-day falls (-14.7 %) a short earned +2.7 % in 5 days (t 1.51, 64 cases). After the largest rises (+30.8 %) it lost -2.9 % (t -1.67, 63 cases).

## Ideas
- No ideas: The theme's effect is not in the data for the short side in rising agitated markets. Grown 30-day volume was followed by returns at or above the coin's drift (F1, F3, F4), and the only volume gradient is a long-side rise after the largest dry-ups (F2), which this research's short box excludes.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
