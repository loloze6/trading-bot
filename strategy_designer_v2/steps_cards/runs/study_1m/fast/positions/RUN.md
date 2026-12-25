# Direction 14: `positions`, who holds what (started 2026-12-24, 01:40 Paris)

Question: do the number of open contracts, the share of accounts long, and the swing options expect say where the price goes in the next 4 hours to 5 days?
**Years: 2022-01-01 to 2024-12-31 choose (rule 18). Nothing after 2024-12-31 is fetched by any script here.** Same session as direction 6 (events).

## Rules and ideas, committed before any price was put beside this data
**Data.** Binance's archive, a row every 5 minutes (`fetch_metrics.py`): a row counts 10 minutes after its stamp, and dies after 70. Deribit's volatility index, hourly closes. Whether Binance filled in or corrected rows later cannot be seen.
It is Binance's crowd; the bot trades Kraken: a signal, not a price it can have.
**Usual** = the coin's own last 30 days (at least 20). "z of a change" = the change over its usual swing; "z of a level" = distance to its 30-day mean over its usual swing.
**Position** = the last signal, kept for its length, a newer one replaces it; size 1. Ranks: once a day at 00:00 UTC, long the third at one end, short the third at the other, at least 9 coins.
**Judge.** `fast.py`, hourly bars, `panel("1h", late=True)`: 25 coins, Kraken's prices, 9.5 bps, funding. **Bar for 21 variants: t 2.9; still earning one hour late; Sharpe above 0 in each of 2022, 2023, 2024.**
A variant that passes is then shown on Binance's own perpetual prices, on the 25 perpetuals most traded at the time (dead ones in; needs Sharpe 0.5 and a gain an hour late), its neighbours a third shorter and longer, at double cost.

| # | Name | Rule | Way, and why |
|---|---|---|---|
| 1-3 | new_4, new_24, new_72 | over 4, 24, 72 h: price moved by z over 1 either way AND open contracts rose by z over 1; kept as long | **follow the move**: new money pays to take that side |
| 4-6 | closing_4, _24, _72 | the same move, open contracts FELL by z over 1 | **against the move**: it was made by people leaving, not arriving |
| 7, 8 | crowd_24, crowd_120 | share of all accounts long, z of its level over 2 (either way); kept 24, 120 h | **against the crowd**: small accounts are late |
| 9 | crowd_rank | the same z ranked across coins, daily | long the least crowded, short the most |
| 10, 11 | large_24, large_120 | large accounts' long share by size less all accounts' share (logs), z over 2; kept 24, 120 h | **with the large** |
| 12 | large_rank | the same z ranked across coins, daily | long where the large are longer than the small |
| 13-15 | forced_1_4, forced_1_24, forced_4_24 | open contracts fall by z over 4 within 1 h (kept 4, 24 h) or 4 h (kept 24 h) | **against the price's move of those hours**: forced closures push it too far |
| 16 | full | value of open contracts, z of its level over 2, and price up over 30 days | short 120 h: too many borrowed longs |
| 17 | fear_jump | BTC's volatility index up by z over 2 in 24 h | long every coin 24 h: fear overshoots |
| 18 | fear_paid | index less BTC's own swing of the last 30 days, above its middle value of the last 180 days | long every coin while it lasts: protection is dear, those who bear the risk are paid |
| 19 | high_alone | close at a 20-day high: long until a 10-day low; the mirror for shorts | the plain entry, to compare |
| 20 | high_new | 19, entered only if open contracts rose over the last 5 days | new money confirms |
| 21 | high_uncrowded | 19, entered only if the crowd's long share is under its 30-day mean (for a long; above, for a short) | nobody is in yet |

**Expected:** most fail on cost; the best chances are forced closures and the crowd ranks. Known beforehand from this study: falls stopped coming back enough after 2021, so 13 to 15 may fail too; 19 is close to what the bot holds.

## First table (2022 to 2024): 2 of 21 pass the bar; `tables/ideas.json`
| Idea | Sharpe | t | 2022, 2023, 2024 | An hour late | bps a trade after costs |
|---|---|---|---|---|---|
| **large_24** | 1.94 | 3.36 | 0.96, 2.42, 2.16 | 1.85 | +87 |
| **crowd_24** | 1.69 | 2.93 | 1.69, 1.95, 1.62 | 1.43 | +82 |
| large_120, crowd_120 | 1.65, 1.54 | 2.86, 2.66 | above 0 | 1.53, 1.42 | +186 |
| the 17 others | -2.50 to 0.78 | under 1.4 | | | |

The large accounts' share is on file for only 19 of 100 hours of 2022 (`tables/coverage.json`): that year says little for large_24.

