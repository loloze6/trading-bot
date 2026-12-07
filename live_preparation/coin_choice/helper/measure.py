"""coin_choice, the measures (card: ../../coin_choice.md): the ranking's inputs, measured on every perpetual the venue
lists, from public endpoints (no key, a generic client name). Moved from branch f4-coin-ranking's runs/f4_coin_ranking/
(fetch_data.py, fetch_fallback.py, sample_books.py, measure_v8.py; 2026-12-07); the same requests and rules.

  python3 measure.py venue   --out IN                  universe, daily futures closes, hourly coverage, funding, fees
  python3 measure.py sources --out IN                  for coins whose futures do not cover: Kraken spot, Binance
  python3 measure.py books   --out IN --rounds 12 --interval 1.25     order-book snapshots (appended: resumable)
  VENV_PYTHON measure.py version --out IN --version v8                 the version's turnover and net long share

Files in IN: universe.json, daily_futures.csv.gz, hourly_summary.json, funding.csv.gz, fees.json, sources.json,
daily_other.csv.gz, books.jsonl.gz, v8_measures.json (the version's, under this name), measured.json (the last day).
Why this cannot leak: the ranking uses stable characteristics (spreads, costs, volatility, correlations), never a
strategy's result; the version's turnover is read once from its records.
"""
import argparse, csv, gzip, io, json, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

UA = {"User-Agent": "research-client"}
H, D = 3600, 86400
API = "https://futures.kraken.com"
WARM_DAYS, NEED = 962, 962 + 365
LEVELS = 60


def get(url, binary=False, tries=5):
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                b = r.read()
                return b if binary else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                return None
            err = e
        except Exception as e:
            err = e
        time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"{url}: {err}")


