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

## What a trade costs in the shared falls (at_falls.py, .md, _by_coin.csv; 2026-12-24)
Asked by the study session for facts A23 and B26. List "design" of `falls/`, 103 moments from 2022-04, all the live coins Kraken Futures had (22 a moment), bought one hour after, sold 24 h later, 20 s late, against the same coin and hour on an ordinary day of the same year. 2,287 coin-moments; 173 without a book (coin not listed or empty), 1 not served.
| bps a side, fee in, 250 USD | purchase | sale | ordinary | in and out / ordinary | more than ordinary, in and out | net gain a fall (error) |
|---|---|---|---|---|---|---|
| Agitated half, 36 moments, without the crash hour | 14.0 | 11.4 | 10.9 | 1.16 ± 0.05 | 3.6 | **+335 (75)** |
| The other half, 66 | 10.4 | 10.6 | 10.3 | 1.02 ± 0.03 | 0.5 | -3 (57) |
| Agitated half WITH the crash hour, 37 | 49.1 | 11.4 | 10.9 | 2.77 ± 1.55 | 38.7 | +306 (78) |
At 2,500 USD: 16.5, 13.1, 12.7 (1.16); net +330 (75).
- **The ordinary cost flatters the agitated half a little, and it does not matter:** 3.6 bps of 362 before costs.
- **One hour is another world:** 2025-10-10 22:00. The purchase costs 13 % of the price on average (bitcoin 0.07 %, Solana 0.4 %, Curve 55 %, The Graph 116 %): the book is empty. Bought at any price, that fall alone loses 7 %; it takes a tenth of the half's gain. This result was split off after it was seen; both are shown. The bot's order type would not have protected it: Kraken counts its 1 % from the best price of the other side, not from the mark, and in that hour market orders were filled up to 19 % away (`queue/market_orders.py`, read by the study session). A bot that bought falls by the hour would need a limit against the mark.
- **By coin, purchase in the agitated half** (crash hour out): bitcoin 6.7, Ethereum 7.0, XRP 10.4, Litecoin 10.7, Dogecoin 11.0, Chainlink 11.1, Solana 11.9; dearest The Graph 20.6, Aave 19.3, Algorand 18.2, Lido 18.1, Near 17.0. Worst rises over their ordinary cost: Aave 1.50, Uniswap 1.49, Solana 1.46.
- **The six cheap ones (BTC ETH XRP SOL LTC LINK) keep most of it:** +253 (60) before funding, up 78 times of 100, against +336 (75) and 81 for all, +371 (86) for the others: what the dear coins cost more (about 10 bps) is far less than what they bring back more.
- Not seen: others buying at the same second; how far the price runs before the order is there. B26's split was named after these years were read: this proves the cost, not the gain.
