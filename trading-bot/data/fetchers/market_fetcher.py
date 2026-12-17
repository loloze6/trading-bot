"""
MarketFetcher
=============
The market's columns (data/market.py) as an auxiliary feed: market_return, market_coins, coin_rank, for each traded
symbol, on the run's own bar.

A feed "on the run's bar" (data/feed_registry.py: window BAR): it is built from the bars of the market's coins at the
bar the run trades, so its factory receives `bar_seconds`, and each row, stamped at a bar's start, holds that bar's
values (its window is one bar). Its source is the local OHLCV files of the market's coins, read by the price path
(data/market.py); it is computed on each read and never stored (it is derived from files already stored: a cache
would be a second copy to keep in step), whatever `localStorage` says.

Usage (core/backtester.py registers it when a component declares one of its columns in consumes_feeds):
    fetcher = MarketFetcher('2024-01-01', '2024-12-31', symbols=['BTCUSD'], exchange='kraken',
                            bar_seconds=86400, data_dir='local_data')
    fetcher.get_data('BTCUSD')   # DataFrame: timestamp, market_return, market_coins, coin_rank

WHY THIS CAN'T LEAK: see data/market.py; the row stamped T uses the coins' bars stamped T and earlier only, and the
feed path's causality guard (window one bar) refuses a row whose bar would end after the traded bar's close.
"""
import collections
import logging

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

#: The last frames computed in this process, by (symbol, start, end, bar, exchange, data_dir): the three columns are
#: three feeds (three fetchers) built from one computation. Small (a run reads one symbol over one window).
_LAST: "collections.OrderedDict" = collections.OrderedDict()
_LAST_SIZE = 4


class MarketFetcher(BaseFetcher):
    """The market's columns for each symbol, on the run's bar (see the module's docstring)."""

    #: Computed from the coins' bar files on this machine (base_fetcher.py, `outside_source`).
    outside_source = False

    def __init__(self, start_date, end_date, symbols, exchange: str, bar_seconds=None,
                 localStorage: bool = False, data_dir: str = "data", rows_of=None):
        """`rows_of` (symbol -> completed candles, or None): the coins' candles when they are not the local files
        (the live proof's replay of a session's recorded candles: live/proof/portfolio_proof.py); None: the files."""
        super().__init__(start_date=start_date, end_date=end_date, symbols=symbols,
                         interval_seconds=bar_seconds or 0, localStorage=localStorage, data_dir=data_dir)
        self.exchange_id = exchange
        self.bar_seconds = None if bar_seconds is None else int(bar_seconds)
        self.rows_of = rows_of

    def cache_key(self, symbol: str) -> str:
        """Named for the logs and errors only: the market is never stored."""
        return f"{self.exchange_id}_{symbol}_market_{self.bar_seconds}s"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """Not used: the market is computed from the local files (_load_all)."""
        return pd.DataFrame()

    def _load_all(self):
        """Compute the market's columns for each symbol over the window; nothing is fetched from an exchange or
        written."""
        from data import market   # here, not at the top: data.market reads bars through data.data_manager, which
                                  # imports this package
        if not self.bar_seconds:
            raise ValueError("MarketFetcher needs the run's bar (bar_seconds): it is a feed on the run's bar "
                             "(data/feed_registry.py, BAR)")
        for symbol in self.symbols:
            key = (symbol, str(self.start_date), str(self.end_date), self.bar_seconds, self.exchange_id,
                   str(self.data_dir))
            frame = _LAST.pop(key, None) if self.rows_of is None else None
            if frame is None:
                frame = market.market_frame(symbol, self.start_date, self.end_date, self.bar_seconds, self.exchange_id,
                                            market.DATA_DIR if self.rows_of is not None else self.data_dir,
                                            rows_of=self.rows_of)
            if self.rows_of is None:
                _LAST[key] = frame
                while len(_LAST) > _LAST_SIZE:
                    _LAST.popitem(last=False)
            self.data_cache[symbol] = frame[["timestamp", *market.MARKET_COLUMNS]]
            logger.info(f"[MarketFetcher] {symbol}: {len(frame)} bars, market from "
                        f"{int(frame['market_coins'].max()) if len(frame) else 0} coins at most")
        self.data_loaded = True
