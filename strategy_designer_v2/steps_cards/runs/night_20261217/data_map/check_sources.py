"""The data map's checks (card: strategy_designer_v2/steps_cards/common/data_map.md; record:
runs/NIGHT_20261217_DATA_MAP_RUN.md): for every series and every live coin, what history a public source really holds.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/check_sources.py [--only NAME ...]

For each series x coin it asks the source itself (public endpoints, no key) and writes one row:
first and last date found, the step between values, the count, the holes (missing steps between first and last), the
longest hole, and a note. The raw answers go to a cache outside git (--cache, default the session scratchpad, else
/tmp); only checks.csv (dates and counts, no value) is written beside this script.

The coins: the 24 coins of the live portfolio (trading-bot/portfolios/v8_24coins/portfolio.json). For the five final
coins (XLM, SOL, UNI, LINK, SHIB) only dates and counts are read, never a value (data_use.md: the final coins' data is
not read by the research).

Why this cannot leak: it records which dates a source holds; no strategy's decision reads it.
"""
import argparse, csv, datetime as dt, io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
COINS = [s[:-3] for s in json.load(open(REPO / "trading-bot/portfolios/v8_24coins/portfolio.json"))["coins"]]
FINAL = {"XLM", "SOL", "UNI", "LINK", "SHIB"}
KF = lambda c: f"PF_{'XBT' if c == 'BTC' else c}USD"            # Kraken Futures perpetual
KS = lambda c: {"BTC": "XBTUSD", "DOGE": "XDGUSD"}.get(c, f"{c}USD")  # Kraken spot pair
BN_FUT = lambda c: f"{'1000SHIB' if c == 'SHIB' else c}USDT"     # Binance USD-M perpetual
UTC = dt.timezone.utc
NOW = dt.datetime.now(UTC)


def fetch(url, data=None, tries=4, raw=False, timeout=60):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "research-client",
                                                                   **({"Content-Type": "application/json"} if data else {})})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                b = r.read()
            return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 403, 404, 451):
                return {"_http": e.code}
            err = e
        except Exception as e:
            err = e
        time.sleep(2 ** i)
    return {"_error": str(err)}


def curl(url):
    """FRED answers Python's client slowly from here (calls over 45 s); curl gets the same file in about 10 s."""
    import subprocess
    r = subprocess.run(["curl", "-s", "-m", "120", url], capture_output=True)
    return r.stdout if r.returncode == 0 else {"_error": f"curl {r.returncode}"}


def d(ts):
    return ts.strftime("%Y-%m-%d %H:%M") if ts else ""


def summarize(series, source, coin, times, step_s, note="", live=""):
    """times: sorted datetimes. Holes = missing steps between first and last at the series' step."""
    if not times:
        return dict(series=series, source=source, coin=coin, first="", last="", step="", n=0, holes="", longest_hole="",
                    live=live, note=note or "none found")
    times = sorted(set(times))
    gaps = [(b - a).total_seconds() for a, b in zip(times, times[1:])]
    holes = sum(max(0, round(g / step_s) - 1) for g in gaps)
    longest = max(gaps) if gaps else 0
    lh = "" if longest <= step_s * 1.01 else (f"{longest / 86400:.1f} d" if longest >= 86400 else f"{longest / 3600:.0f} h")
    stp = f"{step_s // 86400} d" if step_s >= 86400 else f"{step_s // 3600} h"
    return dict(series=series, source=source, coin=coin, first=d(times[0]), last=d(times[-1]), step=stp, n=len(times),
                holes=holes, longest_hole=lh, live=live, note=note)


