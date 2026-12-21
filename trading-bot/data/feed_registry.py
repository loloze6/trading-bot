"""
feed_registry.py
================
Single registry mapping feed names to their fetcher factories.

To add a new feed:
  1. Import its fetcher class
  2. Add one entry to FEED_REGISTRY

Nothing else needs to change in backtester.py or launcher.py.
"""

import os

import pandas as pd

from data.fetchers import TakerVolumeFetcher
from data.fetchers.taker_volume_fetcher import COLUMNS as _TAKER_COLUMNS
from data.fetchers import KrakenFuturesAnalyticsFetcher
from data.fetchers.kraken_futures_analytics_fetcher import COLUMNS as _PERP_COLUMNS
from data.fetchers import MacroFetcher
from data.fetchers import DvolFetcher
from data.fetchers.dvol_fetcher import FEEDS as _DVOL_FEEDS
from data.fetchers.macro_fetcher import SERIES as _MACRO_SERIES
from data.fetchers import TradeCountFetcher
from data.fetchers import FundingRateFetcher, FearGreedFetcher, OtherCoinsFetcher, WhaleFootprintFetcher
from data.fetchers.bitfinex_lending_fetcher import BitfinexLendingFetcher, SERIES as _LENDING_SERIES
from data.fetchers.wikipedia_views_fetcher import WikipediaViewsFetcher
from data.fetchers.whale_footprint_fetcher import DEFAULT_BAR_SECONDS as _WHALE_BAR_SECONDS

# Price venue → funding venue. Spot `kraken` has no funding endpoint at all;
# BTC perp funding lives on the `krakenfutures` ccxt exchange. Feed-specific by
# design: only the funding factory below consults this map. Every unlisted venue
# funds on its own id (binance → binance), so the default path is byte-identical.
_FUNDING_VENUE_MAP = {'kraken': 'krakenfutures'}


def funding_venue(exchange) -> str:
    """The exchange whose funding file a run on `exchange` reads (kraken -> krakenfutures; others: their own)."""
    return _FUNDING_VENUE_MAP.get(exchange, exchange)

# feed name → lambda(symbols, start, end, data_dir, exchange="binance",
# localStorage=True) → BaseFetcher instance. `exchange` and `localStorage` are
# trailing and keyword-defaulted so pre-existing positional callers keep working
# unchanged (exchange: fix/exchange-plumbing-campaign-aux, Ticket 12;
# localStorage: CUL-161). `localStorage` threads to the fetcher's cache switch:
# default True is the historical write-through-on-read behaviour, False is a pure
# read (BaseFetcher suppresses the _merge_and_store SAVE, so a gapped aux-feed
# read cannot mutate a tracked cache — same mechanism CUL-26 closed for OHLCV).
# 'funding_rate' routes `exchange` through _FUNDING_VENUE_MAP into
# FundingRateFetcher's exchange_id (the price venue is not always the funding
# venue), which qualifies its cache_key (funding_rate_fetcher.py:116-131) --
# adopting exchange_id is what buys a feed the AuxFeedVenueError fail-loud
# protection at data_manager.py's no-data branch (see AuxFeedVenueError).
# 'fear_greed' accepts-and-ignores exchange: FearGreedFetcher is a single global
# index with no per-venue variant (fear_greed_fetcher.py has no exchange_id), so
# it stays exempt from that protection by design, not by oversight.
FEED_REGISTRY = {
    'funding_rate': lambda symbols, start, end, data_dir, exchange="binance", localStorage=True: FundingRateFetcher(
        start, end, symbols=symbols,
        exchange_id=_FUNDING_VENUE_MAP.get(exchange, exchange),
        localStorage=localStorage, data_dir=data_dir
    ),
    'fear_greed': lambda symbols, start, end, data_dir, exchange="binance", localStorage=True: FearGreedFetcher(
        start, end, localStorage=localStorage, data_dir=data_dir
    ),
}

