---
line: 7.e profitable but not proven
backtest: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d
idea tested: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4557 USD
---
## Findings
- **F1:** The tested forecast does not measure the idea as written. The forecast rescales the 5-day move against its own past 61 values, which is exactly "judging each week against the coin's own recent weeks" that the idea rejects. Its slope t was 1.03 (step 5). On the explore grid in rising calm, the unstandardised move (5-day return over the 60-day daily swing × √5) predicts the coin's excess forward return with slope t 3.95 at 5 days (116 cases), 5.83 at 10 days (60 cases) and 3.70 at 20 days (31 cases).
- **F2:** The relation sits mostly in the strongest scaled weeks.
- **F3:** Mostly timing in the top forecast bucket carries the book, not the market's rise.
- **F4:** The gain is concentrated in a few days, trades, coins and periods.
- **F5:** The brief's own footprint barely predicts.
- **F6:** The idea's measured size is negative, smaller than a trade costs, and the book only beats holding through its largest-signal days.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `107-02.e1.e1.e1.e1.e1_calm-large-scaled-week-continues` (from F1, F2, F3, F5): In a rising, calm market, the larger a coin's rise over the last 5 days measured in units of its own usual daily swing over the past two months (not against its own recent weeks), the more it rises over the next 10 days. The follow-through grows fastest among the largest rises, those well above one usual swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