def candles(sym, res, start, end, step):
    out, t = {}, start
    while t < end:
        for c in (get(f"{API}/api/charts/v1/trade/{sym}/{res}?from={t}&to={min(end, t + step)}") or {}).get("candles", []):
            out[c["time"] // 1000] = float(c["close"])
        t += step
    return out


def venue(out):
    """universe.json, daily_futures.csv.gz, hourly_summary.json (filter 3), funding.csv.gz (about a year), fees.json."""
    now = int(time.time()) // H * H
    inst = get(f"{API}/derivatives/api/v3/instruments")["instruments"]
    tick = {t["symbol"]: t for t in get(f"{API}/derivatives/api/v3/tickers")["tickers"]}
    uni = []
    for i in sorted((i for i in inst if i["symbol"].startswith("PF_")), key=lambda i: i["symbol"]):
        t = tick.get(i["symbol"], {})
        uni.append({"symbol": i["symbol"], "coin": i["base"], "tradeable": bool(i.get("tradeable")),
                    "category_venue": i.get("category"), "fee_schedule": i.get("feeScheduleUid"),
                    "step": 10 ** -int(i.get("contractValueTradePrecision", 0)),
                    "price": float(t.get("markPrice") or t.get("last") or 0), "opened": i.get("openingDate")})
    (out / "universe.json").write_text(json.dumps({"measured_utc": datetime.now(timezone.utc).isoformat(), "instruments": uni}, indent=1) + "\n")
    fees = {f["uid"]: f for f in get(f"{API}/derivatives/api/v3/feeschedules")["feeSchedules"]}
    (out / "fees.json").write_text(json.dumps(fees, indent=1) + "\n")

    def one(sym):
        try:
            daily = candles(sym, "1d", 1577836800, now, 1500 * D)
            start = now - WARM_DAYS * D
            hrs = sorted(candles(sym, "1h", start, now, 2000 * H))
            gaps = [(a, b) for a, b in zip(hrs, hrs[1:]) if b - a > H]
            last_any = gaps[-1][1] if gaps else (hrs[0] if hrs else None)
            h = {"first_hour": datetime.fromtimestamp(hrs[0], timezone.utc).strftime("%Y-%m-%d %H:%M") if hrs else None,
                 "hours": len(hrs), "covers_from_start": bool(hrs) and hrs[0] <= start + H, "holes": len(gaps),
                 "longest_hole_hours": max((b - a) // H - 1 for a, b in gaps) if gaps else 0,
                 "warmup_days_since_last_hole": round((now - last_any) / D, 1) if last_any else 0}
            fr = get(f"{API}/derivatives/api/v3/historical-funding-rates?symbol={sym}")["rates"]
            return sym, daily, h, [(r["timestamp"], r["relativeFundingRate"]) for r in fr]
        except Exception as e:
            return sym, {}, {"error": str(e)[:200]}, []
    summ, dly, fnd = {}, {}, {}
    with ThreadPoolExecutor(4) as ex:
        for s, d, h, f in ex.map(one, [u["symbol"] for u in uni if u["tradeable"]]):
            summ[s], dly[s], fnd[s] = h, d, f
    (out / "hourly_summary.json").write_text(json.dumps({"measured_utc": datetime.now(timezone.utc).isoformat(), "warm_days": WARM_DAYS, "coins": summ}, indent=1) + "\n")
    with gzip.open(out / "daily_futures.csv.gz", "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["symbol", "day", "close"])
        for s, d in dly.items():
            for t, c in sorted(d.items()):
                w.writerow([s, datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d"), c])
    with gzip.open(out / "funding.csv.gz", "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["symbol", "timestamp", "relative_rate"])
        for s, fl in fnd.items():
            w.writerows([s, *r] for r in fl)
    (out / "measured.json").write_text(json.dumps({"last_day": str(datetime.now(timezone.utc).date() - timedelta(days=1))}) + "\n")


def _summary(series, first_needed):
    days = sorted(series)
    if not days:
        return {"first_day": None, "days": 0, "covered": False}
    inwin = [d for d in days if d >= first_needed]
    return {"first_day": days[0].isoformat(), "days": len(days), "covered": days[0] <= first_needed and len(inwin) >= NEED - 5}


def _binance(base, yesterday):
    """<BASE>USDT daily closes, every month Binance publishes (its listing), then the daily files to yesterday."""
    import re
    s = base + "USDT"
    xml = get(f"https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?prefix=data/spot/monthly/klines/{s}/1d/&delimiter=/", True)
    months = sorted(re.findall(rf"{s}-1d-(\d{{4}}-\d{{2}})\.zip</Key>", (xml or b"").decode()))
    out = {}

    def rows(b):
        for line in zipfile.ZipFile(io.BytesIO(b)).read(zipfile.ZipFile(io.BytesIO(b)).namelist()[0]).decode().splitlines():
            p = line.split(",")
            if p[0].isdigit():
                t = int(p[0])
                out[datetime.fromtimestamp(t // 1000 if t < 10 ** 14 else t // 10 ** 6, timezone.utc).date()] = float(p[4])
    for m in months:
        b = get(f"https://data.binance.vision/data/spot/monthly/klines/{s}/1d/{s}-1d-{m}.zip", True)
        if b:
            rows(b)
    d = (max(out) + timedelta(days=1)) if out else None
    while d and d <= yesterday:
        b = get(f"https://data.binance.vision/data/spot/daily/klines/{s}/1d/{s}-1d-{d.isoformat()}.zip", True)
        if b:
            rows(b)
        d += timedelta(days=1)
    return out


def sources(out):
    """sources.json and daily_other.csv.gz: each coin's history on the venue's futures, and, where they do not cover
    the warm-up plus a year, on Kraken spot (its public OHLC: the last 720 days) and Binance spot (its whole history)."""
    yesterday = date.fromisoformat(json.loads((out / "measured.json").read_text())["last_day"])
    first_needed = yesterday - timedelta(days=NEED - 1)
    uni = json.loads((out / "universe.json").read_text())["instruments"]
    fut = {}
    with gzip.open(out / "daily_futures.csv.gz", "rt") as f:
        for r in csv.DictReader(f):
            fut.setdefault(r["symbol"], {})[date.fromisoformat(r["day"])] = float(r["close"])
    res, rows, todo = {}, [], []
    for u in uni:
        if u["tradeable"]:
            s = {d: c for d, c in fut.get(u["symbol"], {}).items() if d <= yesterday}
            res[u["symbol"]] = {"coin": u["coin"], "futures": _summary(s, first_needed)}
            if not res[u["symbol"]]["futures"]["covered"]:
                todo.append(u)

    def kraken_spot(base):
        d = get(f"https://api.kraken.com/0/public/OHLC?pair={'XBT' if base == 'BTC' else base}USD&interval=1440")
        if not d or d.get("error") or not d.get("result"):
            return {}
        k = [v for key, v in d["result"].items() if key != "last"][0]
        return {datetime.fromtimestamp(r[0], timezone.utc).date(): float(r[4]) for r in k
                if datetime.fromtimestamp(r[0], timezone.utc).date() <= yesterday}

    def other(u):
        return u["symbol"], kraken_spot(u["coin"]), (_binance(u["coin"], yesterday) if u["coin"].isalnum() else {})
    with ThreadPoolExecutor(6) as ex:
        for sym, sp, bn in ex.map(other, todo):
            res[sym]["kraken_spot"], res[sym]["binance"] = _summary(sp, first_needed), _summary(bn, first_needed)
            rows += [("kraken_spot", sym, d.isoformat(), c) for d, c in sp.items()]
            rows += [("binance", sym, d.isoformat(), c) for d, c in bn.items()]
    with gzip.open(out / "daily_other.csv.gz", "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "symbol", "day", "close"])
        w.writerows(rows)
    (out / "sources.json").write_text(json.dumps({"needed_days": NEED, "first_needed_day": first_needed.isoformat(),
                                                   "last_day": yesterday.isoformat(), "coins": res}, indent=1) + "\n")


def books(out, rounds, interval):
    """Order-book snapshots of every tradeable perpetual, `rounds` rounds `interval` minutes apart, appended."""
    syms = sorted(u["symbol"] for u in json.loads((out / "universe.json").read_text())["instruments"] if u["tradeable"])

    def snap(sym):
        t0 = datetime.now(timezone.utc).isoformat()
        try:
            ob = get(f"{API}/derivatives/api/v3/orderbook?symbol={sym}")["orderBook"]
        except Exception as e:
            return {"symbol": sym, "t": t0, "error": str(e)[:100]}
        return {"symbol": sym, "t": t0, "bids": sorted(ob.get("bids", []), key=lambda x: -x[0])[:LEVELS],
                "asks": sorted(ob.get("asks", []), key=lambda x: x[0])[:LEVELS]}
    for r in range(rounds):
        start = time.time()
        with ThreadPoolExecutor(4) as ex:
            rows = list(ex.map(snap, syms))
        with gzip.open(out / "books.jsonl.gz", "at") as f:
            for row in rows:
                f.write(json.dumps(row, separators=(",", ":")) + "\n")
        if r < rounds - 1:
            time.sleep(max(0, interval * 60 - (time.time() - start)))


def version(out, name):
    """The version's net long share and turnover T (topic 69, step A), from its common records: a coin-day's combined
    position = sum over its books of weight x position held at the previous close; T per coin = (sum of |day-to-day
    changes| / changes x 365) / its average |position|, changes only between consecutive days; T = the mean over coins."""
    import pandas as pd
    steps = Path(__file__).resolve().parents[3] / "strategy_designer_v2" / "steps_cards"
    sys.path.insert(0, str(steps / "orchestration/combine/helper"))
    import combine as cb
    p = json.loads((steps / "orchestration/combine/portfolios" / name / "portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    P, W = {}, {}
    for b in p["books"]:
        cr = cb.coin_returns(rows[b["key"]], "common")
        cr = cr[~cr.index.duplicated()]
        P[b["key"]], W[b["key"]] = cr.groupby(level="coin").position.shift(1), b["weight"]
    C = (pd.DataFrame(P) * pd.Series(W)).sum(axis=1, min_count=1).dropna()
    C.index = C.index.set_levels(pd.to_datetime(C.index.levels[0]), level=0)
    T = []
    for _, g in C.groupby(level="coin"):
        s = g.droplevel("coin").sort_index()
        ch = s.diff()[s.index.to_series().diff().dt.days == 1]
        if len(ch) and s.abs().mean() > 0:
            T.append(ch.abs().sum() / len(ch) * 365 / s.abs().mean())
    res = {"version": name, "net_long_share": round(float(C.sum() / C.abs().sum()), 4), "T_mean": round(float(pd.Series(T).mean()), 3)}
    (out / "v8_measures.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("what", choices=["venue", "sources", "books", "version"])
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--rounds", type=int, default=12)
    a.add_argument("--interval", type=float, default=1.25)
    a.add_argument("--version", default="v8")
    x = a.parse_args()
    x.out.mkdir(parents=True, exist_ok=True)
    {"venue": lambda: venue(x.out), "sources": lambda: sources(x.out), "books": lambda: books(x.out, x.rounds, x.interval),
     "version": lambda: version(x.out, x.version)}[x.what]()