# ---------------------------------------------------------------------------
# FEED_WINDOW_SECONDS — the causality declaration DataManager.register_feed()
# requires for every feed (data/ADDING_A_FEED.md, AuxFeedCausalityError in
# data_manager.py). ONE ENTRY PER FEED NAME, in BOTH registries below — a
# feed missing here is a KeyError at registration time (deny by default: a
# feed that does not declare its window is rejected, not merged trusting a
# silent default).
#   0                  — instantaneous observation, published AT `timestamp`,
#                        using no data after it (funding rate, fear & greed).
#   _WHALE_BAR_SECONDS — whale features aggregate the FORWARD window
#                        [timestamp, timestamp + bar_seconds) — see
#                        whale_features.py's "timestamp": bar_start
#                        convention. Matches WhaleFootprintFetcher's own
#                        default bar_seconds; the RESERVED_FEED_REGISTRY
#                        factory below never overrides it.
# A series' two timing declarations: its window (here: the period one row
# covers, 0 for a level read at an instant) and its publication delay
# (FEED_DELAY_SECONDS). A row is published at stamp + window + delay. A window
# longer than the run's bar (D6, 2026-12-20: a day's volume on hourly bars)
# is read from the first bar closing at or after that time and kept until the
# next row (DataManager._feed_on_grid; data/ADDING_A_FEED.md).
# ---------------------------------------------------------------------------
FEED_WINDOW_SECONDS = {
    'funding_rate': 0,
    'fear_greed': 0,
}

# ---------------------------------------------------------------------------
# FEEDS ON THE RUN'S BAR (2026-12-17). A feed computed from bars at the bar
# the run trades declares its window as BAR instead of a number of seconds:
# each of its rows, stamped at a bar's start, holds that bar's values, so its
# window is exactly one bar of the run. BacktestEngine.load_data resolves BAR
# to the run's bar (the window the causality guard checks) and passes
# `bar_seconds` to the feed's factory (the feed builds its bars at it). Every
# feed declared in seconds is registered exactly as before (no `bar_seconds`
# passed).
# ---------------------------------------------------------------------------
BAR = "bar"

# ---------------------------------------------------------------------------
# FEED FAMILIES (2026-12-18). A family is one registry name whose fetcher
# gives several columns, named by the fetcher for the run (its `columns`):
# BacktestEngine.load_data calls its factory with the run's list of coins
# (`coin_list`) and registers each column as a feed, with the family's four
# declarations. A component declares the family's name in consumes_feeds.
#
# THE OTHER COINS OF THE RUN'S LIST (data/other_coins.py, common/run_coins.md):
# per other coin of the list, its raw candle at the run's bar, in the columns
# other_<field>_<k> (k = the coin's place among the other coins). Registered
# only when a component declares it (D-146), so a strategy that reads no other
# coin is untouched. Window BAR, delay 0: the row stamped T holds the other
# coins' bars T, all closed by the traded bar's close; agg 'last' (one row per
# bar), fill 'none' (a coin with no bar at a bar stays empty, never its last
# bar). Why this can't leak: data/other_coins.py.
# ---------------------------------------------------------------------------
OTHER_COINS = "other_coins"
FEED_FAMILIES = (OTHER_COINS,)

FEED_REGISTRY[OTHER_COINS] = (
    lambda symbols, start, end, data_dir, exchange="binance", localStorage=True, bar_seconds=None, coin_list=None,
    file_bar_seconds=None:
    OtherCoinsFetcher(start, end, symbols=symbols, exchange=exchange, bar_seconds=bar_seconds, coin_list=coin_list,
                      file_bar_seconds=file_bar_seconds, localStorage=localStorage, data_dir=data_dir))
FEED_WINDOW_SECONDS[OTHER_COINS] = BAR

# ---------------------------------------------------------------------------
# BUYING AGAINST SELLING VOLUME (2026-12-17, the data map, series 2): two
# columns, one fetcher behind them (as the market's and the whale columns):
#   taker_buy_volume   -- the volume bought by takers (who crossed the spread
#                         to buy) over the row's day, in coin units
#   taker_total_volume -- the whole volume traded over the same day
# on the coin's Binance spot <COIN>USDT pair (data/fetchers/taker_volume_
# fetcher.py: why Binance). One row per day, stamped at its start, holding
# [day, day + 1 day): window 86400 (published at the day's end: on daily bars
# the day's own bar; on shorter bars, D6, the bar closing at the day's end and
# the next day's bars), delay 0, agg 'sum' (a longer bar adds its days), fill
# 'none' (a per-bar count: a day without a row stays empty, never the last
# day's). A component divides the two sums.
# ---------------------------------------------------------------------------
TAKER_FEEDS = _TAKER_COLUMNS

