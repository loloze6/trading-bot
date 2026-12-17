"""
DvolFetcher
===========
Crypto's own implied volatility: Deribit's DVOL index of bitcoin (public API get_volatility_index_data, no key), the
options market's expected volatility of BTC over the next 30 days, in percent a year (the crypto counterpart of the
VIX). One market-wide feed, the same value for every coin:
  dvol  -- BTC's DVOL at each day's end (from 2021-03-24, the index's first day)
Rows: one per day, **stamped at the day's end** (00:00 UTC of the next day), the value the index had then (the daily
candle's close: measured 2026-12-17, the close of the candle of D equals the hourly candle's open at D + 1 day, 00:00
UTC). The current day's candle is still moving: not written. With window 0 and delay 0 the engine gives a value to
the first bar that starts at or after its stamp (on daily bars, day D reads the value at D's start, the end of D - 1;
on hourly bars, the hour starting at midnight): one bar later than the earliest possible, never earlier. Stored under the feed's name,
whatever the traded coin (DataManager serves a market-wide feed's only series to every coin). Cache:
local_data/deribit_DVOL_BTC_1d.csv, written by tools/fetch_dvol.py, read by a backtest inside its coverage only.

WHY THIS CAN'T LEAK: the index is computed and published by Deribit each second from its live option prices; a day's
row is the value at that day's end, stamped at that instant, so a bar reads it only when it closes at or after it.
Whether Deribit ever restated past values: not documented (two fetches 2026-12-17 gave the same closed days).
"""
import datetime
import json
import logging
import time
import urllib.request

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

URL = ("https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={currency}"
       "&start_timestamp={start}&end_timestamp={end}&resolution=1D")
FEEDS = {"dvol": "BTC"}     # feed name -> the index's currency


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
    logger.error(f"DvolFetcher: {url}: {err}")
    return None


class DvolFetcher(BaseFetcher):
    """BTC's DVOL as a market-wide feed (see the module's docstring)."""

    expected_gap_tolerance: float = 2.0

    #: The data tool that writes these files (base_fetcher.py, `data_tool`).
    data_tool = "trading-bot/tools/fetch_dvol.py"

    def __init__(self, start_date, end_date, feed: str = "dvol", localStorage: bool = False, data_dir: str = "data"):
        super().__init__(start_date=start_date, end_date=end_date, symbols=[feed], interval_seconds=86400,
                         localStorage=localStorage, data_dir=data_dir)
        self.feed = feed
        self.currency = FEEDS[feed]

    def cache_key(self, symbol: str) -> str:
        """One file per index, whatever the traded symbol (a market-wide value)."""
        return f"deribit_DVOL_{self.currency}_1d"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """The closed days whose end falls in [start, end], every page (the API gives 1,000 days a call, newest
        first, and a `continuation` to the older ones)."""
        lo = int(pd.Timestamp(start).timestamp() * 1000) - 86_400_000
        hi = int(pd.Timestamp(end).timestamp() * 1000)
        rows = {}
        for _ in range(20):
            r = _get(URL.format(currency=self.currency, start=lo, end=hi))
            res = (r or {}).get("result") or {}
            data = res.get("data") or []
            for t, _o, _h, _l, c in data:
                rows[int(t)] = float(c)
            cont = res.get("continuation")
            if not data or not cont or cont <= lo:
                break
            hi = int(cont)
        today = pd.Timestamp(datetime.datetime.now(datetime.timezone.utc).date())
        out = []
        for t in sorted(rows):
            day = pd.Timestamp(t, unit="ms")
            close_at = day + datetime.timedelta(days=1)       # the candle's close: the value at the day's end
            if close_at > today:                             # the current day's candle is still moving
                continue
            out.append({"timestamp": close_at, "date": day.strftime("%Y-%m-%d"), self.feed: rows[t]})
        x = pd.DataFrame(out)
        if x.empty:
            return x
        return x[(x["timestamp"] >= pd.Timestamp(start)) & (x["timestamp"] <= pd.Timestamp(end))].reset_index(drop=True)
