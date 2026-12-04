---
line: 7.g patterns
backtest: 103-01.d2_sharp-drop-extending-decline-rebound_1d
idea tested: 103-01.d2_sharp-drop-extending-decline-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4369 USD
---
## Findings
- **F1:** In choppy agitated bars, on the 1-day grid, the next-day excess return is concentrated in the deepest decile of the scaled one-day fall (fall of at least 1.34 times the 20-day mean absolute return): +2.99 % (t 2.39 with one day's cases taken together, 68 cases). The next decile gives +1.07 % (t 1.55). The eight deciles above it range from -1.39 % to +1.08 % with no order, so the rebound grows sharply toward the extreme rather than evenly with size.
- **F2:** The rebound is mostly a next-day move and not a three-day one. Days 2 to 3 after the deepest-decile falls add only +1.95 % (t 1.34). The deepest quintile measured on the 3-day grid gives +1.77 % (t 1.00, 45 cases) and on the 2-day grid +2.24 % (t 1.69). This matches the tested 3-day idea's small size: unusual move +0.22 %, t 0.50.
- **F3:** The prior 5-day decline that the tested idea used as an amplifier carries nothing. Next-day excess by quintile of the scaled prior 5-day return is flat, from +0.25 % to +0.82 % with every t under 1.3. At 3 days the most-declined quintile is the weakest of the lower four, at +0.66 % (t 0.25).
- **F4:** The deepest-quintile next-day rebound is positive on all 6 coins, from +1.42 % (BTC, 22 cases) to +2.81 % (ZEC, 29). It is positive in 4 of 5 years (2018 to 2021, +1.92 % to +2.78 %), with 2017 at -0.08 % (17 cases). It is positive in both halves of the windows: +2.35 % (97 cases) in w13 and later, +1.22 % (39) in w12 and earlier.
- **F5:** Across falls, a linear grading on fall size is weak: slope t 1.69 (314 cases, 222 days), and t 1.48 on its logarithm. Close location adds nothing once size is known (clv t 0.34 next to size t 1.60). The low-close rebound seen alone (lowest close-location quintile +1.65 %, t 2.97) is already held in this regime by 077-03.d1.
- **F6:** The book holds a position on 100 % of the bars of the four deepest fall deciles. It also still holds on 54 % to 81 % of up days (deciles 4 to 9), where the next-day excess is about zero, because of the 3-bar minimum hold. Most of its exposure therefore sits on bars that carry no rebound.
- **F7:** Other angles showed nothing that stands out against the about 40 bins looked at. These were range, body, 20-day and 60-day returns, distance from the 20-day high, volume and weekday. The lone weekday bin (Tuesday +2.23 %, t 3.46) has no reason behind it and is left as chance.

## Ideas
- `103-01.d2.g1_extreme-scaled-fall-next-day-rebound` (from F1, F2, F4, F5): In a choppy, agitated market, a coin's one-day fall measured against its own average absolute daily return over the past 20 days is followed by a rise over the next day. The rise grows faster than the fall's size, so it is small after ordinary falls and large after the most extreme ones.
- `103-01.d2.g2_scaled-fall-one-day-rebound` (from F1, F3, F6): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, the larger its rise over the next day, whatever it did over the days before the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