FEED_REGISTRY.update({
    name: (lambda symbols, start, end, data_dir, exchange="binance", localStorage=True:
           TakerVolumeFetcher(start, end, symbols=symbols, localStorage=localStorage, data_dir=data_dir))
    for name in TAKER_FEEDS
})
FEED_WINDOW_SECONDS.update({name: 86400 for name in TAKER_FEEDS})

# ---------------------------------------------------------------------------
# THE VENUE PERPETUAL'S DAY (2026-12-17, the data map, series 3): four
# columns, one fetcher (data/fetchers/kraken_futures_analytics_fetcher.py),
# Kraken Futures' analytics of the coin's perpetual PF_<COIN>USD, closed days:
#   perp_buy_volume, perp_sell_volume -- the takers' buying and selling volume
#   liquidation_volume                -- positions closed by force
#   open_interest                     -- contracts open at the day's end
# One row per day stamped at its start, holding [day, day + 1 day): window
# 86400 (published at the day's end; shorter bars read it from then on, D6),
# delay 0; volumes: agg 'sum', fill 'none' (per-day counts); open interest:
# agg 'last', fill 'carry_forward' (a level).
# ---------------------------------------------------------------------------
PERP_FEEDS = _PERP_COLUMNS

FEED_REGISTRY.update({
    name: (lambda symbols, start, end, data_dir, exchange="binance", localStorage=True:
           KrakenFuturesAnalyticsFetcher(start, end, symbols=symbols, localStorage=localStorage, data_dir=data_dir))
    for name in PERP_FEEDS
})
FEED_WINDOW_SECONDS.update({name: 86400 for name in PERP_FEEDS})

# ---------------------------------------------------------------------------
# TRADITIONAL MARKETS (2026-12-17, the data map): the S&P 500's close and the
# VIX, from FRED, one value per US trading day for every coin (market-wide,
# like fear_greed; data/fetchers/macro_fetcher.py). A level: window 0, agg
# 'last', fill 'carry_forward' (weekends and holidays keep the last close),
# delay 0: each row is stamped at the time FRED publishes it (the next
# trading day, 23:00 UTC), so no further delay is needed.
# ---------------------------------------------------------------------------
MACRO_FEEDS = tuple(_MACRO_SERIES)

FEED_REGISTRY.update({
    name: (lambda symbols, start, end, data_dir, exchange="binance", localStorage=True, _name=name:
           MacroFetcher(start, end, feed=_name, localStorage=localStorage, data_dir=data_dir))
    for name in MACRO_FEEDS
})
FEED_WINDOW_SECONDS.update({name: 0 for name in MACRO_FEEDS})

# ---------------------------------------------------------------------------
# CRYPTO'S OWN IMPLIED VOLATILITY (2026-12-17, the data map): Deribit's DVOL
# of bitcoin, one value a day for every coin (market-wide, like the VIX;
# data/fetchers/dvol_fetcher.py). A level: window 0, agg 'last', fill
# 'carry_forward', delay 0: each row is stamped at the day's end, the instant
# its value is the index's (the daily candle's close).
# ---------------------------------------------------------------------------
DVOL_FEEDS = tuple(_DVOL_FEEDS)

FEED_REGISTRY.update({
    name: (lambda symbols, start, end, data_dir, exchange="binance", localStorage=True, _name=name:
           DvolFetcher(start, end, feed=_name, localStorage=localStorage, data_dir=data_dir))
    for name in DVOL_FEEDS
})
FEED_WINDOW_SECONDS.update({name: 0 for name in DVOL_FEEDS})

# ---------------------------------------------------------------------------
# THE TRADE COUNT (2026-12-17, the data map, the designer's lead from session
# 5): the number of trades in each bar of the run on the coin's own market
# (Kraken spot), which the price files hold (`number_of_trades`) but the
# engine's candles do not carry. A feed on the run's bar (BAR, as the
# market's columns): data/fetchers/trade_count_fetcher.py adds up the counts
# of the price file's rows inside each bar; delay 0, agg 'last' (one row per
# bar), fill 'none' (a bar without a row has no count).
# ---------------------------------------------------------------------------
FEED_REGISTRY['trade_count'] = (
    lambda symbols, start, end, data_dir, exchange="binance", localStorage=True, bar_seconds=None:
    TradeCountFetcher(start, end, symbols=symbols, exchange=exchange, bar_seconds=bar_seconds,
                      localStorage=localStorage, data_dir=data_dir))
