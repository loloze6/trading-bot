# D1221: every data card of the list (session D, 2026-12-21)

**THE NEED:** "Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted
worst fall, on years not used to choose."
**This task (the operator's go, 2026-12-21: "Go, then we review together"):** one card per business information of the
list (`common/data_map.md`, "The list, by business information"), on the template `common/data_card.md`, the same rules
as the first four (each element measured with its rule written first, or "not measured"; free sources only; no
artifacts), in the list's order, a commit after each card. Branch `d1221-data-cards-all` from
`origin/ccr-6624e33e-aakrpv` at `52bd5e1caa9`. Measures: `runs/d1221_data_cards/`.

## State (final, 2026-12-21 03:35 UTC)
- **Done (each committed and pushed):** the 31 cards of the list (#2, #4 to #13, #15 to #34), on top of the four of
  2026-12-20 (#1, #3, #14, #35): **35 cards** in `common/data/`. Measures in `runs/d1221_data_cards/` (one script per
  card or group, its rules in its docstring, its output beside it). The summary below.
- **Running:** nothing.
- **Next:** the designer's review, then the operator's ("then we review together").

## Summary (one line per information)
**The rule of the last column, written before filling it:** **usable now** = point in time (not revised, or its
published versions kept), a live source reachable from here, and history in the choose years (2016-2021) on the coins
it covers; **not yet, because** = one piece missing that time or a build can bring (no choose years yet, revisions not
measured, a heavy scan); **no, because** = no free source, not point in time as served, or no live source.
"Live" = a source the bot can read each day or hour from here. "Revised" = a past value changed later (measured).

| # | Information | Coins | History from | Live | Refresh time | Revised | Usable for research |
|---|---|---|---|---|---|---|---|
| 1 | The funding paid between longs and shorts | 24 | our venue 2025-12 (its market 2022-03); stand-in 2020-01, median coin 2020-07 | yes | at the hour (H:00:00) | no (0 of 166,229 h) | **now**, 2020-2021 through a stand-in poor on 9 of 19 coins |
| 2 | How many trades, and how large | 24 (spot) | 2013 to 2022 by coin | yes | 7 s after the bar | no (files = live within 1 %) | **now**, as spot's crowd (not the perpetual's) |
| 3 | Public attention to a coin | 20 (8 whole) | 2015-07 (5 coins), 2017 (2), 2021 (1) | yes | 2 to 4 h after the day; read a day late | no (0 of 29,896) | **now** on 8 coins |
| 4 | US buyers' premium | 23 | 2015 to 2022 (median 2020-12) | yes | about 5 min after the hour | no | **now**, usable on 14 of 18 (gap mostly below costs) |
| 5 | Takers' buying against selling | 24 | 2022-03 to 2023-05 | yes | at once after the bucket | no (0 of 31,438) | **not yet**: no choose years, and no other market stands in |
| 6 | Positions open on the perpetual | 24 | 2023-03 | yes | at once | no (0 of 26,209) | **not yet**: no choose years |
| 7 | Positions closed by force | 24 | 2022-03 to 2023-05 | yes | at once | one inconsistent day (7 of 31,438) | **not yet**: no choose years |
| 8 | The perpetual's premium over spot | 24 | 2022-03 to 2023-05 | yes | at once | no (0 of 112,294 h) | **not yet**: no choose years on our venue (other venues carry, from 2019-2020; not measured over those years) |
| 9 | Which side traders hold | 24 | 2023-05 (top traders 2024-01) | yes | not probed | not measured | **not yet**: no choose years; thin (12 to 430 accounts on most coins) |
| 10 | Liquidity near the price | 24 | 2023-05 | yes | not probed | not measured | **not yet**: no choose years |
| 11 | The direction of US stocks | market | S&P 500 2016-12 (FRED keeps 10 years) | yes | 1 to 2 business days | S&P no; Nasdaq by tiny amounts | **now** (S&P 500, 2017-2021) |
| 12 | The fear priced in US stock options (VIX) | market | 1990 | yes | Cboe the same night; FRED 1 to 2 days | no (1 of 1,511) | **now** |
| 13 | The dollar's strength | market | 2006 | yes (weekly) | about a week | by tiny amounts (versions kept: ALFRED) | **now** from its published versions; not as served |
| 14 | The price of money (US rates, the curve) | market | decades | yes | Treasury the same evening; FRED a business day later | no | **now** |
| 15 | Dates of scheduled US macro announcements | market | decades | yes | known ahead (2 unscheduled FOMC meetings in 2016-2021) | no | **now** |
| 16 | US inflation as published | market | decades | yes | release day (minute not measured) | yes (20 of 22 sampled; versions kept) | **now** from its published versions |
| 17 | Use of a coin's network | 5 raw chain, 16 vendor | 2009 to 2019 by coin | yes | raw: D + 1 by 03:00 UTC; vendor: D + 1 about 02:00 | raw no; vendor corrects history | **now** on 5 coins (raw chain); **no** as served by the vendor (corrected, no versions) |
| 18 | How far the price sits above what holders paid | 15 | 2010 to 2021 | yes | D + 1 about 02:00 | yes (recomputed) | **no**: not point in time as served |
| 19 | Coins moving to and from exchanges | 2 | 2011, 2015 | yes | D + 1 about 02:00 | yes (recomputed) | **no**: not point in time as served |
| 20 | Dollars parked in crypto | market | USDT 2014-10 (complete), all stablecoins 2020 | yes | the closed day | no (closed days) | **now** (USDT's supply before 2020) |
| 21 | Value locked in a chain's applications | 14 | 2017 to 2024 by chain | yes | not measured | yes (recomputed) | **no**: not point in time as served |
| 22 | The crowd's mood | market | 2018-02 | yes | about 00:00 UTC (sometimes an hour late) | no (0 of 3,237) | **now** |
| 23 | The price of gold | market | 2019-10 (a gold token) | yes | at once | not measured | **now** from 2020; gold itself not reached |
| 24 | The size of moves the options market expects | market (BTC, ETH) | 2021-03 | yes | 00:00 UTC | no (0 of 2,093) | **now**, one choose year (2021) |
| 25 | The rest of the market's moves | 24 | 2013 to 2022 by coin (Binance earlier on 10) | yes | at once | no (0 of 13,224) | **now** |
| 26 | Dates fixed by rule | market | any | yes | known ahead | no | **now** |
| 27 | News coverage, and its tone | not measured per coin | 2015-02 | yes | before the time in the file's name | not measured | **not yet**: a day's scan; per-coin counts not measured |
| 28 | What people post about a coin | not measured | 2010 (an archive to 2026-10) | **no** | the archive two months late | not measured | **no**: no live source from here (Reddit refused) |
| 29 | Listings and delistings | 24 (Binance) | 2017-09 | yes | the notice's minute (0 to 25 h before trading) | no | **now**, as an event study (median 4 events a coin in 2016-2021) |
| 30 | Supply released by schedule (unlocks) | none | | next unlock only | | yes (assumed dates) | **no**: no free clean source ($300/month, some dates assumed) |
| 31 | Network upgrades and forks | events (14 on our coins) | 2016 | yes | the announcement minute | rescheduled (69 of 132) | **not yet** as a series: too few events |
| 32 | Our venue's maintenance | 18 coins, 132 events | 2018-11 | yes | median 10.5 h ahead | rescheduled (69 of 132) | **not yet**: few events; a filter at most |
| 33 | Institutions' positions on regulated bitcoin futures | market | 2018-04 | yes (weekly) | the Friday after, 15:30 New York | not measured | **now** (2018-2021, weekly) |
| 34 | Korean buyers' premium | market | 2017-09 | yes | D + 1 (the won rate) | not measured | **now** (2017-2021) |
| 35 | The price of leverage | market | 2016-07 | yes | 00:00 UTC | no (0 of 3,779) | **now** |

**Counts:** usable now 22 (with conditions on #1, #13, #16, #17, #20, #23, #24, #29); not yet 9 (#5 to #10 have no
choose years on our venue; #27, #31, #32); no 5 (#18, #19, #21 not point in time as served; #28 no live source; #30 no
free clean source). (#17 counts in "now" for its 5 raw-chain coins.)

## What the cards found that the list did not say
- **The yields, the VIX and the CPI have a fresher or exact second source:** the US Treasury (a business day before
  FRED), Cboe (a night before FRED), ALFRED's published versions (the CPI as first published; 20 of 22 sampled months
  revised since).
- **DefiLlama's stablecoin total is incomplete before 2020** (USDT and USDC alone are 43 to 9,537 times larger in
  2017-2019): read USDT's supply before 2020.
- **Kraken's ready-made daily basis is rounded to 0.01 %** (BTC exactly 0 on 216 of 377 days): read the mark and index
  candles instead (exact, not revised).
- **Kraken's long/short shares rest on few accounts** (most coins under a few hundred; the top 20 % on 12 to 90).
- **GDELT lists a file before the time in its name** (03:30:00 listed at 03:21:55): read a file at its name's time.
- **A free Reddit archive (PullPush) holds posts from 2010, but is two months behind**: history without a live source.
- **The CFTC's report dates are not always Tuesdays** (2026-12-08 Tue, 12-14 Mon, 12-16 Wed).
- The cards' tests were not rerun: this branch changes only text and its own run scripts.
