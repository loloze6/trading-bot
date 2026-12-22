"""
TradeCountFetcher
=================
The number of trades in each bar of the run, on the coin's own market (Kraken spot, the market of the backtest's bars),
as a feed (`trade_count`): the price files hold it (`number_of_trades`, Kraken's own count) but the engine's candles
carry open, high, low, close and volume only (data/data_manager.py, Candle), so no component could read it.

A feed on the run's bar (data/feed_registry.py: window BAR, as the market's columns): its factory receives
`bar_seconds`; it reads the same file the price path reads for that bar (data/coverage.data_bar: the largest bar with a
file that divides the run's bar, else the run's own bar's file), inside its coverage (data/coverage.check, as the price),
and adds up the counts of the file's rows inside each bar [T, T + bar). Computed on each read, never stored (it is
derived from a file already stored). A bar with no row (an hour without a trade, absent from Kraken's hourly files) has
no count (fill 'none'), as it has no price bar. APT's files hold no count at all (measured 2026-12-17).

Live: Kraken spot's public OHLC answer carries the same count per bar (`count`, its eighth field; no key); the live
run does not read feeds yet (live/portfolio.py).

WHY THIS CAN'T LEAK: the row stamped T counts the trades of [T, T + bar), all done by the bar's close, when the strategy
decides; the feed's window is one bar, so the causality guard refuses a later one.
"""
import os

import pandas as pd

from data import price_series
from data.fetchers.base_fetcher import BaseFetcher

_UNITS = ((86400, "d"), (3600, "h"), (60, "m"))


def _label(seconds: int) -> str:
    """86400 -> '1d', 14400 -> '4h', 3600 -> '1h' (the file names' bar labels)."""
    for size, unit in _UNITS:
        if seconds % size == 0:
            return f"{seconds // size}{unit}"
    raise ValueError(f"no bar label for {seconds} s")


class TradeCountFetcher(BaseFetcher):
    """The trades counted in each bar of the run (see the module's docstring)."""

    #: Computed from the coin's price file on this machine (base_fetcher.py, `outside_source`).
    outside_source = False

    def __init__(self, start_date, end_date, symbols, exchange: str, bar_seconds=None,
                 localStorage: bool = False, data_dir: str = "data"):
        super().__init__(start_date=start_date, end_date=end_date, symbols=symbols,
                         interval_seconds=bar_seconds or 0, localStorage=localStorage, data_dir=data_dir)
        self.exchange_id = exchange
        self.data_dir = price_series.folder(self.data_dir)   # the price path's own files (data/price_series.py)
        self.bar_seconds = None if bar_seconds is None else int(bar_seconds)

    def _key(self, symbol: str) -> str:
        return ("" if self.exchange_id == "binance" else f"{self.exchange_id}_") + symbol

    def cache_key(self, symbol: str) -> str:
        """The price file read (named for the logs and errors): the trade count is never stored."""
        from data import coverage
        bar = coverage.data_bar(self.data_dir, self._key(symbol), self.bar_seconds) or self.bar_seconds
        return f"{self._key(symbol)}_{_label(bar)}"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """Not used: the count is read from the local price file (_load_all)."""
        return pd.DataFrame()

    def _load_all(self):
        from data import coverage
        if not self.bar_seconds:
            raise ValueError("TradeCountFetcher needs the run's bar (bar_seconds): it is a feed on the run's bar "
                             "(data/feed_registry.py, BAR)")
        window_end = self._inclusive_end(self.end_date)
        for symbol in self.symbols:
            name = self.cache_key(symbol) + ".csv"
            coverage.check(self.data_dir, name, self.start_date, window_end)     # the price's own check
            path = os.path.join(self.data_dir, name)
            d = pd.read_csv(path, usecols=["timestamp", "number_of_trades"])
            d["timestamp"] = pd.to_datetime(d["timestamp"])
            d = d[(d["timestamp"] >= pd.Timestamp(self.start_date)) & (d["timestamp"] <= window_end)]
            d["timestamp"] = d["timestamp"].dt.floor(f"{self.bar_seconds}s")
            out = (d.groupby("timestamp", as_index=False)["number_of_trades"].sum(min_count=1)
                   .rename(columns={"number_of_trades": "trade_count"}))
            self.data_cache[symbol] = out
        self.data_loaded = True