FEED_WINDOW_SECONDS['trade_count'] = BAR

# ---------------------------------------------------------------------------
# THE PRICE OF LEVERAGE AND ATTENTION (2026-12-18, session C: the data sides
# built that night, given feed names in the merge with session B's line;
# strategy_designer_v2/steps_cards/common/data_map.md #38 and #3).
#   bitfinex_usd_lending -- Bitfinex's 30-day dollar loan rate, per day, the
#                           day's last loan (data/fetchers/bitfinex_lending_
#                           fetcher.py); market-wide; each row stamped at its
#                           day's end. A level: window 0, agg 'last', fill
#                           'carry_forward', delay 0.
#   wiki_views           -- the coin's Wikipedia article's views of a day,
#                           redirects summed (data/fetchers/wikipedia_views_
#                           fetcher.py); per coin (8 coins); each day stamped
#                           at the end of the next day, when Wikimedia has
#                           published it. A published value about a past day:
#                           window 0, agg 'last', fill 'carry_forward' (the
#                           file has every day, zeros included), delay 0.
# ---------------------------------------------------------------------------
LENDING_FEEDS = tuple(_LENDING_SERIES)
FEED_REGISTRY.update({
    name: (lambda symbols, start, end, data_dir, exchange="binance", localStorage=True, _name=name:
           BitfinexLendingFetcher(start, end, series=_name, localStorage=localStorage, data_dir=data_dir))
    for name in LENDING_FEEDS
})
FEED_WINDOW_SECONDS.update({name: 0 for name in LENDING_FEEDS})
FEED_REGISTRY['wiki_views'] = (
    lambda symbols, start, end, data_dir, exchange="binance", localStorage=True:
    WikipediaViewsFetcher(start, end, symbols=symbols, localStorage=localStorage, data_dir=data_dir))
FEED_WINDOW_SECONDS['wiki_views'] = 0

# ---------------------------------------------------------------------------
# RESERVED FEEDS — a SECOND registry, deliberately not merged into the first.
#
# `FEED_REGISTRY` is not an opt-in menu. `launcher.py:311` and `launcher.py:596`
# both pass the WHOLE dict as `extra_feeds`, so every name in it is constructed
# and loaded on every backtest. That makes it precisely the wrong home for a
# dataset that must not be read by default: adding a deny-by-default feed there
# would either break every run or, worse, quietly load reserved data into all of
# them. The split below is what deny-by-default means at the wiring level —
# membership of FEED_REGISTRY IS the release decision, so a reserved feed must
# not be a member.
#
# A caller opts in BY NAME, and even then the gate decides:
#
#     from data.feed_registry import RESERVED_FEED_REGISTRY
#     bot.load_data(start, end, extra_feeds={
#         k: RESERVED_FEED_REGISTRY[k] for k in ['whale_cvd_delta']
#     })
#
# ...which raises ReservedDataError unless campaign_data_policy.yaml carries a
# committed designation covering the window. Being listed here is not a release;
# it is only the wiring.
#
# ONE ENTRY PER COLUMN, all backed by the same fetcher and the same cache_key.
# DataManager._premerge_aux_feeds attaches only the column whose name equals the
# registered feed name (data_manager.py:622), so a six-column feed needs six
# names; sharing the cache_key means the CSV is still computed once.
# ---------------------------------------------------------------------------
WHALE_FOOTPRINT_FEEDS = (
    'whale_lt_imbalance',
    'whale_lt_count',
    'whale_cvd_delta',
    'whale_size_shift',
    'whale_trade_count',
    'whale_attested',
)

