"""
OtherCoinsFetcher
=================
The other coins of the run's list, raw (data/other_coins.py), as one auxiliary feed family on the run's own bar: per
other coin its candle in the columns other_<field>_<k> (data/feed_registry.py, OTHER_COINS).

A feed family: one fetcher, several columns (the whale precedent: one fetcher behind several registered names). The
columns depend on the run (the list and the traded coin), so the fetcher names them (`columns`) and
BacktestEngine.load_data registers each. A feed on the run's bar (window BAR): its factory receives `bar_seconds`;
each row, stamped at a bar's start, holds that bar. Its source is the local OHLCV files of the list's coins, read by the
price path; it is computed on each read and never stored (it is the files themselves, rebuilt at the run's bar),
whatever `localStorage` says.

Usage (core/backtester.py registers it when a component declares 'other_coins' in consumes_feeds):
    fetcher = OtherCoinsFetcher('2024-01-01', '2024-12-31', symbols=['BTCUSD'], exchange='kraken',
                                bar_seconds=86400, coin_list=['BTCUSD', 'ETHUSD', 'XRPUSD'], data_dir='local_data')
    fetcher.columns                 # ['other_open_1', ..., 'other_volume_2']
    fetcher.coins                   # {1: 'ETHUSD', 2: 'XRPUSD'}
    fetcher.get_data('BTCUSD')      # DataFrame: timestamp + the columns

WHY THIS CAN'T LEAK: see data/other_coins.py; the row stamped T holds the other coins' bars T only, and the feed path's
causality guard (window one bar) refuses a row whose bar would end after the traded bar's close.
"""
import collections
import logging

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

#: The last frames computed in this process, by (symbol, list, start, end, bar, exchange, data_dir): every column of
#: the family is a registered feed reading the same frame. Small (a run reads one symbol over one window).
_LAST: "collections.OrderedDict" = collections.OrderedDict()
_LAST_SIZE = 4


class OtherCoinsFetcher(BaseFetcher):
    """The other coins' bars for one traded symbol, on the run's bar (see the module's docstring)."""

    #: Computed from the coins' bar files on this machine (base_fetcher.py, `outside_source`; declared in the merge
    #: of 2026-12-18 with the data map's line, which reads a feed fetched from outside from its stored file only).
    outside_source = False

    def __init__(self, start_date, end_date, symbols, exchange: str, bar_seconds=None, coin_list=None,
                 localStorage: bool = False, data_dir: str = "data", rows_of=None, file_bar_seconds=None):
        """`coin_list`: the run's list of coins (symbols, e.g. 'BTCUSD'), required. `file_bar_seconds`: the bar of the
        files the traded coin's own bars are built from in this run (its DataManager's fetch interval), so each other
        coin is built from the same size of candles; None: the largest file bar dividing the run's bar
        (data/coverage.data_bar), run_backtest's own default. `rows_of` (symbol -> completed candles, or None): the
        coins' candles when they are not the local files (a live run's own candles; the live proof's replay of a
        session's recorded candles); None: the files."""
        from data import other_coins
        super().__init__(start_date=start_date, end_date=end_date, symbols=symbols,
                         interval_seconds=bar_seconds or 0, localStorage=localStorage, data_dir=data_dir)
        if len(symbols) != 1:
            raise ValueError(f"OtherCoinsFetcher reads the other coins of one traded symbol, got {list(symbols)}")
        self.exchange_id = exchange
        self.bar_seconds = None if bar_seconds is None else int(bar_seconds)
        self.coin_list = () if coin_list is None else tuple(coin_list)
        self._given = bar_seconds is not None and coin_list is not None   # checked when read (_load_all)
        self.rows_of = rows_of
        self.file_bar_seconds = None if file_bar_seconds is None else int(file_bar_seconds)
        self.coins = dict(enumerate(other_coins.others(symbols[0], self.coin_list), start=1))
        self.columns = other_coins.columns(len(self.coins))

    def cache_key(self, symbol: str) -> str:
        """Named for the logs and errors only: the frame is never stored."""
        return f"{self.exchange_id}_{symbol}_other_coins_{self.bar_seconds}s"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """Not used: the frame is built from the local files or the run's candles (_load_all)."""
        return pd.DataFrame()

    def _load_all(self):
        """Build the other coins' frame for the traded symbol over the window; nothing is fetched or written."""
        from data import other_coins   # here, not at the top: data.other_coins reads bars through
                                       # data.data_manager, which imports this package
        if not self._given:
            raise ValueError("OtherCoinsFetcher needs the run's bar (bar_seconds: a feed on the run's bar, "
                             "data/feed_registry.py, BAR) and the run's list of coins (coin_list: common/run_coins.md)")
        for symbol in self.symbols:
            key = (symbol, self.coin_list, str(self.start_date), str(self.end_date), self.bar_seconds,
                   self.file_bar_seconds, self.exchange_id, str(self.data_dir))
            frame = _LAST.pop(key, None) if self.rows_of is None else None
            if frame is None:
                frame = other_coins.other_coins_frame(
                    symbol, self.coin_list, self.start_date, self.end_date, self.bar_seconds, self.exchange_id,
                    other_coins.DATA_DIR if self.rows_of is not None else self.data_dir, rows_of=self.rows_of,
                    file_bar_seconds=self.file_bar_seconds)
            if self.rows_of is None:
                _LAST[key] = frame
                while len(_LAST) > _LAST_SIZE:
                    _LAST.popitem(last=False)
            self.data_cache[symbol] = frame
            logger.info(f"[OtherCoinsFetcher] {symbol}: {len(frame)} bars of {len(self.coins)} other coins")
        self.data_loaded = True
