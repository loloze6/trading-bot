---
line: 7.c no effect
backtest: 133-02.c1.c1_falling-calm-broad-fall-continues_1d
idea tested: 133-02.c1.c1_falling-calm-broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4490 USD
---
## Findings
- **F1:** The tested short bet had no effect: after broad 3-day falls in falling calm, the 10-day unusual move signed for a short was -0.33 % (t -0.31, 507 cases on 209 days) and the total move was -0.98 %. Coins drifted slightly up, not down.
- **F2:** What the market did instead, read once per 10-day grid cell in falling calm, was rebound after a broad fall. The unusual move was +3.1 % over 10 days (t 1.51, 25 cases, 17 days, strength 0.16) and +5.3 % over 20 days (t 1.49, 19 cases, 14 days, strength 0.20). Over 5 days it was only +1.7 % (t 1.28, 34 cases).
- **F3:** The rebound after broad falls is not graded by breadth over 10 days in falling calm. The correlation of the other coins' down-share with the unusual move is -0.24 over 43 own-fall cases. Over 20 days it orders among broad falls: +4.4 % (t 0.82, 12 cases) at a 0.67–0.9 share, and +6.8 % (t 1.65, 7 cases) at a 0.9–1 share. It is -3.4 % (t -0.76, 5 cases) at a 0.34–0.67 share.
- **F4:** The bet is on the wrong side because broad falls rebound in the regimes the plan kept. Over 10 days the rebound is +3.1 % in falling calm (t 1.51), +3.4 % in falling agitated (t 0.70) and +4.4 % in choppy agitated (t 1.79, 30 cases). Broad falls continue in choppy calm (-3.0 %, t -1.26, 42 cases) and in rising agitated (-1.9 %, t -0.51, 57 cases).
- **F5:** Contrary to the brief, lone falls rebound rather than continue, and most strongly in falling calm. A coin falling while at most a third of the others fell had a 10-day unusual move of +11.1 % (t 2.35, 6 cases) and a 20-day move of +16.7 % (t 2.85, 5 cases). In all regimes it was +3.8 % over 10 days (t 1.75, 60 cases, 51 days), against -0.9 % (t -0.42, 95 cases) when 67–90 % of the others fell.
- **F6:** The rebound after broad falls in falling calm comes mostly from LTC and BCH and holds in both years. Over 10 days it was +8.1 % on LTC (t 2.50, 5 cases) and +3.6 % on BCH (t 1.54, 11 cases), against -5.6 % on XMR (2 cases). By year it was +1.8 % in 2020 (6 cases) and +3.6 % in 2021 (19 cases).
- **F7:** Size against cost: the tested short's total move of -0.98 % per case is -2.9 times the 0.33 % cost of a trade. The rebound's total move of +4.2 % per 10-day case (F2) would be about 13 times that cost, if it were real.

## Ideas
- `133-02.c1.c1.c1_broad-fall-rebounds-calm-bear` (from F1, F2, F3, F6, F7): In a falling, calm market, when a coin has fallen over the last 3 days while most of the run's other coins fell with it, it rises back over the next 20 days. The rebound is larger the larger the share of other coins that fell alongside it.
- `133-02.c1.c1.c2_lone-fall-rebounds-calm-bear` (from F5, F3): In a falling, calm market, when a coin has fallen over the last 3 days while most of the run's other coins rose or held, it rises back over the next 10 days. The rebound is larger the smaller the share of other coins that fell with it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
