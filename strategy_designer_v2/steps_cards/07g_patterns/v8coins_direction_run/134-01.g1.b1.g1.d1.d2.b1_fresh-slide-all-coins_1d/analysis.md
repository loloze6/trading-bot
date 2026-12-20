---
line: 7.g patterns
backtest: 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d
idea tested: 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4199 USD
---
## Findings
- **F1:** In calm markets, a two-day fall of more than one usual daily move with no sharp fall two days earlier was followed by returns below the coin's normal drift: −3.32 % over the next 5 days (t −3.13, 76 non-overlapping cases) and −5.14 % over the next 10 days (t −2.53, 43 cases), against −0.59 % (t −1.13, 393 cases) and −1.75 % (t −1.62, 191 cases) for the other calm cases.
- **F2:** The tested situation, a sharp fall then a further slide in a calm market, is almost absent from a non-overlapping grid: 3 cases at 5 days and 3 at 10 days. In falling calm, none of the possible gradings tracked the 20-day excess: slide rho +0.03 (46 cases), z1 rho +0.03, prior 60-day return rho +0.14 (30 cases, p 0.46). So neither the slide grading nor the "younger decline" discount shows in the bars, which matches step 5's failed supporting check.
- **F3:** Calm regimes as a whole lagged the coin's drift over 20 days, and agitated regimes ran above it. Choppy calm was −7.3 % (t −2.43, 37 cases), rising calm −6.4 % (t −1.36, 29) and falling calm −3.0 % (t −1.06, 54). Choppy agitated was +8.4 %, falling agitated +6.5 % and rising agitated +4.4 % (all t under 1.2).
- **F4:** The book earned on falling coins, but its gain was carried by a few large trades. On 246 coin-days in a position, the book averaged +0.71 % a day while the coin averaged −0.67 %, and the coin fell on 55.7 % of those days. XMR's 9 trades averaged +13.2 % with a median of −1.3 %, and LTC's 12 averaged +9.2 % with a median of +3.8 %. This lumpiness fits the failed Calmar of 0.30.
- **F5:** In choppy agitated markets, a deeper two-day fall (in usual moves) was followed by a larger rise. Spearman rho was −0.27 at 5 days (77 cases, p 0.018), −0.38 at 10 days (37, p 0.021) and −0.53 at 20 days (18, p 0.023). This rebound already sits in the map's choppy agitated long cell (four wide-day/low-close rebound books), and with the many angles looked at, a p near 0.02 does not stand out. No idea is drawn from it.
- **F6:** Weekday effects looked consistent but do not stand out among the many angles tried. Cases starting on a Saturday close lagged drift by −1.9 % at 5 days (t −2.08), −5.4 % at 10 days (t −2.55) and −9.3 % at 20 days (t −2.15). No idea is drawn from it.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-01.g1.b1.g1.d1.d2.b1.g1_calm-two-day-slide-continues` (from F1, F2, F3): In a calm market, after a coin falls over two days, the deeper that two-day fall measured in its usual daily moves, the larger the coin's fall over the next five to ten days, whether or not a sharp one-day fall came before it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
