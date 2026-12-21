# D1220: data identification, one card per business information (session D, 2026-12-20)

**THE NEED:** "Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted
worst fall, on years not used to choose."
**This task's need (the operator, 2026-12-20):** know, for each piece of market information a strategy could read,
what it is in business terms, where its past and live values come from, for which coins and years, how good it is,
and from what moment the bot may read it: "wikipedia is not a data but a source, we need to be clear on which business
information we have for each 'data'". Free sources only. Branch `d1220-data-cards` (from `ccr-6624e33e-aakrpv` at
`3f5178604f8`, which holds `da444b6fb8a`); the template `common/data_card.md` (agreed 2026-12-20).

## State
- **Done:** the four cards (`common/data/funding.md`, `price_of_leverage.md`, `price_of_money.md`,
  `public_attention.md`), measured; the list rewritten by business information (`common/data_map.md`, "The list, by
  business information": 35 informations from session C's 42 rows).
- **Running:** nothing.
- **Next:** the designer's review, then the operator's; no card beyond the four before it.

## Purpose and expected outcomes (written before)
1. Four cards filled on the agreed template, each element measured on real files with its rule written first, or "not
   measured". Expected: every element filled or marked; the measures already made (sessions C and D, 2026-12-17/18)
   reused with their dates, new ones made where an element was open (revisions, a second source, refresh times).
2. The list as business informations: rows that are one information from several sources merged; rows mixing two
   split; each with its sources.
3. The night's sources survey (`NIGHT_20261218_DATA_SOURCES_RUN.md`) moved into the cards and the list; what is left
   of it said.

## What the four cards say (business terms)
| Information | Coins | History (choose years 2016-2021) | Live: when a value can be read | Revised? | Second source / stand-in |
|---|---|---|---|---|---|
| **The funding paid between longs and shorts** | 24 of 24 | our venue only from 2025-12-10 (its market from 2022-03); before, another venue stands in (Binance from 2020, median coin 2020-07/08; Deribit for BTC, ETH from 2019-04) | at the hour, H:00:00 | 0 of 166,229 hours | Binance good on 10 of 19 coins, poor on 9; Deribit good on BTC, ETH; Kraken's own equals cryptohftdata's record (1 hour) |
| **The price of leverage** (borrowing dollars for crypto trading) | market-wide | from 2016-07-31 (12 days missing, 31 at zero) | fixed at 00:00 UTC (unchanged 23:58 to 00:06) | 0 of 3,779 days | none found |
| **The price of money** (US 2-year, 10-year rates, the curve) | market-wide | whole (decades; stored from 2015-12-31) | the Treasury the same evening (minute not measured); FRED a business day later | 0 of 2,740 days; 0 of 1,501 against 2022's vintage | the Treasury's own curve: identical on 2,739 of 2,739 days |
| **Public attention to a coin** | 20 with an article, 8 whole | 2015-07 on BTC, ETH, LTC, DOGE, XRP; 2017 on BCH, FIL; 2021 on ALGO | about 2 to 4 h after the day ends; read a full day after | 0 of 29,896 days | none exists; machines counted as people before 2020-05 |

## The measures made today (rules in `runs/d1220_data_cards/card_measures.py`, written before running)
- **Funding:** coverage and gaps (24 coins: 3 hours missing a coin in a year, 0 stand-in gaps); extremes (98 hours
  above 20 times their coin's median; the largest is Kraken's cap, 0.5 % an hour, on 9 hours); revisions (0 of
  166,229 hours against a new call, 19 coins).
- **Price of leverage:** coverage (3,779 days, 12 missing, 31 at zero); revisions (0 of 3,779); extremes (30 days
  above 5 times their year's median, 13 of them in 2018).
- **Price of money:** coverage (2,740 days each; the 120 weekdays without a value are days the Treasury publishes
  none either); the Treasury's own curve against FRED (2,739 of 2,739 equal); revisions (0 of 2,740 against a new
  call); freshness (Sunday 23:21 UTC: the Treasury served Friday's rates, FRED Thursday's).
- **Public attention:** zero days on the stored files (0 on 7 coins, 45 on ALGO); revisions: the 8 coins fetched again
  (2026-12-20 23:16 to 23:45 UTC) against the stored history: **0 of 29,896 days changed** (`wiki_revisions.py`).
- **Live probe** (2026-12-21, 23:58 to 00:06 UTC, every 10 s; rule: "readable at" the first poll serving a value):
  Kraken's 00:00 funding rate served by its history and its ticker at 00:00:10, the first poll after the hour; Bitfinex's
  closed day unchanged across midnight, the new day's candle not yet there at 00:06 (it starts with the day's first loan).
- Outputs: `runs/d1220_data_cards/card_measures.json`, `wiki_revisions.json`; the live probe `live_probe.py`, `live_probe.jsonl`.

## The list (step 2)
`common/data_map.md`, "The list, by business information": **35 informations** from session C's 42 rows of
2026-12-18. **Merged** (one information, several sources): funding (C's #1, #10, #30, #31, #33); takers' buying against
selling (#5, #6, #21, #33, #34); which side traders hold (#9, #23, #37); liquidity near the price (#7, #9, #24, #33);
use of a coin's network (#13, #27, #41). **Split** (one row, two informations): C's #6 (takers, open interest,
liquidations: three), #9 (positioning, liquidity), #11 (the dollar, US rates, US stocks), #14 (S&P 500, VIX), #25
(news, social media), #26 (listings, unlocks), #27 (network use, holders' cost), #42 (network upgrades, venue
maintenance). **Added** from session D's survey: US inflation as published (ALFRED's vintages). Each row keeps C's
numbers, which C's measures still use. No new card is filled before the operator's review.

## What is left of the night's sources survey (step 3)
- **Moved:** every source of the night is in the list's "Sources" column under the information it gives (with its
  measure where one was made), and the four cards carry their sources in full. **The rule of what carries across
  venues** ("a trader earns if the two disagree") is the template's "Stand-in" element (`data_card.md`).
- **Left in the night's record, as the evidence the cards cite:** facts about a source rather than an information:
  terms of use (cryptohftdata.com: internal use, no redistribution), access limits (rate limits, keys), the archives'
  freshness (Binance: a day's files about 10 hours after it ends, funding monthly only), the hosts refused (also in
  `data_map.md`), and each measure's script. They belong to no single information; they stay there.
- **Not placed:** minor sources of one information each, found but not measured: KuCoin's and dYdX's funding (#1),
  OKX's trade archive (#5, another market), Bitfinex's BTC lending rate (#35's sibling). Listed here only.

## Not done, not measured
- The cards' tests: `pytest -q strategy_designer_v2/steps_cards/common`: 88 passed, 2 failed in `test_portfolio_book.py`
  (a portfolio's daily return differs from its reference by up to 0.022, with the pinned pandas and numpy): **not caused
  by this branch**, which changes only text and its own run scripts (9 files, none read by that test); not investigated.
- The Treasury's publication minute (not stated on its pages; FRED's a business day later is the safe rule).
- The exact minute Wikimedia publishes a day (between 01:32 and 03:47 UTC on 2026-12-18).
- No card beyond the four (the operator's review first).
