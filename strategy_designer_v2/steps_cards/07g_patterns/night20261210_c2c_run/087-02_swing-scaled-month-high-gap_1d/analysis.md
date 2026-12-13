---
line: 7.g patterns
backtest: 087-02_swing-scaled-month-high-gap_1d
idea tested: 087-02_swing-scaled-month-high-gap
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3770 USD
---
## Findings
- **F1:** Inside falling agitated on the explore half, the coins rose more than their normal drift, which runs against every short. The mean excess return was +0.43 % over 1 day (t 1.87, 363 non-overlapping cases), +1.29 % over 3 days (t 2.21, 120 cases) and +2.25 % over 5 days (t 2.09, 72 cases).
- **F2:** The swing-scaled gap to the 30-day closing high told nothing about what followed, so the tested idea is absent here as well as in step 5's numbers.
- **F3:** The book lost on the regime's coin-days: −32.3 bps a day, t −3.10, over 363 coin-days. It lost in every quartile of the previous day's coin return (−0.67 %, +0.01 %, −0.42 % and −0.21 % a day), so the loss is the regime's upward drift landing on a constant short, not bad timing.
- **F4:** None of the other situations I measured graded a fall over 1, 3 or 5 days; every |rho| was 0.13 or less with p 0.15 or more, except one reading against the short side.
- **F5:** The sample is thin. It has 120 three-day cases on 4 coins (BTC 47, ZEC 21, XMR 19, ATOM 17), and the window means range from −0.04 to +0.54 usual moves (w10 31 cases, w17 62 cases). No per-coin gap correlation reached 0.2 in size (−0.18 to +0.13).

## Ideas
- No ideas: In falling agitated markets on these bars, no situation I examined graded a later fall. The nearness to the month's high, recent returns, range, close location, the swing ratio, weekday and window all failed (F2, F4). The regime itself drifted upward against the short side (F1, F3), so nothing supports a short idea on this theme beyond chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