## What the two must stand, written before it is run (no new variant; nothing here may replace them)
1. **Is it only the price?** The crowd sells what rises, so "against the crowd" may be plain trend following. The twin: the same rule on the price itself (z of the price's level over 2, kept 24 h, following). The idea says something of its own only if its
   daily result, with the twin's and the bot's taken out (a straight line through the days), still earns with **t 2 or more**; and if, on the hours when the price's z is under 1 either way, it still earns after costs.
2. **On Binance's own perpetual prices**, same 25 coins; and **on the 25 perpetuals most traded over the 30 days before, dead ones in**: Sharpe 0.5 or more and a gain an hour late.
3. Neighbours (every length a third shorter, a third longer; threshold 1.5 and 2.5), double cost, without its 20 best days: shown; most must earn.
4. The two against each other: if their days move together by 0.6 or more they are one bet, and only the better on test 2's list goes on.
Expected: a good part is the price's trend.

## Results of these tests on our 25 coins (`tables/stands_ours.json`, `tables/where.json`): **both FAIL test 1**, by its second half
| | large_24 | crowd_24 |
|---|---|---|
| Same side as the price's trend, of 100 hours when both speak | 87 | 69 |
| 1a. Left once the twin and the bot are taken out: t (2 asked) | 2.99 | 3.58 |
| 1b. **While the price is ordinary (z under 1), Sharpe after costs (above 0 asked)** | **-0.06** | **-0.43** |
| 2a. On Binance's perpetual prices: Sharpe, an hour late | 1.98, 1.97 | 1.65, 1.53 |
| 3. Four neighbours, Sharpe | 1.47 to 1.85 | 1.04 to 1.67 |
| Double cost; without its 20 best days | 1.52; 0.61 | 1.30; 0.41 |
| 4. The two against each other | link 0.48: two bets by the rule (0.6) | |

- The price twin alone earns Sharpe 0.69 (t 1.19): the crowd's figures add something to the trend, they do not stand without it. 1b also pays for going in and out with the price's state, but before costs the longs there are only 2 and 12 bps a day above the market.
- **All the gain is in the longs** (+178 and +162 bps a trade; shorts -31 and -22), and 2023 and 2024 rose. With the market's own days taken out as well: t 3.21 and 3.98; the shorts alone 0.34 and 1.56.
- The rule stands as written: neither is a candidate. Test 2 on the coins most traded at the time is still run and shown.
**Two faults of mine, found and fixed here:** "same side as the twin" first read 18 of 100, because hours without a price were counted as signals; and the first t by state averaged inside each day, which is wrong when leaving the state depends on the move.
No Sharpe, t of an idea or gain changed.

## Coins against coins, written before its result (asked by the study session; 4 variants, 25 in all, bar t 2.9)
Question: what do the two figures say once the market's rise is taken out? (The bot is largely one bet, that coins rise; so were the longs above.) Known: the daily thirds of ideas 9 and 12 did this on our 25 coins and lost after costs
(Sharpe -0.35 and -0.32), 0.84 and 0.72 before them. New here: slower, and on the coins of the time.
- **Rule.** Every hour the coins are ranked by the same z as before; long the third at one end, short the third at the other, equal money on both sides; the position is the average of the last H hours' thirds, H = 24 or 120.
  `pair_crowd_24, _120`: long where the crowd is least long, short where it is most. `pair_large_24, _120`: long where the large accounts are longest against all accounts, short where they are least.
- **Judged on the 25 perpetuals most traded at the time**, dead ones in, Binance's prices and funding, 9.5 bps on every side: t 2.9; above 0 an hour late; above 0 in each of 2022, 2023, 2024. A coin that leaves the list is sold as its hours run out.
- **And on our 25 coins** (Kraken's prices): Sharpe 0.5 or more.
- **Ordinary-state test, kept:** ranking only the coins whose own price z is under 1 either way (9 at least): Sharpe above 0 after costs.
- **Marks, shown:** its gain in the months when the 25 coins fell; the same at double cost; the hourly trades that keep positions equal, charged; what is left once the market, the price's own ranks (same rule on the price's z) and the bot are taken out.
- Large accounts: on file for 19 of 100 hours of 2022; that year is said, not hidden.
Expected: gains before costs, half or more eaten; 120 h better than 24 h; no pass.

## Result: coins against coins, **none of the 4 passes** (`tables/pairs.json`)
After costs and funding. "Own" = t of what is left once the market, the price's own ranks and the bot are taken out.
| | t (2.9 asked) | Sharpe; 2022, 2023, 2024 | An hour late | Our 25 (0.5 asked) | Ordinary coins only (above 0) | A month when coins fell / rose | Own | Fails on |
|---|---|---|---|---|---|---|---|---|
| pair_crowd_24 | 2.10 | 1.21; 0.63, 1.71, 1.37 | 1.17 | 0.27 | -0.76 | +0.39 % / +2.81 % | 0.97 | t, ours, ordinary |
| **pair_crowd_120** | **2.65** | 1.53; 1.48, 1.21, 1.84 | 1.51 | 1.07 | 0.08 | **-0.18 % / +3.57 %** | 2.07 | **t** |
| pair_large_24 | 1.74 | 1.00; 0.45, 1.87, 0.58 | 0.97 | -0.03 | -0.18 | -0.10 % / +2.41 % | 1.09 | t, ours, ordinary |
| pair_large_120 | 1.62 | 0.93; 1.49, 1.30, 0.64 | 0.91 | 0.97 | -0.22 | -0.39 % / +2.18 % | 1.04 | t, ordinary |

- **It does not earn when coins fall** (20 months of 36 on this list): nothing, against 2 to 4 % in the months they rose. Equal money on both sides does not make it another bet: the coins it buys are those that lead a rise.
- Part of it is the price again: the same ranks on the price's z alone give Sharpe 0.89 (24 h) and 0.72 (120 h).
- pair_crowd_120 is the nearest: 14 % of the account traded a day, 38 bps a dollar traded, Sharpe 1.10 at double cost, 1.23 with the trades that keep positions equal, 0.46 without its 20 best days; 0.076 % a day at a 20 % fall, 3.8 % of the way to 2 %.
  It misses its bar and is the best of 4 (and of 25): not a candidate.

**The two first ideas on the coins most traded at the time** (test 2, for information; 38 of 100 members are ours): crowd_24 Sharpe 1.95 (t 3.38; 2.42, 2.26, 1.28), an hour late 1.81; large_24 1.72 (t 2.97), 1.56. On the coins that are not ours: 1.66 and 1.21.
Ordinary-state test there: -0.20 and 0.37. The test was written for our 25 coins and failed there: this does not undo it. The effect is therefore not made by our choice of coins; what is doubtful is that it is anything but a better way to follow rises.

**Can the bot read this at all?** Not shown. Binance's live service refuses this host; its archive gives a day's file only afterwards. A use would first need the same figures live, at an hour's delay at most. Kraken has its own counts (from 2023-05-31), of other accounts and few of them (its card).

## State and count
**25 variants of 30 at most; no candidate; no reading asked; nothing after 2024-12-31 fetched.**
| Aspect | Measured | Not measured |
|---|---|---|
| Figure | open contracts, all accounts' and large accounts' side, options' swing (BTC) | buyers' share of trades from the same files; Kraken's own counts; ETH's options index |
| Use | alone, on 20-day highs, coins against coins | as a condition on the bot's own bets (one reason to try: the crowd's side adds to the trend, and the bot follows trends; but it is the same bet on rises) |
| Time | 4 h to 5 days | weeks |

