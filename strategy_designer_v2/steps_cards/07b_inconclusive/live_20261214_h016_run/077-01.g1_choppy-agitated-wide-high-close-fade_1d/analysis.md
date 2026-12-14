---
line: 7.b inconclusive
backtest: 077-01.g1_choppy-agitated-wide-high-close-fade_1d
idea tested: 077-01.g1_choppy-agitated-wide-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2527 USD
---
## Findings
- **F1:** In the explore half the tested cases (forecast ≤ −2, choppy agitated) lean the way the idea predicts but stay below the bar. The short's next-day gain against drift averages +0.95 % over 96 cases on 85 days, with a by-day t of 1.40. This matches step 5's full result: +0.46 %, t 1.13, 224 case days.
- **F2:** The effect is spent within one day, as the brief says. The same cases give a mean short gain against drift of −0.21 % (t −0.25) over 2 days, −0.06 % (t −0.05) over 3 days and −0.05 % (t −0.03) over 5 days. Measuring at the plan's 1-day horizon was the right place.
- **F3:** Among all wide days of the regime, the next day's move reverses the close's place in the range on both sides, as the brief claims:
- **F4:** The gain is not concentrated in any part of the data that a narrower idea could target:
- **F5:** The grading inside the cases is not monotone. By forecast quartile the gains run +0.17 % for the strongest, then +1.49 %, +1.41 %, and +0.72 % for the weakest, on about 24 cases each. Step 5's supporting check passed only narrowly, with upper minus lower at +0.37 %. Splitting the cases further would leave too few for any test.
- **F6:** The record holds far fewer cases than the idea's data allows:
- **F7:** Even if confirmed, this idea's size leaves a short book little room. The total move per case is +0.30 %, 1.0 times the 0.31 % cost of a trade, and the unusual move is +0.45 % (t 1.01, strength 0.088). This matches step 6's Sharpe of −0.15 and mean of −3.33 bps per day in a position.

## Ideas
- `077-01.g1.b1_wide-high-close-fade-more-coins` (from F1, F2, F3, F4, F6): In a choppy, agitated market, a wide day that closes near its high is followed by a fall over the next day, larger the wider the day's range against its 30-day swing and the nearer the close sits to the high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
