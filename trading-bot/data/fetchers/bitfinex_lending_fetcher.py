"""
BitfinexLendingFetcher
======================
The price of leverage: the rate traders pay on Bitfinex to borrow dollars for 30 days to trade on margin (Bitfinex's
public candles of its funding book, `candles/trade:1D:fUSD:p30/hist`, no key), a rate per day (0.00025 is 0.025 % a
day, about 9 % a year). High when traders want leverage. One market-wide series, the same value for every coin:
  bitfinex_usd_lending  -- the day's last traded 30-day dollar loan rate (the daily candle's close)
History from 2016-07-31 (12 days missing, 9 of them after Bitfinex's hack of 2016-08-02). Measured 2026-12-18 (session C,
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md): its weekly mean moves with the 19 portfolio coins' mean funding at 0.29
(levels) and 0.30 (changes): a related but distinct reading of leverage demand.
Rows: one per day, **stamped at the day's end** (00:00 UTC of the next day), the candle's close (the last loan traded
that day). The current day's candle is still moving: not written. Stored under the series' name, whatever the traded
coin. Cache: local_data/bitfinex_fUSD_p30_1d.csv, written by tools/fetch_bitfinex_lending.py. (2026-12-18: the data
side only; a feed name in data/feed_registry.py is left to the feed mechanism's merge.)

WHY THIS CAN'T LEAK: a candle's close is the last loan traded before the day's end, final at that instant; the row is
stamped at that instant, so a bar reads it only when it closes at or after it. Loans traded are not revised.
"""
import datetime
import json
import logging
import time
import urllib.request

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

URL = "https://api-pub.bitfinex.com/v2/candles/trade:1D:{key}/hist?limit=10000&sort=1&start={start}&end={end}"
SERIES = {"bitfinex_usd_lending": "fUSD:p30"}     # series name -> the funding book's candle key


def _get(url, tries=4):
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}),
                                        timeout=60) as r:
                return json.loads(r.read())
        except Exception as e:  # network: retry with backoff
            err = e
        time.sleep(2 ** i)
    logger.error(f"BitfinexLendingFetcher: {url}: {err}")
    return None


class BitfinexLendingFetcher(BaseFetcher):
    """Bitfinex's 30-day dollar lending rate, a market-wide daily series (see the module's docstring)."""

    expected_gap_tolerance: float = 10.0     # 9 days missing in 2016-08 (Bitfinex's hack): the source's own hole

    #: The data tool that writes this file (base_fetcher.py, `data_tool`).
    data_tool = "trading-bot/tools/fetch_bitfinex_lending.py"

    def __init__(self, start_date, end_date, series: str = "bitfinex_usd_lending", localStorage: bool = False,
                 data_dir: str = "data"):
        super().__init__(start_date=start_date, end_date=end_date, symbols=[series], interval_seconds=86400,
                         localStorage=localStorage, data_dir=data_dir)
        self.series = series
        self.key = SERIES[series]

    def cache_key(self, symbol: str) -> str:
        """One file per series, whatever the traded symbol (a market-wide value)."""
        return "bitfinex_" + self.key.replace(":", "_") + "_1d"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """The closed days whose end falls in [start, end] (one call: up to 10,000 days)."""
        lo = int(pd.Timestamp(start).timestamp() * 1000) - 86_400_000
        hi = int(pd.Timestamp(end).timestamp() * 1000)
        rows = _get(URL.format(key=self.key, start=lo, end=hi)) or []
        today = pd.Timestamp(datetime.datetime.now(datetime.timezone.utc).date())
        out = []
        for t, _open, close, _high, _low, _vol in rows:      # Bitfinex's candle: time, open, close, high, low, volume
            day = pd.Timestamp(int(t), unit="ms")
            close_at = day + datetime.timedelta(days=1)       # the candle's close: the last loan of the day
            if close_at > today:                             # the current day's candle is still moving
                continue
            out.append({"timestamp": close_at, "date": day.strftime("%Y-%m-%d"), self.series: float(close)})
        x = pd.DataFrame(out)
        if x.empty:
            return x
        return x[(x["timestamp"] >= pd.Timestamp(start)) & (x["timestamp"] <= pd.Timestamp(end))].reset_index(drop=True)