## The hole of 2022 (written 2026-12-25, before the rerun)
Binance's monthly files miss 2022-02-26 to 28 and 2022-04-01 and 02 for 48 perpetuals. `universe.py` asks for 30 days of volume without a gap, so each of these coins left the list of the 25 most traded for a month after each hole:
from 2022-02-26 to 05-16, on 68 days of 1,096, about 10 coins of 25 were not the right ones (LUNA, SOL, XRP, FTM, SAND, NEAR, WAVES were out). Our own 25 coins (Kraken's prices) are not touched. The lists by quarter of `moving/` do not change.
Now `fetch_perps.py holes`, then `stands.py time` and `pairs.py` again; nothing else changes. **Expected:** no verdict moves; Sharpe of the whole within 0.3 of the first, 2022 within 0.8.

**Result (2026-12-25).** The first file gives `pairs.json` back exactly. With the hole filled, on the coins of the time:
| | First | Now |
|---|---|---|
| crowd_24: Sharpe (t); 2022 | 1.95 (3.38); 2.42 | 1.92 (3.33); 2.34 |
| large_24: Sharpe (t) | 1.72 (2.97) | the same |
| pair_crowd_24: t; Sharpe; 2022 | 2.10; 1.21; 0.63 | 2.58; 1.49; 1.41: still fails on t, ours, ordinary |
| **pair_crowd_120: t (2.9 asked); Sharpe; 2022** | 2.65; 1.53; 1.48 | **2.93**; 1.69; 1.95 |
| pair_crowd_120, ordinary coins; a month when coins fell / rose | 0.08; -0.18 % / +3.57 % | 0.14; **+0.13 % (0.2 errors)** / +3.57 % |
| pair_large_24, _120 | 1.74, 1.62 | the same (their figure is hardly on file in 2022) |
- **My expectation was wrong: one verdict moves.** pair_crowd_120 now meets every mark written for it, by 0.03 of t.
- **Read after the result, no new rule: it stands on very little.** Without LUNA t is 2.72; without the single day of 12 May 2022 (LUNA's collapse, traded here at 9.5 bps, which nobody got) 2.85. The gain over the first run is April 2022 (+7 % of the account), and WAVES is the largest coin of those weeks. It remains the best of 25 tries, and without its 20 best days its Sharpe is 0.63.
- What A4 says stands: it earns when coins rise, and nothing that can be told from 0 when they fall. A35 (crowd_long) found the crowd's sign weaker since 2024 and failing on 15 other coins at 24 h.
- **I do not call it a candidate.** Whether it deserves the days after 2024 is for the study session; no such day was read here.
