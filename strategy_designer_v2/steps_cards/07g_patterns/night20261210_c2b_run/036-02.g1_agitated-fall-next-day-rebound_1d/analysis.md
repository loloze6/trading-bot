---
line: 7.g patterns
backtest: 036-02.g1_agitated-fall-next-day-rebound_1d
idea tested: 036-02.g1_agitated-fall-next-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4120 USD
---
## Findings
- **F1:** In falling agitated bars, on down days only (on the 1-day grid, averaged per day), the next-day excess return grows with the size of the fall measured in 30-day swings: slope -0.0214 per swing, t -2.42 over 102 days, so a fall about one swing larger is followed by about +2.1 % more. That is the idea's own direction, yet step 5 found t -0.22 with the forecast standardised over its own past 60 values.
- **F2:** The grading shows in size bins of the one-day fall. Falls under 0.35 swing (79 cases) are followed by -0.01 % the next day. Falls of 0.35–0.75 swing (37) are followed by +0.96 %, falls of 0.75–1.25 (30) by +1.52 % and falls of 1.25–2 (7) by +1.13 %. These moves from 0.35 swing up are 3 to 4 times the 0.34 % cost of a trade, while the step-5 average was 0.8 times that cost.
- **F3:** Over two days the effect is clearest. The scaled two-day fall predicts the next two days' excess return with slope -0.070 per swing, t -2.87 over 43 non-overlapping days, the strongest down-side reading of the 32 split slopes. At three days the same reading weakens to t -1.57, and the three-day fall at three days to t -0.67.
- **F4:** After falls of 0.75–2 swings, the three-day excess is +3.5 % to +4.0 % (37 cases), against about 0 after falls under 0.35 swing. The slope at three days is only t -0.67 (32 days), so the brief's three-day build-up is in the bins but cannot be told from chance.
- **F5:** After up days in the same regime, the size of the rise predicts nothing at any horizon from 1 to 5 days (t between -1.39 and +0.82 for the one-day rise). The book held nothing on up days (mean position 0.000) and 0.367 on down days, so the edge sits only on the falling side.
- **F6:** The one-day slope is not even across years and coins. By year it is t -2.72 in 2020, -1.45 in 2019 and +0.02 in 2021. By coin, ETH is -1.76 and LTC -1.27, but ATOM is +0.77 and XMR +0.15 (all days, both signs).
- **F7:** Weekdays differ in the regime: next-day excess is +1.17 % after Fridays (t 3.45, 55 cases) and -1.50 % after Saturdays (t -2.68, 58), with Friday positive in each of 2019–2021. But this was one of many angles, and a weekday is an on/off condition, not a graded one, so I write no idea from it.

## Ideas
- `036-02.g1.g1_agitated-two-day-fall-rebound` (from F3, F1, F2, F5): In a falling, agitated market, the larger a coin's two-day fall against its 30-day daily swing, the larger its rise over the next two days.
- `036-02.g1.g2_swing-sized-fall-next-day` (from F1, F2, F5, F6): In a falling, agitated market, the larger a coin's one-day fall against its 30-day daily swing, read in swings as it stands and not against the fall's own recent history, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