# Same trailing exchange="binance" contract as FEED_REGISTRY above. Whale
# accepts-and-ignores it: WhaleFootprintFetcher's cache_key is venue-FIXED to
# 'kraken_' by construction (whale_footprint_fetcher.py:290), so there is no
# venue to thread -- and it has no exchange_id attribute, so it too is exempt
# from AuxFeedVenueError by design (it is reserved-gated anyway).
RESERVED_FEED_REGISTRY = {
    name: (lambda symbols, start, end, data_dir, exchange="binance", localStorage=True: WhaleFootprintFetcher(
        start, end, symbols=symbols, localStorage=localStorage, data_dir=data_dir
    ))
    for name in WHALE_FOOTPRINT_FEEDS
}

FEED_WINDOW_SECONDS.update({name: _WHALE_BAR_SECONDS for name in WHALE_FOOTPRINT_FEEDS})

# ---------------------------------------------------------------------------
# FEED_AGG / FEED_FILL (CUL-355) -- how each feed is merged onto the bars,
# declared per feed like FEED_WINDOW_SECONDS (one entry per feed name in both
# registries; a missing entry is a KeyError at registration: deny by default).
#   FEED_AGG  -- how several readings inside ONE bar combine ('last' | 'mean' |
#                'sum' | 'accrue', DataManager.register_feed's `agg`).
#   FEED_FILL -- what a bar with NO new reading gets:
#     'carry_forward' -- the last known value, for as long as no new reading
#                        arrives. For a LEVEL that stays true until it changes
#                        (the funding rate, the fear & greed index).
#     'none'          -- left empty (NaN) BETWEEN readings. For a per-bar COUNT
#                        of what happened in that bar (the whale features: an
#                        empty bar means 'nothing measured', never the previous
#                        bar's count). Bars AFTER the feed's final reading
#                        are empty too (2026-12-18, D7: before, the backward
#                        as-of join repeated the final reading in a backtest,
#                        while live left them empty).
#   With 'carry_forward' a gap in the middle of the feed (a missing print)
#   is filled with the last value too -- no age limit (operator 2026-09-30).
# ---------------------------------------------------------------------------
# 'accrue' (2026-12-17): a rate that accrues (the funding rate) is summed over the bar, each rate weighted by the
# hours it held there (DataManager.accrue_on_grid; the same rule as the cost, FundingAccrual): an hourly bar keeps its
# hour's rate, a daily bar gets the day's funding (before: the day's last hourly rate only).
FEED_AGG = {'funding_rate': 'accrue', 'fear_greed': 'last'}
FEED_AGG.update({name: 'last' for name in WHALE_FOOTPRINT_FEEDS})
FEED_AGG.update({name: 'sum' for name in TAKER_FEEDS})     # a bar of several days adds their volumes
FEED_AGG.update({name: ('last' if name == 'open_interest' else 'sum') for name in PERP_FEEDS})
FEED_AGG.update({name: 'last' for name in MACRO_FEEDS})
FEED_AGG.update({name: 'last' for name in DVOL_FEEDS})
FEED_AGG['trade_count'] = 'last'      # one row per bar of the run
FEED_AGG[OTHER_COINS] = 'last'          # one row per bar: 'last' keeps it as it is
FEED_AGG.update({name: 'last' for name in LENDING_FEEDS})
FEED_AGG['wiki_views'] = 'last'

# funding_rate: 'none' (2026-12-18, D2): a rate that accrues has its own span (accrue_on_grid); a bar with no rate in
# force paid none, and must not carry the last bar's sum (before: 'carry_forward').
FEED_FILL = {'funding_rate': 'none', 'fear_greed': 'carry_forward'}
FEED_FILL.update({name: 'none' for name in WHALE_FOOTPRINT_FEEDS})
FEED_FILL.update({name: 'none' for name in TAKER_FEEDS})    # a day without trades on Binance stays empty
FEED_FILL.update({name: ('carry_forward' if name == 'open_interest' else 'none') for name in PERP_FEEDS})
FEED_FILL.update({name: 'carry_forward' for name in MACRO_FEEDS})   # a level: weekends keep Friday's close
FEED_FILL.update({name: 'carry_forward' for name in DVOL_FEEDS})   # a level: kept until the next day's end
FEED_FILL['trade_count'] = 'none'     # a per-bar count: a bar without a row has none, never the last bar's
FEED_FILL[OTHER_COINS] = 'none'         # a coin with no bar at a bar stays empty, never its last bar
FEED_FILL.update({name: 'carry_forward' for name in LENDING_FEEDS})   # a level: kept until the next day's end
FEED_FILL['wiki_views'] = 'carry_forward'   # the last published day's views, until the next day's are published

