---
line: 7.g patterns
backtest: 134-01.g1.g1.g1.b1_calm-slide-on-more-coins_1d
idea tested: 134-01.g1.g1.g1.b1_calm-slide-on-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5899 USD
---
## Findings
- **F1:** The tested idea's effect lives in falling calm only. After a sharp fall (two days back at or below −2 usual daily moves) followed by a two-day slide, the 10-day short excess is +11.6 % (t 3.07, 15 gridded cases on 11 days) in falling calm. The same situation gives +3.7 % (t 1.19, 4 cases) in choppy calm and +1.8 % (t 0.39, 5 cases) in rising calm.
- **F2:** The brief's own control holds in falling calm. A sharp fall followed by a bounce gives +0.3 % (t 0.24, 18 cases on 13 days), against +11.6 % after a slide. In the years where it can be read, the sharp-fall-then-slide case is positive: 2018 +13.4 % (t 2.53, 10 cases), 2019 +4.6 % (t 1.15, 6 cases), 2021 +3.2 % (t 1.51, 5 cases).
- **F3:** The brief says a two-day slide without a sharp fall carries no decline, but in calm markets it does. With a two-day return at or below −1 usual daily moves and no sharp fall, the 10-day short excess is positive in every trend:
- **F4:** In calm markets the 10-day short excess rises with the depth of the two-day slide, on all calm bars gridded every 10 days. One caveat applies: calm bars underperform the coin's average everywhere (raw 10-day excess −1 % to −4 % across today's z bins), and that drift accounts for about +2 % of every bin. The bins:
- **F5:** In agitated markets the same two-day slide is followed by a rise, not a fall. Slide at or below −2: short excess −10.7 % (t −2.46, 18 cases). With no sharp fall, choppy agitated gives −10.0 % (t −2.12, 23 cases) and falling agitated −13.2 % (t −2.22, 14 cases). By year it is unstable: 2021 −9.6 % (t −2.44), but 2018 +12.0 % and 2019 +9.6 %. The falling-agitated and choppy-agitated long cells of the map already hold such rebounds.
- **F6:** In rising agitated, a sharp fall that bounced was followed by a further rise: short excess −19.6 % (t −2.38). This rests on only 8 cases on 7 days, too few to stand out among the many angles read.

## Ideas
- `134-01.g1.g1.g1.b1.g1_falling-calm-failed-rebound` (from F1, F2): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-01.g1.g1.g1.b1.g2_calm-two-day-slide-continues` (from F3, F4): In a calm market, the further a coin's close sits below its close two days earlier, measured in usual daily moves, the larger its fall over the next ten days, whether or not a sharp one-day fall came before.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
