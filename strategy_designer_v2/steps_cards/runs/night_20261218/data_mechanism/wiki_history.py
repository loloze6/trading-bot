"""Stage (d), series #3: Wikipedia page views of each coin's article (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

History: the English article's daily views by people (agent `user`), Wikimedia's pageviews API (from 2015-07-01), and,
because an article renamed keeps its old views under its old title (now a redirect), the views of every title that
redirects to the article today, summed by day (MediaWiki API: the article's current title and its redirects).

The quality checks, fixed before reading:
  Q1 breaks: on the summed series, the days where the 30-day median falls below a tenth of the 90-day median before it
     (a rename or an outage not caught); expected 0;
  Q2 the title alone against the sum: the first day the article's current title alone has views, against the sum's
     (how much history the redirects give back);
  Q3 machines: from 2020-05-01 Wikimedia splits automated traffic out of `user` (agent `automated`); the median share
     of `automated` in user + automated, and the largest day, per coin (before 2020-05 `user` holds some of it).
The 19 portfolio coins of the live list get values; the five final coins only their first dates.

  python3 -I .../wiki_history.py      -> wiki_history.json   (public endpoints, no key; a generic client name)
Why this cannot leak: it reads published counts of past days; no decision reads it.
"""
import json
import statistics
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"]
UA = {"User-Agent": "research-data-check/1.0"}
WIKI = {"BTC": "Bitcoin", "ETH": "Ethereum", "XRP": "XRP Ledger", "ADA": "Cardano (blockchain platform)",
        "DOGE": "Dogecoin", "SOL": "Solana (blockchain platform)", "LTC": "Litecoin", "LINK": "Chainlink (blockchain)",
        "XLM": "Stellar (payment network)", "DOT": "Polkadot (blockchain platform)",
        "AVAX": "Avalanche (blockchain platform)", "SHIB": "Shiba Inu (cryptocurrency)", "UNI": "Uniswap",
        "TRX": "Tron (cryptocurrency)", "BCH": "Bitcoin Cash", "FIL": "Filecoin", "ATOM": "Cosmos (blockchain)",
        "ALGO": "Algorand", "NEAR": "Near Protocol", "AAVE": "Aave", "CRV": "Curve Finance", "GRT": "The Graph",
        "INJ": "Injective (blockchain)", "LDO": "Lido Finance"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    for k in range(30):
        wait = 3 * (k + 1)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                time.sleep(1.5)   # Wikimedia limits this host's rate (429 with Retry-After): kept below it
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            wait = int(e.headers.get("Retry-After") or wait) + 1
        except Exception:   # a dropped connection: retried
            pass
        time.sleep(wait)
    raise RuntimeError("no answer: " + url)


def titles(name):
    """The article's current title (a redirect followed) and every title redirecting to it."""
    q = urllib.parse.urlencode({"action": "query", "titles": name, "redirects": 1, "prop": "redirects",
                                "rdlimit": "max", "format": "json"})
    d = get("https://en.wikipedia.org/w/api.php?" + q)
    page = next(iter(d["query"]["pages"].values()))
    if "missing" in page:
        return None, []
    return page["title"], [r["title"] for r in page.get("redirects", [])]


def views(title, agent="user", start="20150701", end="20261216"):
    t = urllib.parse.quote(title.replace(" ", "_"), safe="")
    d = get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/{agent}/"
            f"{t}/daily/{start}/{end}")
    return {i["timestamp"][:8]: i["views"] for i in (d or {}).get("items", [])}


def main():
    path = HERE / "wiki_history.json"
    out = json.loads(path.read_text()) if path.exists() else {}   # resumable: a coin done is kept, not fetched again
    for coin in COINS:
        if coin in out:
            continue
        base = coin[:-3]
        title, redirects = titles(WIKI[base])
        if title is None:
            out[coin] = {"article": None}
            path.write_text(json.dumps(out, indent=1))
            continue
        own = views(title)
        total = dict(own)
        for r in redirects:
            for day, v in views(r).items():
                total[day] = total.get(day, 0) + v
            time.sleep(0.05)
        days = sorted(total)
        rec = {"article": title, "redirects": len(redirects), "title_alone_first": min(own) if own else None,
               "sum_first": days[0] if days else None, "sum_last": days[-1] if days else None, "days": len(days)}
        if coin not in FINAL and days:
            seq = [total[d] for d in days]
            breaks = [days[i] for i in range(120, len(seq), 30)
                      if statistics.median(seq[i - 30:i]) < 0.1 * statistics.median(seq[i - 120:i - 30])]
            auto = views(title, "automated", "20200501")
            share = sorted(auto.get(d, 0) / (own.get(d, 0) + auto.get(d, 0)) for d in own
                           if d >= "20200501" and own.get(d, 0) + auto.get(d, 0) > 0)
            rec.update({"q1_breaks": breaks, "views_median_2021": statistics.median(
                [total[d] for d in days if d.startswith("2021")] or [0]),
                "q3_automated_share_median": share[len(share) // 2] if share else None,
                "q3_automated_share_max": share[-1] if share else None,
                "missing_days_after_first": (len(set(_range(days[0], days[-1]))) - len(days))})
        out[coin] = rec
        print(coin, rec, flush=True)
        path.write_text(json.dumps(out, indent=1))


def _range(a, b):
    import datetime as dt
    d, e = dt.datetime.strptime(a, "%Y%m%d"), dt.datetime.strptime(b, "%Y%m%d")
    while d <= e:
        yield d.strftime("%Y%m%d")
        d += dt.timedelta(days=1)


if __name__ == "__main__":
    main()
