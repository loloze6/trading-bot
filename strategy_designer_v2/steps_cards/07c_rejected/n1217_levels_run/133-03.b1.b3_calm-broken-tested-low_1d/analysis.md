---
line: 7.c no effect
backtest: 133-03.b1.b3_calm-broken-tested-low_1d
idea tested: 133-03.b1.b3_calm-broken-tested-low
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4203 USD
---
## Findings
- **F1:** In calm markets, closes below a broken 90-day swing low keep falling, and the fall grows with the horizon. On non-overlapping grids, the coin's return against its drift on the short side is +1.43 % / +2.81 % / +2.93 % over 5 days, +3.67 % / +6.23 % / +4.80 % over 10 days and +7.08 % / +19.19 % / +5.96 % over 20 days, for lows touched 1 / 2 / 3+ times. The t-statistics are 2.2–4.6 except for the 3+ group at 10 and 20 days (1.69 with 30 cases, 0.99 with 15). Calm bars with no broken low drift the other way (−0.53 % at 5 days, −0.87 % at 20 days, t under 1).
- **F2:** The tested 5-day horizon catches only the start of the move, and the 3+ touch count does not grade it. Step 5 measured a mean of +0.375 % (t 0.58, 225 case-days), a slope on |forecast| of −0.00026 and a size of +0.67 % (t 1.35), against a 0.33 % trade cost. In my 5-day grid, calm 3+ breaks give +3.16 % (t 1.66, 55 cases), and over 5 days a deeper break gives less, not more: +4.54 %, +3.60 %, +2.53 % and +1.01 % by depth quartile.
- **F3:** Over 20 days in calm markets, the further fall grows with how deep the close sits under the broken low (any touch count ≥1). It is +4.02 % (t 1.01, 27 cases) at 0–2 % deep, +5.75 % (t 1.03, 10) at 2–5 %, +11.20 % (t 2.83, 24) at 5–10 % and +14.33 % (t 3.02, 14) beyond 10 %. At 10 days the 5–10 % bin gives +5.95 % (t 3.15, 80 % of cases falling).
- **F4:** In calm markets, the longer the close has already stayed under the broken low, the larger the fall over the next 20 days. It is +2.72 % (t 0.59, 19 cases) on the day of the break, +7.34 % (t 1.61, 22) after 1–3 days below, +11.35 % (t 2.78, 23) after 4–10 days and +14.65 % (t 3.92, 11; 91 % falling) after 11 or more. At 10 days the same pattern reads −0.29 %, +5.66 %, +6.52 % and +4.47 %.
- **F5:** In agitated markets the break is not followed through and tends to snap back. Over 5 days the result is −0.33 %, +0.80 % and −1.02 % for 1 / 2 / 3+ touches. Over 20 days it is −1.69 %, −3.62 % and −32.56 % (3+: t −1.38, only 6 cases, 17 % falling). No touch-count or depth bin is significant.
- **F6:** The calm 10-day continuation holds on most coins and trends, but it is concentrated in a few windows. ETH gives +9.30 % (t 5.00, 26 cases) and LTC +4.02 % (t 2.25, 54); by trend, falling gives +4.32 % (t 3.23, 93) and rising +5.56 % (t 2.66, 27). Windows w8 (+8.40 %, t 4.49) and w12 (+6.31 %, t 3.99) carry it, while w14 is negative (−8.98 %, t −1.66).
- **F7:** All t-statistics in F1 to F6 are per grid case, not clustered by day, so they overstate certainty where several coins break on the same days.

## Ideas
- `133-03.b1.b3.c1_calm-deep-break-20-days` (from F1, F2, F3, F7): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 20 days, and the deeper its close sits under that low, the larger the further fall.
- `133-03.b1.b3.c2_calm-break-that-stays-20-days` (from F1, F4, F7): In a calm market, after a coin closes below a low it had bounced from several times over the past 90 days, the more days it has stayed below that low, the larger its further fall over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
