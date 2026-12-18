"""
MacroFetcher
============
Traditional markets' daily closes from FRED (the Federal Reserve Bank of St. Louis' public data, fredgraph.csv, no
key): one series per feed, the same value for every coin (a market-wide reading, like the Fear and Greed index):
  sp500  -- the S&P 500 index's close (FRED SP500; FRED keeps its last 10 years: from 2016-12)
  vix    -- the VIX, the options market's expected volatility of the S&P 500 over 30 days (FRED VIXCLS; from 1990)
Rows: one per US trading day, **stamped with the time the value became known on FRED**: FRED publishes a day's close
on the next US business day, so the close of day D is stamped at 23:00 UTC of the series' next trading day (the next
row's date; for the last row, the next weekday), with the observation day kept in a column `date` (2026-12-17: a fixed
delay of 2 days would have read Friday's close on Sunday, before FRED publishes it on Monday). The feed then needs no
delay (window 0, delay 0) and the live bot, reading FRED at a bar's close, sees exactly what the backtest gave that
bar. Weekends and holidays have no row; the feed carries the last value forward. Stored under the feed's name,
whatever the traded coin (DataManager serves a market-wide feed's only series to every coin, as the Fear and Greed
index). Cache: local_data/fred_<SERIES>_1d.csv, written by tools/fetch_macro.py, read by a backtest inside its
coverage only.

WHY THIS CAN'T LEAK: a market close is final once published (FRED keeps vintages of revised series; these two are
market closes, not revised); each row is stamped at 23:00 UTC of the day FRED publishes it (the next trading day), so a
bar reads it only when it closes after that time; the close itself was public 26 hours earlier (21:00 UTC on day D).
"""
import datetime
import io
import logging
import time

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
SERIES = {"sp500": "SP500", "vix": "VIXCLS"}     # feed name -> FRED series id
#: Series with a data tool and a local file but no feed name yet (2026-12-18, session C, the data side only: a feed name
#: in data/feed_registry.py, which reads SERIES only, is left to the feed mechanism's merge). Only series FRED does not
#: revise: the yields' values of 2016-2021 as published on 2022-01-03 (ALFRED) equal today's on 1,501 of 1,501 days
#: each (runs/night_20261218/data_mechanism/fred_more.json); the broad dollar (DTWEXBGS, revised on 1,472 of 1,492 days)
#: and the Nasdaq (617 of 1,512) are left out, as is Fed funds (DFF: a value every calendar day, published the next
#: business day, which the next-row stamp below does not express).
#:   us_10y_yield -- the 10-year Treasury yield, percent (FRED DGS10; from 1962)
#:   us_2y_yield  -- the 2-year Treasury yield, percent (FRED DGS2; from 1976)
DATA_SERIES = {"us_10y_yield": "DGS10", "us_2y_yield": "DGS2"}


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
        self.series = SERIES[feed] if feed in SERIES else DATA_SERIES[feed]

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
        x = x.dropna(subset=[self.feed]).reset_index(drop=True)
        # Stamped when FRED has it: 23:00 UTC of the next trading day (the next row's date; the next weekday for the last)
        nxt = x["timestamp"].shift(-1)
        last = x["timestamp"].iloc[-1]
        nxt.iloc[-1] = last + pd.offsets.BDay(1)
        x = pd.DataFrame({"timestamp": nxt + datetime.timedelta(hours=23), "date": x["timestamp"].dt.strftime("%Y-%m-%d"),
                          self.feed: x[self.feed]})
        return x[(x["timestamp"] >= pd.Timestamp(start)) & (x["timestamp"] <= pd.Timestamp(end))].reset_index(drop=True)
