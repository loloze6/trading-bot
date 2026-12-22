"""
other_coins.py
==============
The other coins of a run's list, raw: each one's bars at the run's bar, for a strategy on one coin to read
(strategy_designer_v2/steps_cards/common/run_coins.md: "the market of a run is the coins of the run's own list").

A run's list is given by its caller (a research run's drawn coins, a common record's portfolio coins, a final test's
final coins, the live portfolio's coins). A strategy on coin X reads X's own bars, as always, and, through one feed
family (data/feed_registry.py, OTHER_COINS), the bars of the list's other coins: per other coin and per bar its
candle, in columns

    other_<field>_<k>     field in FIELDS (open, high, low, close, volume), k = 1..n

k is the coin's place among the other coins in the list's order (the list without X). A component reads the k
together (strategies/strategy_base.py, other_coins) and never a coin by name; the run's manifest says which coin each
k is (feeds.other_coins).

A coin has no values (NaN) at a bar when it has no bar there: before its 91st day (common/data_use.md: a coin's first
90 days are never used, "thin, erratic prices"), an hour without a trade, after its file ends, on days outside its
file's coverage. Nothing is aggregated here: the components aggregate.

How the bars are read: exactly as the traded coin's own (core/launcher.py, run_backtest): the local file of the largest
bar dividing the run's bar (data/coverage.data_bar), read by DataManager.fetch_historical_data (local file only,
coverage, holdout seal guards), built into the run's bars by CandleBuilder (the one aggregation engine). Live: the same
CandleBuilder on the closed candles the run fetched for the coins it trades (rows_of): no other fetch.

WHY THIS CAN'T LEAK: the row stamped T (a bar's start) holds each other coin's bar T, closed by T + bar, the close of
the traded coin's bar T, when the strategy decides on it. Whether a coin has values at T depends on its file only (its
first day, before T; its bar at T). The list is fixed by the run's caller before the run. The rows enter the strategy
through the feed path (DataManager._premerge_aux_feeds) declared with a window of one bar: its causality guard refuses
a row whose bar would end after the traded bar's close. tests/test_other_coins.py cuts the other coins' files after a
day and checks that no value and no decision before it changes.
"""
from __future__ import annotations

import csv
import datetime
from pathlib import Path
from typing import Callable, Optional, Sequence

import numpy as np
import pandas as pd

from data import coverage, price_series
from data.data_manager import CandleBuilder, DataManager
from data.fetchers.base_fetcher import BaseFetcher
from data.fetchers.ccxt_fetcher import CcxtFetcher

#: The folder the price path reads (DataManager.fetch_historical_data: trading-bot/local_data): one source for a coin's
#: bars, whoever reads them.
DATA_DIR = Path(__file__).resolve().parents[1] / "local_data"

#: The fields of a candle given per other coin, in this order.
FIELDS = ("open", "high", "low", "close", "volume")

#: A coin's first days never used (common/data_use.md, section 3: "thin, erratic prices no strategy could trade").
FIRST_DAYS_LEFT_OUT = 90


def others(symbol: str, coin_list: Sequence[str]) -> list:
    """The other coins of the list, in the list's order: the list without `symbol` (the coin the run trades). A coin
    listed twice is refused: the list is a set of coins in an order (a second column of the same coin would count it
    twice in every aggregate)."""
    if len(set(coin_list)) != len(coin_list):
        raise ValueError(f"the run's list names a coin twice: {list(coin_list)}")
    return [c for c in coin_list if c != symbol]


def column(field: str, k: int) -> str:
    """The column of the k-th other coin's field (k from 1)."""
    return f"other_{field}_{k}"


def columns(n: int) -> list:
    """Every column of n other coins: by coin, then by field."""
    return [column(f, k) for k in range(1, n + 1) for f in FIELDS]


def file_name(symbol: str, exchange: str, file_bar_seconds: int) -> str:
    """The local file of a symbol at a bar, named as CcxtFetcher names it (e.g. 'kraken_BTCUSD_1d.csv')."""
    prefix = "" if exchange == "binance" else f"{exchange}_"
    return f"{prefix}{symbol}_{CcxtFetcher._seconds_to_ccxt_timeframe(file_bar_seconds)}.csv"


def _first_row_day(path: Path) -> Optional[pd.Timestamp]:
    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader, None)
        row = next(reader, None)
    return None if row is None else pd.Timestamp(row[0][:10])


def first_day(symbol: str, exchange: str, data_dir=DATA_DIR) -> Optional[pd.Timestamp]:
    """The coin's first day of trading: the first row of its daily file; without one (a venue with hourly files only),
    the earliest first row of its 4h and 1h files; None without any file. Reads past dates only."""
    data_dir = price_series.folder(Path(data_dir))
    daily = data_dir / file_name(symbol, exchange, 86400)
    if daily.exists():
        return _first_row_day(daily)
    days = [_first_row_day(data_dir / file_name(symbol, exchange, b)) for b in (14400, 3600)
            if (data_dir / file_name(symbol, exchange, b)).exists()]
    days = [d for d in days if d is not None]
    return min(days) if days else None


def first_used_day(symbol: str, exchange: str, data_dir=DATA_DIR) -> Optional[pd.Timestamp]:
    """The coin's first day used: its first day plus FIRST_DAYS_LEFT_OUT (None: no daily file, never used)."""
    first = first_day(symbol, exchange, data_dir)
    return None if first is None else first + datetime.timedelta(days=FIRST_DAYS_LEFT_OUT)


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


