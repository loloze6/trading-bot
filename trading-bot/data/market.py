"""
market.py
=========
The market a strategy can read: the definition (config/market.yaml) and its computation.

The market is the average move of the coins of config/market.yaml (the portfolio group: never a final coin), each
counting equally, each from its 91st day of trading on Kraken (its first day in its daily file plus
`days_before_counting`), at the bars where it traded. At a bar it gives three columns, each one auxiliary feed
(data/feed_registry.py, MARKET_FEEDS):

    market_return  the market's move over the bar: the average, over the coins that count at that bar, of
                   log(close / that coin's previous close)
    market_coins   how many coins count at that bar (0 when none: the two others are then empty, NaN)
    coin_rank      the traded coin's place among the market's other coins over the bar: the share of them whose
                   move is below the coin's (a tie counts half), 0 the weakest, 1 the strongest; NaN when the coin
                   has no move at that bar or no other coin counts

A coin's move over a bar is measured from its previous bar's close (after a hole: the move since its last trade), when
that close is at most MAX_MOVE_DAYS old; a coin back after a longer hole starts again (no move at its first bar back).
A coin with no bar at a bar (not listed yet, in its first 90 days, an hour without a trade, its file ended, days outside
its file's coverage) does not count there.

How the bars are read: exactly as the traded coin's own (core/launcher.py, run_backtest): the local file of the
largest bar dividing the run's bar (data/coverage.data_bar), read by DataManager.fetch_historical_data (local file
only, coverage, holdout seal guards), built into the run's bars by CandleBuilder (the one aggregation engine).

WHY THIS CAN'T LEAK: the row stamped T (a bar's start) is computed from the coins' bars stamped T and earlier, every
one of them closed by T + bar, the close of the traded coin's bar T, when the strategy decides on it. Whether a coin
counts at T depends on its first day (before T) and on its having a bar at T; the coins and their equal weights are
fixed in advance. The rows enter the strategy through the feed path (DataManager._premerge_aux_feeds) declared with a
window of one bar: its causality guard refuses a row whose bar would end after the traded bar's close.
tests/test_market_layer.py cuts the other coins' data after a day and checks that no value and no decision before it
changes.
"""
from __future__ import annotations

import csv
import datetime
import logging
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional

import numpy as np
import pandas as pd
import yaml

from data import coverage
from data.data_manager import CandleBuilder, DataManager
from data.fetchers.base_fetcher import BaseFetcher
from data.fetchers.ccxt_fetcher import CcxtFetcher

logger = logging.getLogger("trading_bot")

MARKET_CONFIG = Path(__file__).resolve().parents[1] / "config" / "market.yaml"

#: The folder the price path reads (DataManager.fetch_historical_data: trading-bot/local_data). The market reads its
#: coins there too, and only there: one source for a coin's bars, whoever reads them.
DATA_DIR = Path(__file__).resolve().parents[1] / "local_data"

#: The columns, each one feed (data/feed_registry.py, MARKET_FEEDS).
MARKET_COLUMNS = ("market_return", "market_coins", "coin_rank")

#: The longest span a move is measured over. A read starts this long (and one bar) before the window, so a coin's move
#: at the window's first bar is the same whatever the window's start (the market does not depend on where a run
#: starts), without reading each coin's whole file.
MAX_MOVE_DAYS = 30


class MarketUnavailableError(RuntimeError):
    """The run's venue has no market defined (config/market.yaml names one exchange)."""


@dataclass(frozen=True)
class Market:
    """The market's definition, as config/market.yaml writes it."""
    exchange: str
    quote: str
    coins: tuple
    days_before_counting: int
    weights: str

    @property
    def symbols(self) -> tuple:
        """The coins as the bot's symbols (e.g. 'BTCUSD')."""
        return tuple(f"{c}{self.quote}" for c in self.coins)


def load_market(path=MARKET_CONFIG) -> Market:
    doc = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    market = Market(exchange=str(doc["exchange"]), quote=str(doc["quote"]), coins=tuple(doc["coins"]),
                    days_before_counting=int(doc["days_before_counting"]), weights=str(doc["weights"]))
    if market.weights != "equal":
        raise ValueError(f"{path}: weights '{market.weights}': only 'equal' is defined")
    if len(set(market.coins)) != len(market.coins):
        raise ValueError(f"{path}: a coin is listed twice")
    return market


