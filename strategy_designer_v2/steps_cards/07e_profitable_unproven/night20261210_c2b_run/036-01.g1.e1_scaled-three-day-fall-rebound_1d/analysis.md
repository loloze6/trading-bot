---
line: 7.e profitable but not proven
backtest: 036-01.g1.e1_scaled-three-day-fall-rebound_1d
idea tested: 036-01.g1.e1_scaled-three-day-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4500 USD
---
## Findings
- **F1:** The book's gain is narrow and leans on the market's own rise: on the 394 coin-days of the regime its summed daily returns are +65.8 %, of which +28.5 % (ATOM 3.96, ETH 9.39, LTC 13.29, XMR 1.86) is the position times each coin's mean daily return; two coins carry +52.2 % (LTC +30.2 %, XMR +22.1 %); two windows carry +53.9 % (w10 +23.9 %, w17 +30.0 %); and the best 30 days sum to +92.8 %, more than the whole.
- **F2:** The book does not earn from the idea's grading: on the plan's 5-day grid in the regime, the 3-day fall in 30-day swings predicts the 5-day excess return only weakly (Spearman −0.137, t −1.07, 61 cases; −0.104, t −1.03 at 3 days), its quintiles are not ordered (largest falls +2.3 %, t 0.64; middle quintile +4.1 %, t 2.59; smallest +0.7 %), and the bars with forecast 0 earn about as much as those with forecast above 0 (+1.31 % against +1.83 % excess over 5 days, t 1.07 and 0.88).
- **F3:** Inside the falling agitated regime, the coin's own 60-day return grades its next 5 days: Spearman +0.412, slope t 2.66 on 43 non-overlapping cases. The ordering holds on every grid offset (+0.29 to +0.33, 38 to 42 cases each) and on 3 of 4 coins (ATOM +0.42, LTC +0.54, XMR +0.52, ETH −0.12). It weakens at 3 days (+0.257, t 2.16 on 68 cases) and at 10 days (+0.293, t 1.37 on 22 cases).
- **F4:** The deepest 60-day declines fail: split in terciles of the 60-day return on the 5-day grid, the deepest third (−65 % to −43 %) has a 5-day excess return of −6.47 % (t −2.64, 14 cases), against +7.46 % (t 4.13, 14 cases) for the middle third (−42 % to −23 %) and +4.68 % (t 2.40, 15 cases) for the shallowest (−21 % to +20 %).
- **F5:** The book's own gain follows the 60-day return the same way: its in-regime coin-days sum to −3.97 % in the deepest 60-day-decline third (−5.8 bps a day, 69 days), against +24.69 % (+36.3 bps) and +16.78 % (+24.3 bps) in the other two, with the same position size in all three (0.16 to 0.20).

## Ideas
- `036-01.g1.e1.e2_sharp-drop-shallow-decline-rebound` (from F2, F4, F5): In a falling, agitated market, a coin's fall over the last three days, measured in its 30-day daily swings, is followed by a larger rise over the next five days the less the coin has fallen over the last 60 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `036-01.g1.e1.e1_shallow-decline-outpaces-bear` (from F3, F4, F5): In a falling, agitated market, the less a coin has fallen over the last 60 days, the larger its rise over the next five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