def _empty() -> pd.DataFrame:
    return pd.DataFrame({"timestamp": pd.Series(dtype="datetime64[ns]"),
                         **{f: pd.Series(dtype=np.float64) for f in FIELDS}})


def coin_bars(symbol: str, start, end, bar_seconds: int, exchange: str, data_dir=DATA_DIR,
              file_bar_seconds: Optional[int] = None) -> pd.DataFrame:
    """The coin's bars of `bar_seconds` (timestamp = the bar's start, FIELDS) from start's bar to end, read and built as
    the traded coin's own bars are (see the module's docstring): from the files of `file_bar_seconds` (the traded
    coin's own in the run), else of the largest file bar dividing the run's bar (data/coverage.data_bar). Days outside
    its file's coverage are left out; an empty frame when nothing is covered."""
    data_dir = price_series.folder(data_dir)   # the traded coin's own series (data/price_series.py)
    file_bar = file_bar_seconds or coverage.data_bar(
        str(data_dir), ("" if exchange == "binance" else f"{exchange}_") + symbol, bar_seconds) or bar_seconds
    name = file_name(symbol, exchange, file_bar)
    if not (Path(data_dir) / name).exists():
        return _empty()
    reader = DataManager([symbol], interval_seconds=bar_seconds, mode="backtest", fetch_interval_seconds=file_bar)
    pieces = [reader.fetch_historical_data(symbol, a, b, exchange=exchange)
              for a, b in _covered_spans(data_dir, name, start, end)]
    pieces = [p for p in pieces if len(p)]
    if not pieces:
        return _empty()
    rows = pd.concat(pieces).sort_values("timestamp").drop_duplicates("timestamp")
    return bars_from_rows(symbol, rows, bar_seconds)


def bars_from_rows(symbol: str, rows: pd.DataFrame, bar_seconds: int) -> pd.DataFrame:
    """The bars of `bar_seconds` (timestamp = the bar's start, FIELDS) built from completed candles of a smaller or
    equal size (columns timestamp, open, high, low, close, volume), by CandleBuilder, the one aggregation engine: the
    backtest's files and the live run's fetched candles alike. The last bar is closed with the last row given: the
    caller gives rows up to a bar's end (live: only rows whose hour has passed)."""
    if not len(rows):
        return _empty()
    rows = rows.sort_values("timestamp")
    builder = CandleBuilder(interval_seconds=bar_seconds)
    cols = {c: rows[c].tolist() for c in ("timestamp", "open", "high", "low", "close", "volume") if c in rows.columns}
    for i in range(len(rows)):
        builder.add_values(symbol, CandleBuilder.row_values(lambda k, i=i: cols[k][i], cols.__contains__))
    if builder.get_current_candle(symbol) is not None:
        builder.flush_final_candle(symbol)
    candles = builder.completed_candles.get(symbol, [])
    return pd.DataFrame({"timestamp": pd.to_datetime([c.start_time for c in candles]),
                         **{f: np.array([getattr(c, f) for c in candles], dtype=np.float64) for f in FIELDS}})


def _align(ts: pd.Timestamp, bar_seconds: int) -> pd.Timestamp:
    """The start of the bar holding ts, on the epoch grid (CandleBuilder._align)."""
    ns = int(bar_seconds) * 1_000_000_000
    return pd.Timestamp((ts.value // ns) * ns)


def other_coins_frame(symbol: str, coin_list: Sequence[str], start, end, bar_seconds: int, exchange: str,
                      data_dir=DATA_DIR, rows_of: Optional[Callable] = None,
                      file_bar_seconds: Optional[int] = None) -> pd.DataFrame:
    """The other coins' bars for `symbol`'s run: one row per bar start in [start's bar, end], every bar of the run's
    grid (columns timestamp and columns(n)); a bar where no other coin traded is a row of empty values, so the feed
    path's backward join never repeats an earlier bar after the other coins' files end. The coins' bars: from the local files (coin_bars) in a backtest;
    with `rows_of` (symbol -> the completed candles a live run holds, or None), built from those candles by
    bars_from_rows. `file_bar_seconds`: the files' bar (coin_bars). A coin's values before its first used day
    (first_used_day, from its daily file in both) are left empty."""
    if Path(data_dir).resolve() != DATA_DIR.resolve():
        raise ValueError(f"the other coins are read from the price path's folder {DATA_DIR} only, not {data_dir}")
    t0, t1 = _align(pd.Timestamp(start), bar_seconds), BaseFetcher._inclusive_end(pd.Timestamp(end))
    coins = others(symbol, coin_list)
    parts = []
    for k, coin in enumerate(coins, start=1):
        if rows_of is None:
            bars = coin_bars(coin, start, end, bar_seconds, exchange, data_dir, file_bar_seconds)
        else:
            rows = rows_of(coin)
            bars = _empty() if rows is None or not len(rows) else bars_from_rows(
                coin, rows[pd.to_datetime(rows["timestamp"]) >= t0], bar_seconds)
        since = first_used_day(coin, exchange, data_dir)
        keep = (bars["timestamp"] >= t0) & (bars["timestamp"] <= t1)
        if since is None:
            keep &= False
        else:
            keep &= bars["timestamp"] >= since
        bars = bars[keep].set_index("timestamp")[list(FIELDS)]
        parts.append(bars.rename(columns={f: column(f, k) for f in FIELDS}))
    grid = pd.date_range(t0, _align(t1, bar_seconds), freq=f"{int(bar_seconds)}s", name="timestamp")
    frame = pd.concat(parts, axis=1) if parts else pd.DataFrame(index=grid)
    frame = frame.reindex(index=grid, columns=columns(len(coins))).astype(np.float64)
    return frame.reset_index()