def file_name(symbol: str, exchange: str, file_bar_seconds: int) -> str:
    """The local file of a symbol at a bar, named as CcxtFetcher names it (e.g. 'kraken_BTCUSD_1d.csv')."""
    prefix = "" if exchange == "binance" else f"{exchange}_"
    return f"{prefix}{symbol}_{CcxtFetcher._seconds_to_ccxt_timeframe(file_bar_seconds)}.csv"


def first_day(symbol: str, exchange: str, data_dir) -> Optional[pd.Timestamp]:
    """The coin's first day of trading: the first row of its daily file (None without one). Reads one past date."""
    path = Path(data_dir) / file_name(symbol, exchange, 86400)
    if not path.exists():
        return None
    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader)
        row = next(reader, None)
    return None if row is None else pd.Timestamp(row[0][:10])


def _covered_spans(data_dir, name: str, start, end) -> list:
    """The covered parts of [start, end] of a file, as (start, end) day strings (data/coverage.py)."""
    lo, hi = pd.Timestamp(start).date(), pd.Timestamp(end).date()
    spans, cur = [], lo
    for a, b in coverage.missing(data_dir, name, lo, hi) + [(hi + datetime.timedelta(days=2), None)]:
        if a > cur:
            spans.append((str(cur), str(min(hi, a - datetime.timedelta(days=1)))))
        if b is None:
            break
        cur = b + datetime.timedelta(days=1)
    return spans


def coin_bars(symbol: str, start, end, bar_seconds: int, exchange: str, data_dir=DATA_DIR) -> pd.DataFrame:
    """The coin's bars of `bar_seconds` (columns timestamp = the bar's start, close) from MAX_MOVE_DAYS and one bar
    before `start`'s bar to `end`, built as the traded coin's own bars are (see the module's docstring). Days outside
    its file's coverage are left out; an empty frame when nothing is covered."""
    file_bar = coverage.data_bar(str(data_dir), ("" if exchange == "binance" else f"{exchange}_") + symbol,
                                 bar_seconds) or bar_seconds
    name = file_name(symbol, exchange, file_bar)
    if not (Path(data_dir) / name).exists():
        return pd.DataFrame(columns=["timestamp", "close"])
    reader = DataManager([symbol], interval_seconds=bar_seconds, mode="backtest", fetch_interval_seconds=file_bar)
    lo = _first_read(start, bar_seconds)
    pieces = [reader.fetch_historical_data(symbol, a, b, exchange=exchange)
              for a, b in _covered_spans(data_dir, name, lo, end)]
    pieces = [p for p in pieces if len(p)]
    if not pieces:
        return pd.DataFrame(columns=["timestamp", "close"])
    rows = pd.concat(pieces).sort_values("timestamp").drop_duplicates("timestamp")
    return bars_from_rows(symbol, rows[rows["timestamp"] >= lo], bar_seconds)


def _first_read(start, bar_seconds: int) -> pd.Timestamp:
    """The first instant a run's market reads: MAX_MOVE_DAYS and one bar before the start's bar."""
    return (_align(pd.Timestamp(start), bar_seconds) - datetime.timedelta(days=MAX_MOVE_DAYS)
            - datetime.timedelta(seconds=int(bar_seconds)))


def bars_from_rows(symbol: str, rows: pd.DataFrame, bar_seconds: int) -> pd.DataFrame:
    """The bars of `bar_seconds` (timestamp = the bar's start, close) built from completed candles of a smaller or
    equal size (columns timestamp, open, high, low, close, volume), by CandleBuilder, the one aggregation engine: the
    backtest's files and the live run's fetched candles alike. The last bar is closed with the last row given: the
    caller gives rows up to a bar's end (live: only rows whose hour has passed)."""
    rows = rows.sort_values("timestamp")
    builder = CandleBuilder(interval_seconds=bar_seconds)
    cols = {c: rows[c].tolist() for c in ("timestamp", "open", "high", "low", "close", "volume") if c in rows.columns}
    for i in range(len(rows)):
        builder.add_values(symbol, CandleBuilder.row_values(lambda k, i=i: cols[k][i], cols.__contains__))
    if builder.get_current_candle(symbol) is not None:
        builder.flush_final_candle(symbol)
    candles = builder.completed_candles.get(symbol, [])
    return pd.DataFrame({"timestamp": pd.to_datetime([c.start_time for c in candles]),
                         "close": np.array([c.close for c in candles], dtype=np.float64)})


