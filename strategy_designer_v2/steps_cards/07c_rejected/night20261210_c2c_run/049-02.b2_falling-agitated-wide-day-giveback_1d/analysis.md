---
line: 7.c no effect
backtest: 049-02.b2_falling-agitated-wide-day-giveback_1d
idea tested: 049-02.b2_falling-agitated-wide-day-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3954 USD
---
## Findings
- **F1:** In falling agitated markets the next day rose beyond the coin's drift after every close location: closes in the low third +89 bps (t 2.06, 104 non-overlapping cases), middle third +47 bps (t 1.20), high third +49 bps (t 1.19). An always-short book on this situation therefore fought a rise, matching step 5's supporting mean of -0.13 % in the short direction.
- **F2:** The graded lean the idea needs is absent at every horizon. The correlation of the centred signal (close location − 0.5) × width with the excess return is -0.06 at 1 day (p 0.29, 312 cases), -0.04 at 2 days (p 0.61, 155), -0.04 at 3 days (p 0.72, 104), -0.04 at 5 days (p 0.74, 63) and -0.14 at 10 days (p 0.45, 32). The tested product (close − low) / mean range correlates at -0.04 or less, with p ≥ 0.50.
- **F3:** The idea's core case, a high close on a wide day in falling agitated markets, was followed by +6 bps next day (t 0.10, 41 cases), against -17 bps (t -0.21) on mid-width days and +187 bps (t 2.60) on narrow days. The giveback does not grow with width; if anything the narrowest high-close days rose most.
- **F4:** Within that wide-day high-close case nothing on the short side shows by coin or by prior move. BTC is -10 bps (t -0.13, 33), and ATOM +154 (t 1.61), XMR +124 (t 1.63) and ZEC +74 (t 0.64) all rose. By 5-day prior return the case gives +6 bps after a 5-day fall, +158 (t 2.70) after a flat week and +4 (t 0.07) after a 5-day rise; by year, only 2021 has enough cases (29), at +80 bps (t 1.07).
- **F5:** The strongest short-direction subsets are a graded correlation of -0.15 after a 5-day rise (p 0.12, 104 cases) and -0.14 after a 20-day rise (p 0.16, 104), both below significance. Their 3- and 5-day versions rest on 21 to 38 cases with p ≥ 0.28.
- **F6:** Wide days that closed low also rose rather than fell further. In falling agitated markets they gave +109 bps (t 1.70, 38), and across all regimes +88 bps (t 3.82, 534). The market's response to wide days is a long-side rebound after low closes, outside this research's short-only box, while wide high closes across all regimes gave only -30 bps (t -1.33, 596).
- **F7:** Even taking the effect at face value, the idea's size is -0.06 % unusual move per case (t -0.28, 493 days), -0.010 of a usual daily move of 5.26 %. The total move is -0.17 % against a trade cost of 0.31 %, so no holding or sizing change could make this short pay.

## Ideas
- No ideas: In falling agitated markets the next days rose after high, middle and low closes alike, and no width, horizon, coin, year or prior-move subset shows a short-side giveback after high closes with a t beyond about 1.6 (F1–F5). The theme's short-side effect is not in the data, and the one clear response, a rebound after wide low-close days (F6), lies on the long side outside this research's box.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
