---
line: 7.g patterns
backtest: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues_4h
idea tested: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5043 USD
---
## Findings
- **F1:** Among 4h bars that close above the highest high of the previous 24 hours, the next 12-hour excess return rises steeply with how far above that high the close sits, measured in the coin's mean bar range of the previous five days: the lowest three quarters of clearances earn -0.11 %, -0.08 % and +0.00 % (t -0.59, -0.41, 0.02), while the top quarter earns +1.34 % (t 4.60, 518 cases, 313 days).
- **F2:** By clearance bin, closes up to half a usual bar range above the high earn -0.22 %, -0.12 % and -0.17 % over 12 hours (t -0.97, -0.60, -0.97). From three quarters of a range upward they earn +0.87 %, +0.68 % and +2.48 % (t 2.43, 2.25, 2.20). The 24-hour readings keep the same order, with the top bin at +2.05 % (t 2.43). So the move per case in the deepest clearances is several times the 0.31 % a trade cost.
- **F3:** Volume adds to the clearance. Deep closes above (more than 0.75 of a usual range) on volume at least 1.5 times the previous five days' mean earn +1.70 % over 12 hours (t 3.01, 637 cases, 388 days). The same deep closes on lighter volume earn +0.26 % (t 0.57, 151 cases), and shallow closes on lighter volume earn -0.27 % (t -1.98, 1198 cases).
- **F4:** The deep-close continuation is absent in choppy markets and present in both trending ones. By trend it earns -0.08 % in choppy (t -0.18, 201 cases), +1.08 % in falling (t 2.84, 225 cases, 133 days) and +2.61 % in rising (t 2.41, 310 cases, 231 days).
- **F5:** The deep-close continuation holds across the explore half's window groups: +1.78 % (t 2.98) in w1–w6, +0.88 % (t 2.03) in w7–w12, +0.88 % (t 1.77) in w13–w15 and +2.39 % (t 1.54) in w16–w18. Eight of the eleven coins are positive with t above 2 or near it; ATOM (-0.36 %, t -0.61), GRT and ZEC are the exceptions.
- **F6:** The deep-close continuation does not show in the first 4 hours (1-bar excess +0.16 % for the deepest bin, t 0.63, and about 0 for the other deep bins). It builds over the following 8 hours.
- **F7:** The brief's own situation shows no reversal. Bars that pierce the 24-hour high and close back inside earn -0.04 % over 12 hours (t -0.30, 1946 cases), and those that pierce the low and close back inside earn -0.08 % (t -0.53, 1690 cases). Neither grows clearly with volume (heaviest-volume quintile +0.34 %, t 1.42, against the sweep-up's expected fall).
- **F8:** Other angles do not stand out against the number of looks. Closes below the 24-hour low show no graded continuation (deepest bin -0.67 %, t -1.73). Weekday reads Friday +0.37 %, t 2.21, among seven; hour shows no |t| above 1.5. Shallow closes above slip over the next 4 hours (-0.27 %, t -2.40). Falling calm reads -0.22 %, t -2.30, which the map already holds as a short in falling calm.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c1.g1.b1.g1_deep-clearance-breakout-convex-continuation` (from F1, F2, F3, F5, F6): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price rises over the next 12 hours, and the rise is larger the farther above that high the close sits, measured against the coin's mean 4-hour bar range of the previous five days, growing faster than in proportion as that clearance passes most of a usual bar range.
- `133-01.c1.g1.b1.g2_falling-market-deep-breakout-squeeze` (from F1, F4): In a falling market, when a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price rises over the next 12 hours, and the rise is larger the farther above that high the close sits, measured against the coin's mean 4-hour bar range of the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