def _align(ts: pd.Timestamp, bar_seconds: int) -> pd.Timestamp:
    """The start of the bar holding ts, on the epoch grid (CandleBuilder._align)."""
    ns = int(bar_seconds) * 1_000_000_000
    return pd.Timestamp((ts.value // ns) * ns)


def moves(bars: pd.DataFrame) -> pd.Series:
    """Each bar's move: log(close / the previous bar's close), indexed by the bar's start; NaN at the first bar, when
    the previous bar is more than MAX_MOVE_DAYS earlier, or when a close is not a positive number."""
    index = pd.DatetimeIndex(bars["timestamp"])
    close = pd.Series(bars["close"].to_numpy(dtype=np.float64), index=index)
    close = close.where(close > 0)
    recent = pd.Series(index, index=index).diff() <= datetime.timedelta(days=MAX_MOVE_DAYS)
    return np.log(close).diff().where(recent)


def market_columns(member_moves: Dict[str, pd.Series], counts_from: Dict[str, Optional[pd.Timestamp]],
                   coin_moves: pd.Series, coin: str) -> pd.DataFrame:
    """The three columns at each bar start (index), from the market's coins' moves (symbol -> moves), the day each
    coin counts from (None: never) and the traded coin's own moves. Pure: every row uses only the moves at that bar."""
    wide = pd.DataFrame(member_moves).sort_index()
    for symbol in wide.columns:
        since = counts_from.get(symbol)
        wide[symbol] = wide[symbol].where(wide.index >= since) if since is not None else np.nan
    index = wide.index.union(coin_moves.index)
    wide = wide.reindex(index)
    own = coin_moves.reindex(index)
    counted = wide.notna().sum(axis=1)
    others = wide.drop(columns=[coin], errors="ignore")
    n_others = others.notna().sum(axis=1)
    below = others.lt(own, axis=0).sum(axis=1) + 0.5 * others.eq(own, axis=0).sum(axis=1)
    rank = (below / n_others.where(n_others > 0)).where(own.notna())
    return pd.DataFrame({"market_return": wide.mean(axis=1, skipna=True).where(counted > 0),
                         "market_coins": counted.astype(np.float64),
                         "coin_rank": rank}, index=index)


def market_frame(symbol: str, start, end, bar_seconds: int, exchange: str, data_dir=DATA_DIR,
                 market: Optional[Market] = None, rows_of=None) -> pd.DataFrame:
    """The market's columns for `symbol`'s run: one row per bar start in [start's bar, end] (columns timestamp and
    MARKET_COLUMNS). The coins' bars: from the local files (coin_bars) in a backtest; with `rows_of` (symbol -> the
    completed candles a live run fetched, or None), built from those candles by bars_from_rows. Each coin's first day
    is read from its daily file in both."""
    if Path(data_dir).resolve() != DATA_DIR.resolve():
        raise ValueError(f"the market reads the price path's folder {DATA_DIR} only, not {data_dir}")
    market = market or load_market()
    if exchange != market.exchange:
        raise MarketUnavailableError(f"the market is defined on '{market.exchange}' (config/market.yaml); this run is "
                                     f"on '{exchange}'")
    offset = datetime.timedelta(days=market.days_before_counting)
    member_moves, counts_from = {}, {}
    lo = _first_read(start, bar_seconds)

    def bars(s):
        if rows_of is None:
            return coin_bars(s, start, end, bar_seconds, exchange, data_dir)
        rows = rows_of(s)
        if rows is None or not len(rows):
            return pd.DataFrame(columns=["timestamp", "close"])
        return bars_from_rows(s, rows[pd.to_datetime(rows["timestamp"]) >= lo], bar_seconds)

    for member in market.symbols:
        member_moves[member] = moves(bars(member))
        first = first_day(member, exchange, data_dir)
        counts_from[member] = None if first is None else first + offset
    own = member_moves[symbol] if symbol in member_moves else moves(bars(symbol))
    columns = market_columns(member_moves, counts_from, own, symbol)
    t0, t1 = _align(pd.Timestamp(start), bar_seconds), BaseFetcher._inclusive_end(pd.Timestamp(end))
    columns = columns[(columns.index >= t0) & (columns.index <= t1)]
    return columns.rename_axis("timestamp").reset_index()

