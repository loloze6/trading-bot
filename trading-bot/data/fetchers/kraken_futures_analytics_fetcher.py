"""
KrakenFuturesAnalyticsFetcher
=============================
What the venue's own perpetual (Kraken Futures, PF_<COIN>USD: the market the live bot trades) recorded each day, from
its public analytics API (futures.kraken.com/api/charts/v1/analytics, no key):
  perp_buy_volume      -- the volume bought by takers (who crossed the spread to buy) over the day, in coins
  perp_sell_volume     -- the volume sold by takers over the day, in coins (buy + sell = the day's whole volume)
  liquidation_volume   -- the volume of positions closed by force (margin calls) over the day, in coins
  open_interest        -- the contracts open at the day's end (the close of the day's open-interest bucket), in coins
Four feeds share it (data/feed_registry.py). History: from each perpetual's first day on the API (2022-03-22 for the
first coins, 2023 for others); the API keeps its whole history (not a rolling window).

Rows: one per day, stamped at the day's start (00:00 UTC), aggregating [day, day + 1 day): the feeds' window is one day
(a row is read from the first bar closing at or after the day's end: on shorter bars, D6, from then on). Only closed days
are written: the API's current bucket is still filling. Cache: local_data/krakenfutures_<SYMBOL>_analytics_1d.csv,
written by tools/fetch_kraken_futures_analytics.py, read by a backtest inside its coverage only.

Not used: the API's `cvd` field, a running total counted from the query's own start (measured 2026-12-17: every past
bucket's value changed when the query started later), so it is not a point-in-time history; the buy and sell volumes
it is made of are (closed buckets unchanged across two fetches 30 minutes apart). `future-basis` is left out: rounded
to 0.01 % (40 distinct daily values on BTC since 2022) and carried by the funding rate.

WHY THIS CAN'T LEAK: a closed day's bucket holds that day's trades, liquidations and the open interest at its end; the
row stamped D is attached only to a bar closing at or after D + 1 day; closed buckets are not revised (checked).
"""
import datetime
import json
import logging
import time
import urllib.error
import urllib.request

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

URL = "https://futures.kraken.com/api/charts/v1/analytics/{sym}/{kind}?interval=86400&since={since}"
COLUMNS = ("perp_buy_volume", "perp_sell_volume", "liquidation_volume", "open_interest")


def perpetual(symbol: str) -> str:
    """The venue's perpetual of a symbol in the workflow's naming: BTCUSD -> PF_XBTUSD."""
    coin = symbol[:-3] if symbol.endswith("USD") else symbol
    return f"PF_{'XBT' if coin == 'BTC' else coin}USD"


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
    logger.error(f"KrakenFuturesAnalyticsFetcher: {url}: {err}")
    return None


def _series(sym, kind, start):
    """{day timestamp (s): value or dict} of one analytics kind from `start`, every page."""
    out, since = {}, int(pd.Timestamp(start).timestamp())
    for _ in range(50):
        r = _get(URL.format(sym=sym, kind=kind, since=since))
        res = (r or {}).get("result") or {}
        ts = res.get("timestamp") or []
        data = res.get("data")
        if not ts:
            break
        for i, t in enumerate(ts):
            out[t] = ({k: v[i] for k, v in data.items()} if isinstance(data, dict) else data[i])
        if not res.get("more"):
            break
        since = ts[-1] + 1
    return out


class KrakenFuturesAnalyticsFetcher(BaseFetcher):
    """The venue perpetual's daily flow, liquidations and open interest (see the module's docstring)."""

    expected_gap_tolerance: float = 2.0

    #: The data tool that writes these files (base_fetcher.py, `data_tool`).
    data_tool = "trading-bot/tools/fetch_kraken_futures_analytics.py"

    def __init__(self, start_date, end_date, symbols=None, localStorage: bool = False, data_dir: str = "data"):
        super().__init__(start_date=start_date, end_date=end_date, symbols=symbols or ["BTCUSD"],
                         interval_seconds=86400, localStorage=localStorage, data_dir=data_dir)
        self.exchange_id = "krakenfutures"

    def cache_key(self, symbol: str) -> str:
        return f"krakenfutures_{symbol}_analytics_1d"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """The closed days in [start, end] (a day is closed when it ended before now); empty when the venue lists no
        such perpetual."""
        sym = perpetual(symbol)
        flow = _series(sym, "cvd", start)
        if not flow:
            return pd.DataFrame()
        liq = _series(sym, "liquidation-volume", start)
        oi = _series(sym, "open-interest", start)
        today = pd.Timestamp(datetime.datetime.now(datetime.timezone.utc).date())
        rows = []
        for t in sorted(flow):
            day = pd.Timestamp(t, unit="s")
            if day + datetime.timedelta(days=1) > today:     # the current day's bucket is still filling: not written
                continue
            o = oi.get(t)
            rows.append({"timestamp": day,
                         "perp_buy_volume": float(flow[t]["buy_volume"]),
                         "perp_sell_volume": float(flow[t]["sell_volume"]),
                         "liquidation_volume": float(liq[t]) if t in liq else float("nan"),
                         "open_interest": float(o[3]) if isinstance(o, list) and len(o) == 4 else float("nan")})
        out = pd.DataFrame(rows)
        if out.empty:
            return out
        return out[(out["timestamp"] >= pd.Timestamp(start)) & (out["timestamp"] <= pd.Timestamp(end))]
