"""
WikipediaViewsFetcher
=====================
Attention: how many people read the coin's English Wikipedia article each day (Wikimedia's public pageviews API, agent
`user`, no key), per coin:
  wiki_views  -- the day's views of the coin's article and of every title redirecting to it, summed
Why the redirects: an article renamed keeps its old views under its old title (now a redirect): Polkadot's current title
has views from 2024-09 only, the sum from 2017-12 (measured 2026-12-18, session C,
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md). A day without a row in the API had no view: written as 0, from the coin's
first day with a view. Quality measured the same night (strategy_designer_v2/steps_cards/common/data_map.md, #3): whole
and unbroken on BTC, ETH, LTC, DOGE, XRP, BCH, FIL, ALGO; automated traffic is split out by Wikimedia only from
2020-05 (8 to 22 % of the people's count since): before, the count holds an unknown part of it.
Rows: one per day D, **stamped at the end of D + 1** (00:00 UTC of D + 2): Wikimedia publishes a day's counts during
the next day (not yet at 00:29 UTC of D + 1, measured), so the stamp is the first instant the count is surely there.
Cache: local_data/wikipedia_<SYMBOL>_views_1d.csv, written by tools/fetch_wikipedia_views.py. (2026-12-18: the data side
only; a feed name in data/feed_registry.py is left to the feed mechanism's merge.)

WHY THIS CAN'T LEAK: a day's count is final once published; each row is stamped a full day after the day ends, so a bar
reads it only when it closes after the count was published.
"""
import datetime
import json
import logging
import time
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd

from data.fetchers.base_fetcher import BaseFetcher

logger = logging.getLogger("trading_bot")

UA = {"User-Agent": "research-data-check/1.0"}
VIEWS = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{title}/daily/"
         "{start}/{end}")
TITLES = "https://en.wikipedia.org/w/api.php?{query}"
#: The coin's English article (its current title or one redirecting to it). Coins without an article found by name
#: (ATOM, CRV, LDO, NEAR on 2026-12-18) are left out.
ARTICLES = {"BTC": "Bitcoin", "ETH": "Ethereum", "XRP": "XRP Ledger", "ADA": "Cardano (blockchain platform)",
            "DOGE": "Dogecoin", "SOL": "Solana (blockchain platform)", "LTC": "Litecoin",
            "LINK": "Chainlink (blockchain)", "XLM": "Stellar (payment network)",
            "DOT": "Polkadot (blockchain platform)", "AVAX": "Avalanche (blockchain platform)",
            "SHIB": "Shiba Inu (cryptocurrency)", "UNI": "Uniswap", "TRX": "Tron (cryptocurrency)",
            "BCH": "Bitcoin Cash", "FIL": "Filecoin", "ALGO": "Algorand", "AAVE": "Aave", "GRT": "The Graph",
            "INJ": "Injective (blockchain)"}


def _get(url):
    """JSON at url; Wikimedia limits a host's rate (429 with Retry-After): waits as told."""
    for k in range(40):
        wait = 3 * (k + 1)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                time.sleep(1.5)
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            wait = int(e.headers.get("Retry-After") or wait) + 1
        except Exception:
            pass
        time.sleep(min(wait, 120))
    logger.error(f"WikipediaViewsFetcher: no answer: {url}")
    raise RuntimeError(url)


def titles(article):
    """The article's current title and every title redirecting to it."""
    q = urllib.parse.urlencode({"action": "query", "titles": article, "redirects": 1, "prop": "redirects",
                                "rdlimit": "max", "format": "json"})
    page = next(iter(_get(TITLES.format(query=q))["query"]["pages"].values()))
    if "missing" in page:
        return []
    return [page["title"]] + [r["title"] for r in page.get("redirects", [])]


class WikipediaViewsFetcher(BaseFetcher):
    """A coin's Wikipedia article's daily views, redirects summed (see the module's docstring)."""

    #: The data tool that writes these files (base_fetcher.py, `data_tool`).
    data_tool = "trading-bot/tools/fetch_wikipedia_views.py"

    def __init__(self, start_date, end_date, symbols, localStorage: bool = False, data_dir: str = "data"):
        super().__init__(start_date=start_date, end_date=end_date, symbols=symbols, interval_seconds=86400,
                         localStorage=localStorage, data_dir=data_dir)

    def cache_key(self, symbol: str) -> str:
        return f"wikipedia_{symbol}_views_1d"

    def _fetch_remote(self, symbol, start, end) -> pd.DataFrame:
        """Days D whose stamp (D + 2 days) falls in [start, end]; every day from the coin's first view, 0 where the API
        has no row."""
        article = ARTICLES.get(symbol[:-3])
        if article is None:
            return pd.DataFrame()
        lo = (pd.Timestamp(start) - datetime.timedelta(days=2)).strftime("%Y%m%d")
        last_day = min(pd.Timestamp(end) - datetime.timedelta(days=2),
                       pd.Timestamp(datetime.datetime.now(datetime.timezone.utc).date()) - datetime.timedelta(days=2))
        hi = last_day.strftime("%Y%m%d")
        if hi < lo:
            return pd.DataFrame()
        total = {}
        for t in titles(article):
            d = _get(VIEWS.format(title=urllib.parse.quote(t.replace(" ", "_"), safe=""), start=lo, end=hi)) or {}
            for i in d.get("items", []):
                day = pd.Timestamp(i["timestamp"][:8])
                total[day] = total.get(day, 0) + int(i["views"])
        if not total:
            return pd.DataFrame()
        days = pd.date_range(min(total), last_day, freq="D")
        x = pd.DataFrame({"timestamp": days + datetime.timedelta(days=2), "date": days.strftime("%Y-%m-%d"),
                          "wiki_views": [total.get(d, 0) for d in days]})
        return x[(x["timestamp"] >= pd.Timestamp(start)) & (x["timestamp"] <= pd.Timestamp(end))].reset_index(drop=True)