# ---------------------------------------------------------------------------
# FEED_DELAY_SECONDS (CUL-356) -- publication delay: a reading stamped T is
# usable only from T + delay (DataManager shifts it before the merge). One
# entry per feed, like the declarations above.
#   funding_rate: 0 -- the rate is fixed at the settlement it is stamped with.
#   fear_greed:   1 day (A8.4, runs/run_042/artifacts/feed_alignment_check.yaml)
#                 -- alternative.me stamps each value with its day at 00:00 UTC
#                 and its historical publication time is not documented. Checked
#                 once on 2026-09-30 23:19 UTC: the API's newest value was stamped
#                 that day 00:00 and its time_until_update pointed at the next
#                 00:00 UTC, i.e. publication at the start of the day today; past
#                 years are unverified, so the conservative A8.4 shift stays:
#                 day D's value is first visible on day D+1's bars. Before
#                 CUL-356 the engine never shifted it: on 1h bars 23 of each
#                 day's 24 bars carried that day's value (the shift lived only
#                 in the prescreen loader deleted in bef5f3a4).
#                 Consequences: the feed is fetched from the backtest's start
#                 date, so the first day of a run has no fear & greed value
#                 (unless warmup_prefetch reaches back); and the data
#                 availability gate, which checks raw readings over the test
#                 window, is one day ahead of what the engine attaches.
#                 Which bar first uses a value known at instant K: the bar that
#                 STARTS at or after K (the engine-wide convention, the same as a
#                 funding print stamped on a bar boundary) -- operator choice
#                 2026-10-01 (option A), over 'the bar that closes at K'. So on
#                 1h bars day D's value is first used by day D+1's 00:00 bar, and
#                 on 1d bars by day D+1's bar at its close: one day more cautious
#                 than A8.4 strictly requires on daily bars.
#   whale features: 0 -- their forward window is declared in FEED_WINDOW_SECONDS.
# ---------------------------------------------------------------------------
FEED_DELAY_SECONDS = {'funding_rate': 0, 'fear_greed': 86400}
FEED_DELAY_SECONDS.update({name: 0 for name in WHALE_FOOTPRINT_FEEDS})
FEED_DELAY_SECONDS.update({name: 0 for name in TAKER_FEEDS})    # known at the day's end: its window says so (1 day)
FEED_DELAY_SECONDS.update({name: 0 for name in PERP_FEEDS})     # known at the day's end: its window says so (1 day)
FEED_DELAY_SECONDS['trade_count'] = 0   # known at the bar's close: its window says so (BAR)
FEED_DELAY_SECONDS.update({name: 0 for name in MACRO_FEEDS})   # each row stamped when FRED publishes it (the fetcher)
FEED_DELAY_SECONDS.update({name: 0 for name in DVOL_FEEDS})   # each row stamped at the day's end (the fetcher)
FEED_DELAY_SECONDS[OTHER_COINS] = 0     # known at the bar's close: its window says so (BAR)
FEED_DELAY_SECONDS.update({name: 0 for name in LENDING_FEEDS})   # each row stamped at its day's end (the fetcher)
FEED_DELAY_SECONDS['wiki_views'] = 0   # each day stamped at the end of the next day (the fetcher)


# ---------------------------------------------------------------------------
# FEED_SCOPE (2026-12-18, defect D1 of strategy_designer_v2/steps_cards/common/
# extra_series.md) -- whose rows a feed holds, declared per feed like the four
# declarations above (one entry per feed name in both registries; missing: a
# KeyError at registration, deny by default).
#   'per coin'    -- rows per traded symbol (funding, the whale columns, the
#                    run's other coins): a symbol with no rows gets an empty
#                    column (or a refusal when required), never another
#                    symbol's rows.
#   'market-wide' -- one series for every coin (Fear and Greed): read under
#                    its own name whatever the symbol.
# ---------------------------------------------------------------------------
FEED_SCOPE = {'funding_rate': 'per coin', 'fear_greed': 'market-wide', OTHER_COINS: 'per coin'}
FEED_SCOPE.update({name: 'per coin' for name in WHALE_FOOTPRINT_FEEDS})
# The outside series of 2026-12-17 (the data map), declared in the merge of 2026-12-18 (session C on session B's line):
FEED_SCOPE.update({name: 'per coin' for name in TAKER_FEEDS})      # each coin's Binance spot pair
FEED_SCOPE.update({name: 'per coin' for name in PERP_FEEDS})       # each coin's Kraken Futures perpetual
FEED_SCOPE.update({name: 'market-wide' for name in MACRO_FEEDS})   # one FRED series for every coin
FEED_SCOPE.update({name: 'market-wide' for name in DVOL_FEEDS})    # bitcoin's DVOL, read by every coin
FEED_SCOPE['trade_count'] = 'per coin'                             # each coin's own price file
FEED_SCOPE.update({name: 'market-wide' for name in LENDING_FEEDS})  # one Bitfinex rate for every coin
FEED_SCOPE['wiki_views'] = 'per coin'                              # each coin's own article


