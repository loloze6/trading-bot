"""
TakerVolumeFetcher
==================
Buying against selling volume (the aggressor side) of a coin, one row per day: the volume bought by takers (orders
that crossed the spread to buy) and the whole volume, on the coin's Binance spot pair against USDT, from Binance's
public archive (data.binance.vision, monthly daily-bar files, no key). Two feeds share it (data/feed_registry.py):
`taker_buy_volume` and `taker_total_volume`, in coin units; a component divides their sums over its window, so the
share bought by takers is weighted by volume on any bar size the feed allows.

Why Binance spot: our Kraken bar files carry no aggressor side (Kraken's OHLCVT archive gives none; their taker_buy_*
columns are empty), and Kraken's trade history, which has it, takes about 135 hours of paging for the 24 live coins
(strategy_designer_v2/steps_cards/common/data_map.md). Binance spot is the largest spot market of these coins: its
flow is a market-wide reading of the coin, not the venue's own (the live bot would read the same series from Binance's
API: its reachability from the live host is an open question for the operator; this machine gets 451 from the API,
not from the archive).

Rows: one per day, stamped at the day's start (00:00 UTC), aggregating [day, day + 1 day): the feed's window is one
day (FEED_WINDOW_SECONDS 86400), so the causality guard attaches a row only to a bar that closes at or after the day's
end: daily bars (and longer) only; an hourly bar is refused. Cache: local_data/binance_<PAIR>_taker_1d.csv, written by
tools/fetch_taker_volume.py, read by a backtest inside its coverage only (core/backtester.py, `outside_source`).

WHY THIS CAN'T LEAK: a day's volumes are the trades of that day, final at its end (a published archive file is not
revised); the row stamped D holds [D, D + 1 day) and is attached only to a bar whose close is at or after D + 1 day.
"""
import datetime
import io
import logging
import re
import time
import urllib.error
import urllib.request
import zipfile

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

ARCHIVE = "https://data.binance.vision"
LISTING = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?prefix=data/spot/monthly/klines/{pair}/1d/"
COLUMNS = ("taker_buy_volume", "taker_total_volume")


def binance_spot_pair(symbol: str) -> str:
    """The Binance spot pair of a symbol in the workflow's naming: BTCUSD (Kraken) -> BTCUSDT."""
    coin = symbol[:-3] if symbol.endswith("USD") else symbol[:-4] if symbol.endswith("USDT") else symbol
    return f"{coin}USDT"


def _get(url: str, tries: int = 4):
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}),
                                        timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except Exception as e:  # network: retry with backoff
            err = e
        time.sleep(2 ** i)
    logger.error(f"TakerVolumeFetcher: {url}: {err}")
    return None


class TakerVolumeFetcher(BaseFetcher):
    """Taker-buy and total volume per day of the symbol's Binance spot pair (see the module's docstring)."""

    #: A day with no trade on Binance has no row (rare: listings, outages); a hole of one day is not a gap to fetch.
    expected_gap_tolerance: float = 2.0

    #: The data tool that writes these files (base_fetcher.py, `data_tool`).
    data_tool = "trading-bot/tools/fetch_taker_volume.py"

    def __init__(self, start_date, end_date, symbols=None, localStorage: bool = False, data_dir: str = "data"):
        super().__init__(start_date=start_date, end_date=end_date, symbols=symbols or ["BTCUSD"],
                         interval_seconds=86400, localStorage=localStorage, data_dir=data_dir)
        self.exchange_id = "binance"

    def cache_key(self, symbol: str) -> str:
        return f"binance_{binance_spot_pair(symbol)}_taker_1d"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """The days in [start, end] from the archive's monthly files of the pair (8 at a time); empty when Binance
        lists no such pair or no month in the period."""
        pair = binance_spot_pair(symbol)
        listing = _get(LISTING.format(pair=pair))
        keys = sorted(re.findall(r"<Key>([^<]+\.zip)</Key>", (listing or b"").decode()))
        first = pd.Timestamp(start).to_period("M")
        last = pd.Timestamp(end).to_period("M")
        keys = [k for k in keys if first <= pd.Period(k[-11:-4], "M") <= last]
        if not keys:
            return pd.DataFrame()

        def month(k):
            body = _get(f"{ARCHIVE}/{k}")
            if body is None:
                return None
            z = zipfile.ZipFile(io.BytesIO(body))
            return pd.read_csv(z.open(z.namelist()[0]), header=None)

        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(8) as pool:
            parts = [p for p in pool.map(month, keys) if p is not None]
        if not parts:
            return pd.DataFrame()
        x = pd.concat(parts, ignore_index=True)
        t = pd.to_numeric(x[0])
        t = t.where(t < 1e14, t // 1000)          # the archive's times are in microseconds from 2025, milliseconds before
        out = pd.DataFrame({"timestamp": pd.to_datetime(t, unit="ms"),
                            "taker_buy_volume": pd.to_numeric(x[9]), "taker_total_volume": pd.to_numeric(x[5])})
        out = out.drop_duplicates("timestamp").sort_values("timestamp").reset_index(drop=True)
        return out[(out["timestamp"] >= pd.Timestamp(start)) & (out["timestamp"] <= pd.Timestamp(end))]
