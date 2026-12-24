# Direction 18, spread: the true cost of a trade on Kraken Futures (2026-12-24, done)
Question: is the 9.5 bps a side we charge right, each year and each coin, and was the past dearer? A cost only: no gain is computed.

**Answer.** Right for orders of 250 USD in 2024, 2025 and 2026. Too low in 2022 and 2023. For orders of 2,500 USD, too low in every year. A few thin coins are dearer than 9.5 in every year.

| Cost a side, bps, 5 bps fee included, +20 s, coins weighted as the bot trades | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| 250 USD | 14.6 | 12.9 | 9.5 | 8.6 | 9.6 |
| 2,500 USD | 16.4 | 14.5 | 11.7 | 10.8 | 12.9 |
| the bot's bill for costs against what we charge, 250 USD | +50 % | +33 % | 0 | -10 % | 0 |
| 2,500 USD (after the correction below) | +63 % | +46 % | +24 % | +14 % | +35 % |

- One error: 0.1 to 0.4 bps, 0.8 for 2,500 USD in 2026. Waiting +1 or +5 minutes changes little (0.8 at most at 250 USD). Midnight is not dearer than the other hours by more than 0.6.
- Expected before: 2022 12 to 20 (yes), 2023 10 to 12 (dearer: 12.9), 2024 about 8 (dearer: 9.5), 2025-26 8 to 9 (8.6 and 9.6).

Coins above 9.5 by more than 2 errors, 250 USD (all coins: by_coin.csv):
- 2022: 16 of 19: LTC, BCH, ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, ZEC, XMR, CRV, AAVE, FIL, GRT, DOGE
- 2023: 17 of 23: ADA, ATOM, ALGO, TRX, DOT, AVAX, NEAR, SUI, ZEC, XMR, CRV, AAVE, INJ, LDO, FIL, GRT, PEPE
- 2024: 8 of 25: ALGO, TRX, ZEC, XMR, LDO, ONDO, GRT, TAO
- 2025: 4 of 25: ALGO, ZEC, LDO, GRT
- 2026: 8 of 25: ATOM, ALGO, XMR, INJ, LDO, ONDO, FIL, GRT

## At the moments the bot really trades (at_trades.py, rule before the result)
5,300 of the bot's own orders (net of its strategies, their hour, their side), drawn by money traded, each beside the same coin at the same hour on a random day of the same year.

| Bps a side, bot's moments / random | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| 250 USD | 12.9 / 12.7 | 13.4 / 13.1 | 9.7 / 9.6 | 8.6 / 8.8 | 9.1 / 9.0 |
| ratio | 1.02 ± 0.03 | 1.02 ± 0.03 | 1.01 ± 0.02 | 0.97 ± 0.04 | 1.02 ± 0.04 |
| 2,500 USD, ratio | 1.01 ± 0.03 | 1.01 ± 0.03 | 1.02 ± 0.02 | 0.98 ± 0.05 | 1.01 ± 0.04 |

**The bot's moments are not dearer: the rule (over 1.1) is met in no year, the random table stands.** Expected 1.05 to 1.15: wrong. Same for midnight and other hours, purchases and sales (0.95 to 1.07); the side it trades is not thinner (0.2 bps at most).
- Pairs read: 1,130 of 1,500 in 2022 (the other coins had no book yet, on one of the two days), 1,473 in 2023, all in 2024 and 2026, 397 of 400 in 2025 (3 minutes Kraken's server could not serve).
- Not in the draw: the hourly orders of ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE (17 % of the money; their records do not hold them). Not in the cost: the run of the price in the 20 seconds before the order leaves (fast/delay).
- The levels differ from the first table (2022: 12.9 against 14.6) because the coins drawn differ: these are net orders, without those hourly ones, and only coins already listed. Use the ratio, not these levels.
- For whoever uses bot_positions files for hours: a daily trade in the row of day D is done at 00:00 of D+1.

## Can the rebuilt books be believed?
- December 2026, 510 live books: 3.63 bps against 3.61 live (check.json).
- Past years, 300 moments a year, 15 minutes each way in place of 60 seconds (check_past.py, rule before the result: within 1 bp for 250 USD). All pass: -0.30 ± 0.54 in 2022, -0.25 ± 0.08 in 2023, -0.07 or less after. For 2,500 USD the first table is about 0.65 too high in 2022 and 2023, 0.1 after.
- Dead orders the history never ends ("ghosts"), mostly 2022: counting every order gives 13.6 there, only the ones proved alive 14.4, the table's method 14.7 (these 300 moments, coins equal).
- Trades feed: of the resting orders later hit, 0 to 4 of 100 had a better price than the rebuilt best, on 0 to 9 of 100 moments, by 2 to 6 bps: small. The narrow book misses 60 to 75 of 100 of them, nearly all behind the best price: this matters for big orders, not for 250 USD.

## What is not checked
- The fee: 5 bps is today's first level; no page of 2022 or 2023 was found.
- 2025 and 2026 rest on 4 days each in the first table (about 400 of the bot's orders each in the second).
- January to March 2022: this market did not exist; the bot's bill uses the year's cost for them.
- The bot's bill reads turnover only (bot_positions_from_2022.csv.gz, columns day, coin, traded); nothing was chosen on it.

## Files
book.py (rebuild, live check) · sample.py (sample, tables) -> sample.json, by_coin.csv · check_past.py -> check_past.json · drag.py -> drag.json · at_trades.py -> at_trades.json, at_trades_by_coin.csv. Raw rows outside git: /root/spread.
## Next
Nothing open here except the fee of 2022 and 2023, if an old fee page can be found.
