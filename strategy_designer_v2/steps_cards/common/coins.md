# Coins: the universe, the categories, the final draw

(Shared definition, read by `data_use.md`. Written 2026-11-26, the operator's go on `data_use.md`'s design; the research
draw among drawable coins, 2026-11-27, next steps A12; the second final draw, 2026-12-18 (session E of the night; in `coins.py`
on the working branch since `d1b2996c5e7`). Code: `common/coins.py`.)

## Business objective, one question
**Which coins may the research, the portfolio and the final test use, so that every kind of crypto is represented and
no person picks the coins?**

## The universe: three rules, applied in this order, once per final draw
1. **Kraken trades it against USD**, with its daily file in `trading-bot/local_data/` (39 coins on 2026-11-26).
2. **At least 3 years of daily data** at the draw (the coin's first day on or before the draw date minus 3 years).
3. **Liquid enough to trade:** its median daily traded value (close × volume) over the 12 months before the draw is
   at least **100,000 USD**. Why this number: the backtest's cost is estimated for a 10,000 USD order (topic 38); an
   order should stay under a tenth of a typical day's trading.

Left out on 2026-11-26 by rule 3: STORJ (14k USD a day), OCEAN (18k), YFI (23k), SNX (33k), COMP (57k), ETC (70k), XTZ
(82k). **32 coins remain.**

## The universe's rule from 2026-11-28 (next steps A13; the operator's go, "Go for all", then "Ok, continue")
**Decided; applied in `coins.py`, the common records and the portfolio the next time the common records are rerun
anyway (postponed 2026-11-28: 2 thin coins do not justify 25 to 30 engine hours).** Applied at the draw of 2026-12-18
(below: 39 coins, `coins.py`); only the common records stay on their 25 coins (`RECORDED`, Open 3).

Why: the universe was "the coins we have a file for" (39, of which 20 asked for by the designer). The coins the work
may use are every coin that passes the rules, measured on every pair Kraken trades against USD
(`universe_measure_2026-11-28.csv`, 664 pairs; `runs/MEASURE_UNIVERSE_RUN.md`).

**A coin enters the universe when:**
1. **Kraken trades it against USD and it is a coin:** not a currency (EUR, GBP, AUD), a stablecoin or tokenised gold.
2. **Liquid enough to trade:** rule 3 above, unchanged (median daily traded value of the last 12 months at least
   100,000 USD).
3. **It can be tested:** on at least half of the check half's windows, counted as the research draw counts
   (`data_use.md`, 1.3: 7 of 14 today). This replaces "at least 3 years of daily data", which let in coins with no
   usable window (TAO, ONDO) and would let in 9 more with at most 6 (APT, ARB, CVX, ICP, JASMY, OP, QNT, SEI, TIA).
4. **A Kraken perpetual future exists** for it (the bot's venue for the short side). All 32 coins of 2026-11-26 have
   one; AKT and LUNA pass rules 1 to 3 and have none: they stay out.

**The rule decides who enters; a coin already in stays** until the next final draw (the universe is fixed between
draws). So TAO, ONDO, SUI, PEPE, NEAR, LDO (portfolio) and FET (final; a portfolio coin since 2026-12-18), which do not pass rule 3 today, stay.

**On 2026-11-28 two coins enter, both in the portfolio group: BAT and MANA** (BAT: on Kraken since 2019-08-22, 102,000
USD a day, 14 of 14 check-half windows; MANA: since 2020-12-15, 111,000 USD, 10 of 14). The final group does not
change. **Their category is an eighth one, "Applications"** (a token used inside one consumer application: BAT
advertising in a browser, MANA a game world); none of the seven fits, and every coin has one category. Consequence:
the research draw takes one coin per category, so every run draws BAT or MANA; the final group has no Applications
coin until the next final draw (at the draw of 2026-12-18 MANA became final: every run draws BAT).

## The universe at the draw of 2026-12-18: the rule of 2026-11-28, applied
The universe's rule is applied once per final draw (above). At the draw of 2026-12-18 it is the rule of 2026-11-28,
measured on the table of 2026-11-28 (`universe_measure_2026-11-28.csv`: rules 1, 2 and 4) and counted with today's
warm-up (rule 3: the regime detector's 475 days since topic 62, not the 790 of 2026-11-28); rules 2 and 4 checked again
on the day of the draw for the coins that enter (Kraken's daily candles to 2026-12-16; Kraken Futures' instruments).
**Seven coins enter** (none of them in a group before, none read by a research step):
| Coin | Category | On Kraken since | Traded a day, median 12 months (2026-11-28; at the draw) | Check-half windows testable (of 14, 475 days) | Perpetual |
|---|---|---|---|---|---|
| APT | platforms | 2022-10-19 | 225,000; 224,000 | 7 | PF_APTUSD |
| ICP | platforms (see below) | 2022-03-18 | 763,000; 773,000 | 9 | PF_ICPUSD |
| CVX | finance | 2022-03-29 | 105,000; 111,000 | 9 | PF_CVXUSD |
| JASMY | infrastructure | 2022-04-01 | 117,000; 116,000 | 9 | PF_JASMYUSD |
| QNT | infrastructure | 2022-03-29 | 309,000; 328,000 | 9 | PF_QNTUSD |
| BAT | applications | 2019-08-22 | 102,000; 102,000 | 14 | PF_BATUSD |
| MANA | applications | 2020-12-15 | 111,000; 116,000 | 13 | PF_MANAUSD |
ARB passes rules 1, 2 and 4 and has 6 testable windows: it stays out. **No coin leaves** (the rule: "a coin already in
stays"): TAO, ONDO, SUI and PEPE do not pass rule 3 today and stay (Open, 1). **The universe: 39 coins.**

**ICP's category.** Public lists put it in four (smart-contract platform, layer 1, infrastructure, AI: the table's
`cg_our7_matches`); its main use is a layer-1 blockchain that runs smart contracts: **platforms**. The draw depends on
it (Open, 2).

## The categories (one category per coin; the coin's main use, as public category lists such as CoinGecko's describe it; read on 2026-11-26, the 7 coins that entered on 2026-12-18 read then; fixed until the next draw)
| Category | Coins in the universe |
|---|---|
| Payments / store of value | BTC, LTC, XRP, XLM, BCH |
| Smart-contract platforms | ETH, ADA, ATOM, ALGO, TRX, DOT, SOL, AVAX, NEAR, SUI, APT, ICP |
| Privacy | ZEC, XMR, DASH |
| Decentralised finance | CRV, UNI, AAVE, INJ, LDO, ONDO, CVX |
| Data / infrastructure | LINK, FIL, GRT, JASMY, QNT |
| AI | FET, TAO |
| Meme | DOGE, SHIB, PEPE |
| Applications | BAT, MANA |

## The final draw
**What a final coin is:** a coin no step has used, so that the final test answers on data nobody used (`data_use.md`,
business objective). **Rule:** one coin per category, drawn at random **among the universe's coins that are in no group
yet** (neither in the portfolio group nor in a final group already used: no research step and no final test has read
them) **and have at least 4 years of data at the draw** (why 4, not the 5 first written: with 5, the AI category had no
coin left once OCEAN fell to rule 3); a category with no such coin has no final coin at this draw. Python's
`random.Random(seed)`, the seed written before the draw, the categories in the order of the table, each category's
eligible coins sorted by name, one `choice` each (`coins.py`, `final_draw`; each draw's seed and eligible coins in
`DRAWS`, so a draw can be made again). At the first draw (2026-11-26) every coin of the universe was in no group.

**After a final test (`data_use.md`, step 13):** the final group is drawn again; the used final coins join the
portfolio group.

**The draw of 2026-12-18** (seed 20261218, written before the draw, commit `5a0fdecdedf`), after v8's final test on
the group of 2026-11-26 (2026-12-02, the operator's go on 2026-12-03):
| Category | Eligible (in no group, 4 years at the draw) | Drawn |
|---|---|---|
| Payments | none | none |
| Platforms | APT, ICP | **ICP** |
| Privacy | none | none |
| Finance | CVX | **CVX** |
| Infrastructure | JASMY, QNT | **QNT** |
| AI | none | none |
| Meme | none | none |
| Applications | BAT, MANA | **MANA** |

**The final group: ICP, CVX, QNT, MANA** (4 coins: 4 of the 8 categories have no coin in no group). Used by no
research step until the final test (`data_use.md`, step 12). Redrawn only after that test, with a new seed.
**Read outside the workflow before the draw (said so the final test's reading can weigh it):** v8's books were run on
ICP and QNT in the live backtest of 2026-12-07 (`runs/F4_LIVE_BACKTEST_RUN.md`: ICP Sharpe 0.38 after costs, QNT
−0.46) and on CVX and MANA on 2026-12-17 (`runs/NIGHT_20261217_COIN_SELECTION_RUN.md` on its branch, not in the repository: the 18 venue
coins earned less than the tested ones, MANA at the 0.47 percentile). No version was built or weighed on them; a
version made of v8's books is expected to earn less on them than on the portfolio coins.

**The portfolio group: the other 35 coins:** BTC, LTC, XRP, XLM, BCH, ETH, ADA, ATOM, ALGO, TRX, DOT, SOL, AVAX, NEAR,
SUI, APT, ZEC, XMR, DASH, CRV, UNI, AAVE, INJ, LDO, ONDO, LINK, FIL, GRT, JASMY, FET, TAO, DOGE, SHIB, PEPE, BAT (the
25 of 2026-11-26, the 7 used final coins XLM, SOL, DASH, UNI, LINK, FET, SHIB, and APT, JASMY, BAT).

**The draw of 2026-11-26** (seed 20261126; used by v8's final test): eligible payments BCH, BTC, LTC, XLM, XRP;
platforms ADA, ALGO, ATOM, AVAX, DOT, ETH, NEAR, SOL, TRX; privacy DASH, XMR, ZEC; finance AAVE, CRV, INJ, LDO, UNI;
infrastructure FIL, GRT, LINK; AI FET; meme DOGE, SHIB. Drawn XLM, SOL, DASH, UNI, LINK, FET, SHIB.

## Open (for the operator)
1. **Coins that no longer pass the universe's rule** (TAO, ONDO, SUI, PEPE: 0 to 6 testable windows): the rule says "a
   coin already in stays"; kept. Taking them out would change every candidate's common record and every version's
   numbers.
2. **ICP's category:** platforms (its main use). In infrastructure, the draw gives APT, CVX, QNT, MANA; in AI, APT,
   CVX, QNT, ICP, BAT (5 coins).
3. **The common records of the 10 coins that joined the portfolio group** (XLM, SOL, DASH, UNI, LINK, FET, SHIB, APT,
   JASMY, BAT): until every candidate is rerun on them (engine time), step 9 would give a new candidate 35 coins and
   the earlier ones 25. The rerun, or step 9 kept on the 25 until it, is the operator's choice.

## The research draw, at each run
12 coins (8 until 2026-11-28: `runs/B15_RUN.md`) among the **drawable** coins of the portfolio group (`data_use.md`, 1.3: a coin that can be tested on at least
half of the check half's windows, counted with the regime detector's warm-up): first one per category that has
a drawable coin, drawn at random within it (the categories in the table's order, coins sorted by name), then the rest
drawn among all the remaining drawable coins; `random.Random(<the run's name>)`; the coins and the count they were
drawn from are written in the run's `data_use.json`. A run already started (its `data_use.json` exists) keeps its coins.

**Drawable on 2026-11-27 (19 of 25, 6 categories; check-half windows testable, of 14):**
| Category | Drawable | Not drawable |
|---|---|---|
| Payments | BTC 14, LTC 14, BCH 14, XRP 13 | |
| Platforms | ETH 14, ADA 14, ATOM 14, ALGO 13, TRX 12, DOT 11, AVAX 7 | NEAR 6, SUI 3 |
| Privacy | ZEC 14, XMR 14 | |
| Finance | CRV 11, AAVE 10, INJ 8 | LDO 6, ONDO 0 |
| Infrastructure | FIL 11, GRT 10 | |
| AI | | TAO 0 |
| Meme | DOGE 13 | PEPE 3 |

So a run draws 6 coins by category and 6 among the 13 left (12 of the 19 drawable); DOGE is in every run (the only drawable meme coin) and no
run has an AI coin. The list is counted again at each run's start (a coin becomes drawable as its history grows).

**Drawable at the draw of 2026-12-18** (the 35 portfolio coins, today's warm-up of 475 days, `test_coins.py`): **31**;
not drawable: ONDO, PEPE, SUI, TAO. AI now has a drawable coin (FET, a used final coin); Applications has BAT. So a run now draws 8 coins by category and 4
among the other 23: FET and BAT are in every run, and at least one of DOGE and SHIB.

## Data notes (the data session, `runs/DATA_COINS_RUN.md`)
XLM misses 177 days in a row (August 2017 to February 2018); DASH and ETC 1 day each; BCH's first day has a bad price
(left out by the 90-day rule of `data_use.md`); the 20 coins added on 2026-11-26 come from Kraken's rebuilt archive,
the 19 earlier ones from its earlier edition.
