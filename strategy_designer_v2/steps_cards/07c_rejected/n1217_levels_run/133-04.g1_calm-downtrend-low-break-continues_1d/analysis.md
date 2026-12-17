---
line: 7.c no effect
backtest: 133-04.g1_calm-downtrend-low-break-continues_1d
idea tested: 133-04.g1_calm-downtrend-low-break-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4475 USD
---
## Findings
- **F1:** In falling calm, a close below a 90-day bounced-from low did keep falling: on the non-overlapping grid, the unusual move after the break was -2.40 % over 5 days (t -2.41), -4.53 % over 10 days (t -2.40) and -8.40 % over 20 days (t -2.13). That is a short gain of about 7 times the 0.33 % cost of a trade at 5 days, so the theme's move exists where the test looked, but the test did not catch it.
- **F2:** The strategy's bets were mostly not fresh breaks. Of 261 case-like bets in the explore half, the close had been under the low for a median of 5 days, only 13 % came on the day of the break, and 23 % had no broken low at all. These bets gained only +1.16 % short over 5 days (t 1.44), but +3.41 % short over 10 days (t 3.25, 253 cases on 188 days).
- **F3:** Sizing by depth points the wrong way. Grid breaks gave -3.11 % over 5 days for the shallowest third (t -2.35), -3.01 % for the middle third (t -2.95) and -1.10 % for the deepest third (t -0.55). By forecast size, the most extreme bets (forecast below -10) gave -0.64 % (t -0.46), against -2.94 % (t -2.24) for the mildest (-3 to 0).
- **F4:** Fresh breaks continue, stale ones much less. Over 5 days the move was -3.46 % on the day the close went under (t -1.83, 42 cases) and -4.09 % one to three days after (t -1.92; -8.94 % over 10 days, t -2.80). It was only -0.93 % (t -0.67) four to ten days after and -1.26 % (t -0.92) later still.
- **F5:** A level bounced from more often breaks into a larger continuation, as the brief says, at least from one bounce to two. In falling calm, a level with one nearby swing low gave -1.90 % over 5 days (t -1.47, 103 cases), and one with two gave -3.14 % (t -2.48; -5.85 % over 10 days, t -3.12). Across all falling markets, one bounce gave -0.27 % (t -0.25), two -2.21 % (t -2.01) and three or more -2.43 % (t -1.40).
- **F6:** The continuation lives in calm markets and turns around in agitated falling ones. Breaks went on in rising calm (-5.56 % over 10 days, t -2.40) and weakly in choppy calm (-3.18 %, t -1.22). In falling agitated they rose instead (+2.09 % over 5 days, t 1.16; +5.20 % over 10 days, t 1.09).
- **F7:** Within falling calm, the 5-day continuation held on every coin, strongest on ETH (-4.99 %, t -3.43). It was carried by 2018 (-3.89 %, t -2.07) and 2019 (-2.49 %, t -2.14), and was small and positive in 2016 (+2.67 %, 7 cases) and 2020 (+2.73 %, 10 cases).

## Ideas
- `133-04.g1.c1_fresh-low-break-continues` (from F1, F2, F3, F4, F7): In a falling, calm market, when a coin closes below a low it had bounced from within the past 90 days, it keeps falling over the next 5 days, and the fewer days since its close first went below that low, the larger the further fall.
- `133-04.g1.c2_much-tested-low-break-continues` (from F1, F2, F5): In a falling, calm market, when a coin closes below a low it had bounced from within the past 90 days, it keeps falling over the next 10 days, and the more times the price had bounced near that low before, the larger the further fall.
- `133-04.g1.c3_calm-market-tested-low-breaks` (from F5, F6): In a calm market, when a coin closes below a low it had bounced from within the past 90 days, it keeps falling over the next 10 days, and the more times the price had bounced near that low before, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