def build_daily_funding_series(symbols, data_dir, start, end):
    """
    Build a per-symbol DAILY funding COST series from the Binance 8h funding CSVs
    already on disk (``{symbol}_funding_8h.csv``, cols ``timestamp,funding_rate,
    mark_price``; see FundingRateFetcher).

    ``f_daily[day] = SUM of that day's settlements`` (the 00:00/08:00/16:00 UTC
    settlements *dated to that calendar day*). Partial days (feed inception,
    maintenance gaps) sum whatever settlements exist — no imputation of a missing
    settlement. Days with no settlement are simply absent from the series.

    This is a NEW cost series, kept DISTINCT from the forward-filled ``funding_rate``
    SIGNAL feed the FundingRateMeanReversionComponent reads (that feed is produced by
    FundingRateFetcher + merge_asof and is left byte-identical — this function never
    touches it). The daily-summed series is what a funding CASH-FLOW model needs: a
    position held across a full daily bar accrues all of that day's settlements, not
    just the single most-recently-published rate.

    The series is indexed by DATE (each key is the day normalized to 00:00), so a
    backtest window naturally bounds it and a bar reads only settlements dated to that
    bar's day — never a settlement dated after it (no look-ahead).

    ``start``/``end`` (required) bound the series to the backtest window: only
    settlements whose NORMALIZED DAY falls in ``[normalize(start), normalize(end)]``,
    inclusive on both edges, are read into the series. Day-granular on purpose — a bar
    dated day D accrues ALL of day D's settlements (00:00/08:00/16:00 UTC), so a raw
    timestamp cut at the last bar's open would wrongly drop that day's later
    settlements. Bounding by day keeps the accrual byte-identical for any window while
    keeping rows outside the loaded window — the sealed holdout included — out of the
    returned series.

    Returns
    -------
    dict[str, dict[pandas.Timestamp, float]]
        ``{symbol: {normalized-day-Timestamp: summed_funding_rate}}``. Symbols whose
        CSV is absent are omitted.
    """
    start_ts = pd.Timestamp(start)
    end_ts = pd.Timestamp(end)
    # A None/NaT bound (e.g. an empty frame's .min()) parses to NaT, which is NOT a
    # Timestamp instance and has no .normalize() -- reject it here, before normalize,
    # so it fails loud rather than with an uninformative AttributeError or a silent
    # unbounded/empty read.
    if (not isinstance(start_ts, pd.Timestamp) or not isinstance(end_ts, pd.Timestamp)
            or start_ts.normalize() > end_ts.normalize()):
        raise ValueError(
            f"build_daily_funding_series needs a concrete window, got "
            f"start={start!r}, end={end!r} -- an unbounded read would pull "
            f"settlements outside the backtest window (sealed holdout included) "
            f"into the series."
        )
    start_day = start_ts.normalize()
    end_day = end_ts.normalize()
    out = {}
    for symbol in symbols:
        # venue-fixed-binance: this literal does NOT go through
        # FundingRateFetcher.cache_key()'s venue qualification (E8) and will
        # not resolve a kraken cache even after one exists -- R-LIT follow-up.
        path = os.path.join(data_dir, f"{symbol}_funding_8h.csv")
        if not os.path.exists(path):
            continue
        df = pd.read_csv(path, usecols=["timestamp", "funding_rate"])
        if df.empty:
            out[symbol] = {}
            continue
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df["day"] = df["timestamp"].dt.normalize()
        df = df[(df["day"] >= start_day) & (df["day"] <= end_day)]
        daily = df.groupby("day")["funding_rate"].sum()
        out[symbol] = {day: float(val) for day, val in daily.items()}
    return out

