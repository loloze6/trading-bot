"""
MacroFetcher
============
Traditional markets' daily closes from FRED (the Federal Reserve Bank of St. Louis' public data, fredgraph.csv, no
key): one series per feed, the same value for every coin (a market-wide reading, like the Fear and Greed index):
  sp500  -- the S&P 500 index's close (FRED SP500; FRED keeps its last 10 years: from 2016-12)
  vix    -- the VIX, the options market's expected volatility of the S&P 500 over 30 days (FRED VIXCLS; from 1990)
Rows: one per US trading day, stamped with that day (00:00 UTC); weekends and US holidays have no row (the feed carries
the last close forward). Stored under the feed's name, whatever the traded coin (DataManager serves a market-wide feed's
only series to every coin, as the Fear and Greed index). Cache: local_data/fred_<SERIES>_1d.csv, written by tools/fetch_macro.py, read by a backtest
inside its coverage only.

When a close is known: the US markets close at 21:00 UTC (16:00 New York; the VIX 16:15) and FRED publishes the day's
value the next US business day. The feeds are declared with a delay of two days (data/feed_registry.py,
FEED_DELAY_SECONDS): the close of day D is first read by the daily bar of day D + 2 (decided at D + 3 00:00 UTC): one
day more cautious than the publication requires, as for the Fear and Greed index.

WHY THIS CAN'T LEAK: a market close is final once published (FRED keeps vintages of revised series; these two are
market closes, not revised); the two-day delay puts every value after its publication.
"""
import io
import logging
import time

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
SERIES = {"sp500": "SP500", "vix": "VIXCLS"}     # feed name -> FRED series id


def _get(url, tries=3):
    """The body at url. Measured 2026-12-17: FRED closes the connection, without an answer, of a client announcing
    itself as "research-client" (urllib or requests); the requests library's own agent is answered in about 9 s."""
    import requests
    err = None
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)   # the library's own agent: FRED drops "research-client" (measured)
            r.raise_for_status()
            return r.content
        except Exception as e:  # network: retry with backoff
            err = e
        time.sleep(2 ** i)
    logger.error(f"MacroFetcher: {url}: {err}")
    return None


class MacroFetcher(BaseFetcher):
    """One FRED daily series as a market-wide feed (see the module's docstring)."""

    #: Weekends and US holidays have no close: a hole of up to 4 days is the market's own.
    expected_gap_tolerance: float = 5.0

    #: The data tool that writes these files (base_fetcher.py, `data_tool`).
    data_tool = "trading-bot/tools/fetch_macro.py"

    def __init__(self, start_date, end_date, feed: str, localStorage: bool = False, data_dir: str = "data"):
        super().__init__(start_date=start_date, end_date=end_date, symbols=[feed], interval_seconds=86400,
                         localStorage=localStorage, data_dir=data_dir)
        self.feed = feed
        self.series = SERIES[feed]

    def cache_key(self, symbol: str) -> str:
        """One file per series, whatever the traded symbol (a market-wide value)."""
        return f"fred_{self.series}_1d"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        body = _get(URL.format(series=self.series))
        if body is None:
            return pd.DataFrame()
        x = pd.read_csv(io.BytesIO(body))
        x.columns = ["timestamp", self.feed]
        x["timestamp"] = pd.to_datetime(x["timestamp"])
        x[self.feed] = pd.to_numeric(x[self.feed], errors="coerce")
        x = x.dropna(subset=[self.feed])
        return x[(x["timestamp"] >= pd.Timestamp(start)) & (x["timestamp"] <= pd.Timestamp(end))].reset_index(drop=True)