# ---------- Kraken Futures (the venue) ----------
def kraken_funding(c):
    r = fetch(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={KF(c)}")
    t = [dt.datetime.fromisoformat(x["timestamp"].replace("Z", "+00:00")) for x in r.get("rates", [])]
    return [summarize("funding rate", "Kraken Futures historicalfundingrates", c, t, 3600,
                      live="yes: tickers relativeFundingRate (current hour) and its prediction; hourly")]


KAN = {  # analytics type -> (series name, what it gives)
    "open-interest": "open interest",
    "cvd": "buy and sell volume (aggressor side)",
    "liquidation-volume": "liquidations",
    "future-basis": "basis (perpetual against the index)",
    "long-short-info": "long and short accounts",
    "top-traders": "top traders' positioning",
    "orderbook": "order book depth and spread",
}


def kraken_analytics(c, sym=None, types=KAN):
    sym = sym or KF(c)
    rows = []
    for typ, name in types.items():
        t, since = [], 1400000000
        for _ in range(10):
            r = fetch(f"https://futures.kraken.com/api/charts/v1/analytics/{sym}/{typ}?interval=86400&since={since}")
            res = (r or {}).get("result") or {}
            ts = res.get("timestamp") or []
            t += ts
            if not res.get("more") or not ts:
                break
            since = ts[-1] + 1
        rows.append(summarize(name, f"Kraken Futures analytics/{typ} ({sym})", c,
                              [dt.datetime.fromtimestamp(x, UTC) for x in t], 86400,
                              live="yes: the same endpoint, hourly buckets (interval=3600); the bucket is stamped with its start"))
    return rows


def kraken_inverse(c):
    sym = {"BTC": "PI_XBTUSD", "ETH": "PI_ETHUSD", "LTC": "PI_LTCUSD", "XRP": "PI_XRPUSD", "BCH": "PI_BCHUSD"}.get(c)
    if not sym:
        return []
    return kraken_analytics(c, sym, {"cvd": "buy and sell volume (aggressor side)", "liquidation-volume": "liquidations",
                                     "future-basis": "basis (perpetual against the index)", "open-interest": "open interest"})


# ---------- Kraken spot ----------
def kraken_spot_trades(c):
    first = fetch(f"https://api.kraken.com/0/public/Trades?pair={KS(c)}&since=0&count=1")
    last = fetch(f"https://api.kraken.com/0/public/Trades?pair={KS(c)}&count=1")
    try:
        f = list(first["result"].values())[0][0]
        l = list(last["result"].values())[0][-1]
        n = int(l[6])
        return [dict(series="trades one by one with aggressor side", source="Kraken spot public Trades", coin=c,
                     first=d(dt.datetime.fromtimestamp(f[2], UTC)), last=d(dt.datetime.fromtimestamp(l[2], UTC)),
                     step="each trade", n=n, holes="", longest_hole="",
                     live="yes: the same endpoint (or the WebSocket trade feed), at once",
                     note=f"{n:,} trades: about {n / 1000 / 3600:.1f} hours to page through at 1 call a second")]
    except Exception as e:
        return [summarize("trades one by one with aggressor side", "Kraken spot public Trades", c, [], 1, note=f"error {e}")]


# ---------- Binance public archive (data.binance.vision, a stand-in venue) ----------
S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?prefix="


def s3_keys(prefix):
    keys, marker = [], ""
    for _ in range(20):
        b = fetch(S3 + prefix + (f"&marker={urllib.parse.quote(marker)}" if marker else ""), raw=True)
        if isinstance(b, dict):
            break
        s = b.decode()
        k = re.findall(r"<Key>([^<]+\.zip)</Key>", s)
        keys += k
        if "<IsTruncated>true" not in s or not k:
            break
        marker = k[-1]
    return keys


def key_dates(keys, monthly):
    out = []
    for k in keys:
        m = re.search(r"(\d{4}-\d{2}(-\d{2})?)\.zip$", k)
        if m:
            s = m.group(1)
            out.append(dt.datetime.strptime(s + ("" if not monthly else "-01"), "%Y-%m-%d").replace(tzinfo=UTC))
    return out


def binance(c):
    rows = []
    spec = [("funding rate", f"data/futures/um/monthly/fundingRate/{BN_FUT(c)}/", True, "funding every 8 h (4 h on some coins)"),
            ("open interest, long-short ratios, taker buy-sell ratio",
             f"data/futures/um/daily/metrics/{BN_FUT(c)}/", False, "5-minute rows, one file a day"),
            ("basis (premium index)", f"data/futures/um/monthly/premiumIndexKlines/{BN_FUT(c)}/1h/", True, "hourly bars"),
            ("taker buy volume (spot bars)", f"data/spot/monthly/klines/{c}USDT/1h/", True, "hourly bars with taker-buy volume"),
            ("order book depth", f"data/futures/um/daily/bookDepth/{BN_FUT(c)}/", False, "depth by distance to the price")]
    for name, prefix, monthly, note in spec:
        t = key_dates(s3_keys(prefix), monthly)
        r = summarize(name, f"Binance archive {prefix.split('/')[1]}/{prefix.split('/')[-3 if prefix.endswith('1h/') else -2]}",
                      c, t, 86400 * (31 if monthly else 1), note=f"file dates ({'monthly' if monthly else 'daily'} files); {note}",
                      live="not from here: Binance's API refuses this machine's location (451); the archive is published the next day")
        if monthly and t:   # monthly files: holes counted in months
            months = sorted({(x.year, x.month) for x in t})
            span = (months[-1][0] - months[0][0]) * 12 + months[-1][1] - months[0][1] + 1
            r.update(step="1 month", holes=span - len(months), longest_hole="")
        rows.append(r)
    return rows


# ---------- other derivatives venues ----------
def hyperliquid(c):
    name = {"SHIB": "kSHIB"}.get(c, c)
    r = fetch("https://api.hyperliquid.xyz/info", data=json.dumps({"type": "fundingHistory", "coin": name, "startTime": 0}).encode())
    t = [dt.datetime.fromtimestamp(x["time"] / 1000, UTC) for x in r] if isinstance(r, list) else []
    return [dict(summarize("funding rate", "Hyperliquid fundingHistory", c, t[:1], 3600),
                 note=("first rate found; hourly; first page only" if t else "no market"),
                 live="yes: the same API, hourly")]


def deribit_dvol():
    rows = []
    for cur in ["BTC", "ETH", "SOL", "XRP"]:
        t, start = [], int(dt.datetime(2019, 1, 1, tzinfo=UTC).timestamp() * 1000)
        end = int(NOW.timestamp() * 1000)
        for _ in range(12):
            r = fetch(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={cur}&start_timestamp={start}"
                    f"&end_timestamp={end}&resolution=1D")
            data = ((r or {}).get("result") or {}).get("data") or []
            t += [dt.datetime.fromtimestamp(x[0] / 1000, UTC) for x in data]
            cont = ((r or {}).get("result") or {}).get("continuation")
            if not cont or not data:
                break
            end = cont
        rows.append(summarize("implied volatility (DVOL index)", "Deribit get_volatility_index_data", cur, t, 86400,
                              live="yes: the same API, each minute"))
    return rows


# ---------- on-chain ----------
CM_METRICS = ["AdrActCnt", "TxCnt", "CapMVRVCur", "FlowInExNtv", "FlowOutExNtv", "SplyExNtv", "HashRate", "FeeTotNtv"]


def coinmetrics(c):
    r = fetch(f"https://community-api.coinmetrics.io/v4/catalog-v2/asset-metrics?assets={c.lower()}&page_size=1000")
    rows = []
    data = (r or {}).get("data") or []
    mets = {m["metric"]: m for m in (data[0]["metrics"] if data else [])}
    comm = [m for m, v in mets.items() if any(f.get("community") for f in v["frequencies"])]
    for m in CM_METRICS:
        f = [f for f in (mets.get(m) or {}).get("frequencies", []) if f["frequency"] == "1d" and f.get("community")]
        if f:
            a = dt.datetime.fromisoformat(f[0]["min_time"][:19]).replace(tzinfo=UTC)
            b = dt.datetime.fromisoformat(f[0]["max_time"][:19]).replace(tzinfo=UTC)
            rows.append(dict(series=f"on-chain {m}", source="Coin Metrics community API", coin=c, first=d(a), last=d(b),
                             step="1 d", n=(b - a).days + 1, holes="(catalogue: not counted)", longest_hole="",
                             live="yes: the same API; a day is published the next day (last = 2 days ago)",
                             note=f"{len(comm)} free metrics for this coin"))
    if not rows:
        rows.append(summarize("on-chain (any)", "Coin Metrics community API", c, [], 86400,
                              note=f"no free daily metric of the list; {len(comm)} free metrics in all"))
    return rows


def global_series():
    urls = (["https://api.alternative.me/fng/?limit=0&format=json", "https://stablecoins.llama.fi/stablecoincharts/all"]
            + [f"https://api.llama.fi/v2/historicalChainTvl/{c}" for c in ("Ethereum", "Solana", "Avalanche", "Tron", "Cardano", "Near",
                                                                           "Algorand", "Injective", "Polkadot", "Cosmos")]
            + [f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}" for s in ("SP500", "NASDAQCOM", "VIXCLS", "DGS10", "DTWEXBGS", "DFF")]
            + [f"https://api.blockchain.info/charts/{c}?timespan=all&format=json&sampled=false" for c in ("n-transactions", "hash-rate")])
    with ThreadPoolExecutor(len(urls)) as ex:
        got = dict(zip(urls, ex.map(lambda u: curl(u) if "fred." in u else fetch(u, raw=True, timeout=45, tries=3), urls)))
    def get(u, raw=False, **_):            # the global series read the prefetched answers
        b = got[u]
        return b if (raw or not isinstance(b, bytes)) else json.loads(b)
    rows = []
    r = get("https://api.alternative.me/fng/?limit=0&format=json")
    t = [dt.datetime.fromtimestamp(int(x["timestamp"]), UTC) for x in r.get("data", [])]
    rows.append(summarize("Fear and Greed index", "alternative.me fng", "all (one market index)", t, 86400,
                          live="yes: the same API, once a day (00:00 UTC)"))
    r = get("https://stablecoins.llama.fi/stablecoincharts/all")
    t = [dt.datetime.fromtimestamp(int(x["date"]), UTC) for x in r] if isinstance(r, list) else []
    rows.append(summarize("stablecoins in circulation (USD)", "DefiLlama stablecoins", "all (one market series)", t, 86400,
                          live="yes: the same API, daily"))
    for chain, coin in [("Ethereum", "ETH"), ("Solana", "SOL"), ("Avalanche", "AVAX"), ("Tron", "TRX"), ("Cardano", "ADA"),
                        ("Near", "NEAR"), ("Algorand", "ALGO"), ("Injective", "INJ"), ("Polkadot", "DOT"), ("Cosmos", "ATOM")]:
        r = get(f"https://api.llama.fi/v2/historicalChainTvl/{chain}")
        t = [dt.datetime.fromtimestamp(int(x["date"]), UTC) for x in r if x.get("tvl")] if isinstance(r, list) else []
        rows.append(summarize("value locked on the coin's chain (TVL)", "DefiLlama historicalChainTvl", coin, t, 86400,
                              live="yes: the same API, daily"))
    for sid, name in [("SP500", "S&P 500"), ("NASDAQCOM", "Nasdaq composite"), ("VIXCLS", "VIX (equity implied volatility)"),
                      ("DGS10", "US 10-year yield"), ("DTWEXBGS", "US dollar index (broad)"), ("DFF", "Fed funds rate")]:
        b = get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", raw=True)
        t = []
        if isinstance(b, bytes):
            for line in b.decode().splitlines()[1:]:
                p = line.split(",")
                if len(p) == 2 and p[1] not in ("", "."):
                    t.append(dt.datetime.strptime(p[0], "%Y-%m-%d").replace(tzinfo=UTC))
        rows.append(summarize(name, f"FRED {sid}", "all (one market series)", t, 86400,
                              note="business days: weekends and holidays count as holes",
                              live="yes: FRED, the next US business day (a day's close is published after the close)"))
    for chart, name in [("n-transactions", "BTC transactions a day"), ("hash-rate", "BTC hash rate")]:
        r = get(f"https://api.blockchain.info/charts/{chart}?timespan=all&format=json&sampled=false")
        t = [dt.datetime.fromtimestamp(int(x["x"]), UTC) for x in (r or {}).get("values", [])]
        rows.append(summarize(name, f"blockchain.com charts/{chart}", "BTC", t, 86400, live="yes: the same API, daily"))
    return rows


WIKI = {"BTC": "Bitcoin", "ETH": "Ethereum", "XRP": "XRP_Ledger", "ADA": "Cardano_(blockchain_platform)", "DOGE": "Dogecoin",
        "SOL": "Solana_(blockchain_platform)", "LTC": "Litecoin", "LINK": "Chainlink_(blockchain)", "XLM": "Stellar_(payment_network)",
        "DOT": "Polkadot_(blockchain_platform)", "AVAX": "Avalanche_(blockchain_platform)", "SHIB": "Shiba_Inu_(cryptocurrency)",
        "UNI": "Uniswap", "TRX": "Tron_(cryptocurrency)", "BCH": "Bitcoin_Cash", "FIL": "Filecoin", "ATOM": "Cosmos_(blockchain)",
        "ALGO": "Algorand", "NEAR": "Near_Protocol", "AAVE": "Aave", "CRV": "Curve_Finance", "GRT": "The_Graph", "INJ": "Injective_(blockchain)",
        "LDO": "Lido_Finance"}


def wikipedia(c):
    art = WIKI.get(c)
    r = fetch(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{art}/daily/"
            f"20150701/{NOW.strftime('%Y%m%d')}")
    t = [dt.datetime.strptime(x["timestamp"][:8], "%Y%m%d").replace(tzinfo=UTC) for x in (r or {}).get("items", [])]
    return [summarize("Wikipedia page views (attention)", f"Wikimedia pageviews en/{art}", c, t, 86400,
                      note="" if t else "article name not found (redirects are not followed)",
                      live="yes: the same API, a day is published the next day")]


def coinbase(c):
    prod = f"{c}-USD"
    t0 = dt.datetime(2015, 1, 1, tzinfo=UTC)
    while t0 < NOW:
        t1 = t0 + dt.timedelta(days=299)
        r = fetch(f"https://api.exchange.coinbase.com/products/{prod}/candles?granularity=86400&start={t0.date()}&end={t1.date()}")
        if isinstance(r, list) and r:
            first = dt.datetime.fromtimestamp(min(x[0] for x in r), UTC)
            return [dict(series="the coin's price on another venue (Coinbase)", source="Coinbase Exchange candles", coin=c,
                         first=d(first), last="", step="1 d", n="", holes="", longest_hole="",
                         live="yes: the same API, at once", note="first day found; a premium against Kraken is a cross-venue reading")]
        if isinstance(r, dict) and r.get("_http"):
            break
        t0 = t1
        time.sleep(0.2)
    return [summarize("the coin's price on another venue (Coinbase)", "Coinbase Exchange candles", c, [], 86400, note="not listed")]


JOBS = {
    "kraken_funding": lambda: [r for c in COINS for r in kraken_funding(c)],
    "kraken_analytics": lambda: [r for c in COINS for r in kraken_analytics(c)],
    "kraken_inverse": lambda: [r for c in COINS for r in kraken_inverse(c)],
    "kraken_spot_trades": lambda: [r for c in COINS for r in kraken_spot_trades(c)],
    "binance": lambda: [r for c in COINS for r in binance(c)],
    "hyperliquid": lambda: [r for c in COINS for r in hyperliquid(c)],
    "deribit": deribit_dvol,
    "coinmetrics": lambda: [r for c in COINS for r in coinmetrics(c)],
    "global": global_series,
    "wikipedia": lambda: [r for c in COINS for r in wikipedia(c)],
    "coinbase": lambda: [r for c in COINS for r in coinbase(c)],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--out", default=str(HERE / "checks.csv"))
    a = ap.parse_args()
    names = a.only or list(JOBS)
    with ThreadPoolExecutor(len(names)) as ex:
        res = dict(zip(names, ex.map(lambda n: JOBS[n](), names)))
    rows = [r for n in names for r in res[n]]
    for r in rows:
        r["final_coin"] = "yes" if r["coin"] in FINAL else ""
        r["checked_utc"] = NOW.strftime("%Y-%m-%d %H:%M")
    old = []
    if a.only and Path(a.out).exists():   # keep the other jobs' rows
        srcs = {r["source"].split(" ")[0] for r in rows}
        old = [r for r in csv.DictReader(open(a.out)) if (r["series"], r["source"], r["coin"]) not in
               {(x["series"], x["source"], x["coin"]) for x in rows}]
    cols = ["series", "source", "coin", "final_coin", "first", "last", "step", "n", "holes", "longest_hole", "live", "note", "checked_utc"]
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(old + rows)
    print(f"{len(rows)} rows -> {a.out}")


if __name__ == "__main__":
    main()