# ---------------------------------------------------------------------------
# Funding as a cost on the venue's own funding file, any bar size (2026-12-17)
# ---------------------------------------------------------------------------
class FundingAccrual:
    """The funding a position pays over a span of time, from one funding file.

    The file's rows are rates IN FORCE: a row's rate holds from its stamp until the next row's stamp, and is a rate per
    the feed's interval (FundingRateFetcher.interval_seconds: one hour on Kraken Futures, whose `relativeFundingRate` is
    per hour; the declared Binance stand-in rows of the same file were divided to per hour by the capture tool). The
    funding over [a, b) is the integral of the rate in force, per second, over [a, b): on the venue's hourly rows a
    daily bar sums its 24 hours, an hourly bar its own hour; on a stand-in's 8-hour rows a 4-hour bar takes half of one.

    Why this can't leak: the rate in force at t is the last row stamped at or before t, and a row is published at its
    stamp (Kraken: the row stamped H is the ticker's rate from H on, checked 9 of 9 times; Binance: the settlement row
    at its settlement time). A bar [T, T + bar) is charged, at its close, only rates in force before that close.
    Before the file's first row nothing is in force (no charge); the window itself is inside the file's coverage
    (coverage.check, in build_funding_accrual)."""

    def __init__(self, stamps_ns, rates_per_second, sources=None):
        import numpy as np
        self.sources = list(sources or [])   # the file's recorded sources over the run (coverage.sources)
        self._t = np.asarray(stamps_ns, dtype="int64")
        self._r = np.asarray(rates_per_second, dtype="float64")
        spans = np.diff(self._t).astype("float64") / 1e9                      # seconds each row is in force
        self._c = np.concatenate([[0.0], np.cumsum(self._r[:-1] * spans)]) if len(self._t) else np.zeros(0)

    def _integral(self, t_ns: int) -> float:
        import numpy as np
        k = int(np.searchsorted(self._t, t_ns, side="right")) - 1
        if k < 0:
            return 0.0
        return float(self._c[k] + self._r[k] * (t_ns - self._t[k]) / 1e9)

    def over(self, start, end):
        """The funding rate summed over [start, end) (a fraction of the notional; positive: longs pay). None when no
        rate is in force in the span (before the file's first row)."""
        a, b = pd.Timestamp(start).value, pd.Timestamp(end).value
        if not len(self._t) or b <= self._t[0]:
            return None
        return self._integral(b) - self._integral(a)


def build_funding_accrual(symbols, data_dir, start, end, exchange):
    """{symbol: FundingAccrual} from the funding file the strategy's own funding feed reads (FEED_REGISTRY's
    'funding_rate' factory for the run's exchange: Kraken -> local_data/krakenfutures_<SYMBOL>_funding_1h.csv). Local
    file only, inside its recorded coverage (data/coverage.py; outside it DataNotFetched names the capture tool), like
    every feed of a backtest. A coin with no rows raises: a funding-costed run must not silently charge nothing."""
    from data import coverage
    fetcher = FEED_REGISTRY['funding_rate'](symbols, start, end, data_dir, exchange=exchange, localStorage=True)
    out = {}
    for symbol in symbols:
        name = os.path.basename(fetcher._csv_path(symbol))
        coverage.check(data_dir, name, fetcher.start_date, fetcher._inclusive_end(fetcher.end_date), fetcher.data_tool)
        df = fetcher._load_local(symbol)
        if df is None or df.empty:
            raise ValueError(f"funding as a cost is on but {name} has no rows")
        df = df.dropna(subset=["funding_rate"]).sort_values("timestamp")   # a blank rate is no row: the last carries
        stamps = pd.to_datetime(df["timestamp"]).astype("int64").to_numpy()
        rates = df["funding_rate"].astype("float64").to_numpy() / float(fetcher.interval_seconds)
        out[symbol] = FundingAccrual(stamps, rates)
        out[symbol].sources = coverage.sources(data_dir, name, fetcher.start_date, fetcher.end_date)
    return out
