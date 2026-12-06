---
line: 7.c no effect
backtest: 097-01_high-close-up-day-fade_1d
idea tested: 097-01_high-close-up-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4286 USD
---
## Findings
- **F1:** On the explore half (BTC, LTC, XMR, ADA, windows w1 to w18), the plan's own measure points the idea's way: the forecast-below-0 cases on the 2-bar grid have a mean short-direction excess of +1.73 % (t 3.02, 130 cases on 100 days). On all the data, the verdict reads +0.22 % with t 0.71 on 643 cases, and the book's Sharpe is -0.12. So the effect vanishes, or reverses, in the windows and coins this exploration cannot see (513 of the 643 cases), not in the part shown here.
- **F2:** The book's mean gain on the explore half's choppy-calm bars is +21.3 bps a bar (short on 63 % of them). Against the full book's yearly return of -18.0 % and Calmar of -0.21, this places the book's losses in the later windows too.
- **F3:** The grading by the close's height holds on the explore half. Choppy-calm up days with the close above the median location fade +2.90 % over 2 days (t 3.45, 64 cases, 50 days), against +0.69 % below it (t 0.97). On the forecast's own split the top half reads +2.54 % (t 2.87) against +1.05 % (t 1.56), while the full data's check gave top minus bottom = -0.12 %.
- **F4:** The fade is not limited to up days. On all choppy-calm days, the 2-day short excess by quartile of close location runs +0.37 %, -0.54 %, +1.16 % and +2.64 %, the top quartile with t 2.93 (61 cases, 49 days).
- **F5:** The day's rise against the coin's usual daily swing grades the fade on all choppy-calm days. By quintile of that z, the 2-day forward excess runs +0.73 %, -0.06 %, -1.02 %, -1.14 % and -2.75 %, the top quintile with t -3.48 (46 cases). Up days in the top tercile of location × rise read +2.81 % (t 2.81), against +1.52 % and +1.09 % in the lower terciles.
- **F6:** The upper shadow orders the fade as the brief says, but not monotonically. Up days with a shadow over 0.3 of the range fade only +0.57 % (t 0.71, 51 cases), those with 0.1 to 0.3 fade +2.91 % (t 3.08), and the cleanest closes (under 0.1) fade +1.96 % (t 1.84, 25 cases).
- **F7:** The fade peaks at the plan's 2-day horizon and fades beyond it. Choppy-calm up days give a short excess of +0.77 % at 1 day (t 2.69, 254 cases), +1.79 % at 2 days (t 3.56, 128), +1.65 % at 3 days (t 2.74, 77), and t under 1.7 at 5 and 10 days.
- **F8:** On the explore half the fade does not rest on one coin or year. By coin: ADA +7.5 % (5 cases), BTC +0.87 % (t 0.87), LTC +2.00 % (t 2.74), XMR +1.67 % (t 1.82). By year it is positive in every year from 2016 to 2021, at +0.91 % to +3.13 %.

## Ideas
- `097-01.c1_big-rise-fades-in-chop` (from F5, F3, F7): In a choppy, calm market, a day that rises more against the coin's usual daily swing is followed by a larger fall over the next 2 days, and the fall grows further the nearer that day's close sits to its high.
- `097-01.c2_high-close-fades-in-chop` (from F4, F3, F6): In a choppy, calm market, the higher a day's close sits in its own day's range, whether the day rose or fell, the larger the coin's fall over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
