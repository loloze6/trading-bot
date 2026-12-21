---
line: 7.g patterns
backtest: 133-03.b2.b1_agitated-crowd-sell-off-rebounds_1d
idea tested: 133-03.b2.b1_agitated-crowd-sell-off-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4006 USD
---
## Findings
- **F1:** Over 2 days, falls in the top quarter of trade-count excess over the 30-day norm are followed by an unusual move of +2.47 % (t 2.61 with the cases of one day taken together; 196 cases on 122 days), while the three lower quarters give -0.43 %, -0.79 % and +0.62 % (all |t| < 1.2), so the rebound is concentrated in the largest count bursts.
- **F2:** The tested idea's size-shortfall condition does not carry the rebound: among falls in the upper half of count excess, those with average trade size at or above its norm rebound +2.08 % over 2 days (t 2.48, 191 cases), against +1.04 % (t 1.19, 200 cases) for those with size below its norm.
- **F3:** The count-burst rebound lasts longer than the tested 2 days: over 4 days, falls in the top count quarter show an unusual move of +5.02 % (t 2.55, 93 cases on 60 days), against -1.66 %, -0.17 % and -0.81 % for the other quarters.
- **F4:** Rises behave differently, so the effect is a rebound and not a continuation: rises sorted by count excess give 2-day unusual moves of -0.98 %, -0.20 %, +0.44 % and -0.37 % (no |t| above 1.6).
- **F5:** By trend, the top-count-quarter fall rebound is largest in choppy markets (+3.95 %, t 2.73, 49 cases on 35 days) and in rising ones (+3.39 %, t 1.84), and small in falling ones (+0.80 %, t 0.86); by agitation it is +5.00 % in agitated (t 2.15, 48 cases) and +1.26 % in calm (t 1.38, 120 cases).
- **F6:** A volume burst sorts falls as well as a count burst does: falls in the top volume-excess quarter rebound +2.58 % over 2 days (t 2.80, 196 cases on 122 days), with Spearman 0.146 for volume excess against 0.120 for count excess.
- **F7:** The effect is not steady across years: top-quarter fall-times-count cases average -0.65 % in 2018 and +0.81 % in 2019, then +4.03 % in 2020 and +3.93 % in 2021, so it rests mainly on the later explore years.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.b2.b1.g1_trade-burst-fall-rebound` (from F1, F2, F3, F4): A coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm is partly given back over the next 4 days, whatever the average trade size; the bigger the jump in trade count above its norm, the larger the rebound.
- `133-03.b2.b1.g2_choppy-trade-burst-rebound` (from F1, F5, F2): In a choppy market, a coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm is partly given back over the next 2 days; the bigger the jump in trade count above its norm, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
