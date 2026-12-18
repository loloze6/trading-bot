---
line: 7.d confirmed, not profitable
backtest: 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days_1d
idea tested: 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4534 USD
---
## Findings
- **F1:** The book fails Calmar (0.12 against 0.75) because it earns too little for its falls. It took only 12 trades over the explore half, all in w8, w9 and w12. The trades were profitable: mean short return +12.3 %, median +10.3 %, mean 20-day coin move -12.1 %. But the positions were small (mean allocation -0.44) and the book held a position on 21 % of its regime days. Against that, the deepest fall was -10.2 %, a 142-day stretch in w9 during which the coins fell 36.9 %. The other deep falls were short squeezes of 1 to 5 days in which the coins rose 8 % to 19 % (-7.7 %, -6.6 %, -5.5 %). So the falls come from brief rallies against a book that is out most of the time and small when it is in.
- **F2:** The sharpness of the first fall carries the effect, not the depth of the slide. Trades are split into thirds by the fall day's move in usual daily moves:
- **F3:** The losing trades come after the coin had already fallen a long way. By the coin's prior 60-day return:
- **F4:** A mild prior decline is not an effect of its own. On the 20-bar grid of falling-calm bars without the signal, the coin's next 20 days were:
- **F5:** Small positions lost. The third of trades with the smallest allocation (-0.25 to -0.13) earned -4.0 %, with 25 % of trades winning and an adverse excursion of 10.8 %. The two larger thirds earned +6.8 % and +34.1 %. The slide-based sizing put little money where the moves were.

## Ideas
- `134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide` (from F1, F2, F5): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and is not followed by a rebound within two days, the sharper that one-day fall (measured in usual daily moves), the larger the coin's fall over the next twenty days.
- `134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further` (from F1, F3, F4): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the lower the coin's close two days later sits against the fall day's close (in usual daily moves), the larger the coin's fall over the next twenty days. The less the coin had already fallen over the preceding sixty days, the larger that fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
