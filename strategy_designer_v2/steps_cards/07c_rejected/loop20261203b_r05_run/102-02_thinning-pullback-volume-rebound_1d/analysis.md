---
line: 7.c no effect
backtest: 102-02_thinning-pullback-volume-rebound_1d
idea tested: 102-02_thinning-pullback-volume-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4364 USD
---
## Findings
- **F1:** The tested measure has no grading: over 5 days, the pullback grid bars sorted by quintile of the volume-fade slope have excess returns of +1.32 %, -0.60 %, +0.56 %, +0.47 % and +0.36 % (each t under 0.5, 23 cases each), and the correlation of fade with excess return is r -0.008 at 5 days (115 cases) and r +0.06 (t 0.48) at 10 days (59 cases), consistent with the verdict's t 0.48 on 409 cases.
- **F2:** In rising calm markets, a pullback below the 10-day high barely beats holding: the 5-day excess return is +0.50 % (t 0.60, 124 cases) and the 10-day excess is +0.70 % (t 0.44, 63 cases), against +4.89 % (t 1.66, 33 cases) over 5 days on bars at the 10-day high.
- **F3:** The brief's own comparison, the log ratio of the average volume since the high to the average volume of the 10 days up to the high, shows the effect over 10 days and not 5. Over 10 days the lightest quintile gains +11.4 % excess (t 3.08, 13 cases), against -1.8 %, +0.4 %, -6.7 % and -0.6 % for the other quintiles. The correlation is r -0.33 (t -2.69, 63 cases).
- **F4:** The 10-day result in F3 holds across all ten non-overlapping grid offsets. Light pullbacks (ratio below 0) beat heavy ones on 9 of 10 offsets, by 0.9 to 6.5 points. Heavy pullbacks have a negative 10-day excess on 8 of 10 offsets (about -2 % to -4 %). The day-clustered slope t on the ratio averages -0.79, is negative on 80 % of offsets and reaches -2.46 at its lowest.
- **F5:** Over 5 days, the plan's horizon, the ratio effect is small. Light minus heavy is +0.30, +0.96, +1.27, -0.21 and +0.42 points across the 5 offsets, and the slope t averages -0.24 with 60 % negative.
- **F6:** The 10-day light-over-heavy gap holds in 4 of 5 coins and every year:
- **F7:** Shallower pullbacks resume more over 10 days. The day-clustered slope t of the 10-day excess return on depth averages +1.83, and none of the 10 offsets is negative. The shallowest quintile gains +7.9 % (t 2.79, 13 cases) and the deepest loses -5.1 % (t -1.48). Among deeper-than-median pullbacks, light-volume ones gain +0.9 % over 10 days against -4.4 % for heavy ones.

## Ideas
- `102-02.c1_light-pullback-volume-10-day-resumption` (from F3, F4, F5, F6): In a rising, calm market, when a coin has pulled back from its 10-day high, the lighter its average daily volume since that high compared with its average daily volume over the 10 days up to the high, the larger the coin's rise over the next 10 days.
- `102-02.c2_shallow-pullback-resumes-trend` (from F7, F2): In a rising, calm market, when a coin has pulled back from its 10-day high, the shallower the pullback (its close against that high), the larger the coin's rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
