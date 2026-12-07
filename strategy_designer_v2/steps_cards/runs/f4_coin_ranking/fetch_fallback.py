"""F4 coin ranking, filter 2 (data somewhere): for each coin whose Kraken Futures daily closes do not cover the needed
days (962 warm-up + 365, ending yesterday), look in order at Kraken spot's public OHLC (daily; the API gives only the
last 720 days) and Binance's public data (data.binance.vision, monthly then daily klines of <COIN>USDT).
Writes daily_other.csv.gz (source, symbol, day, close) and sources.json (per coin: each source's first day, days, covered).
No key, generic User-Agent.     python3 fetch_fallback.py
"""
import csv, gzip, io, json, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone, date
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "research-client"}
NEED = 962 + 365
YESTERDAY = datetime.now(timezone.utc).date() - timedelta(days=1)
FIRST_NEEDED = YESTERDAY - timedelta(days=NEED - 1)


def fetch(url, binary=False):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                b = r.read()
                return b if binary else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (404, 403):
                return None
            time.sleep(1.5 * (i + 1))
        except Exception:
            time.sleep(1.5 * (i + 1))
    return None


def zip_rows(b):
    z = zipfile.ZipFile(io.BytesIO(b))
    out = {}
    for line in z.read(z.namelist()[0]).decode().splitlines():
        p = line.split(",")
        if not p[0].isdigit():
            continue
        t = int(p[0]); t = t // 1000 if t < 10**14 else t // 1_000_000        # ms (2025+ spot files may be in microseconds)
        out[datetime.fromtimestamp(t, timezone.utc).date()] = float(p[4])
    return out


def months(a, b):
    y, m = a.year, a.month
    while (y, m) <= (b.year, b.month):
        yield y, m
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def binance(base):
    s = base + "USDT"
    root = f"https://data.binance.vision/data/spot"
    cur = date(YESTERDAY.year, YESTERDAY.month, 1)
    out, started = {}, False
    mend = cur - timedelta(days=1)                                      # last complete month; its file may not be published yet
    probe = fetch(f"{root}/monthly/klines/{s}/1d/{s}-1d-{mend.year}-{mend.month:02d}.zip", True)
    if probe is None:
        mend = mend.replace(day=1) - timedelta(days=1)
        probe = fetch(f"{root}/monthly/klines/{s}/1d/{s}-1d-{mend.year}-{mend.month:02d}.zip", True)
        if probe is None:
            return {}
    for y, m in months(FIRST_NEEDED.replace(day=1), mend):
        b = probe if (y, m) == (mend.year, mend.month) else fetch(f"{root}/monthly/klines/{s}/1d/{s}-1d-{y}-{m:02d}.zip", True)
        if b is not None:
            out.update(zip_rows(b))
    d = mend + timedelta(days=1)
    while d <= YESTERDAY:
        b = fetch(f"{root}/daily/klines/{s}/1d/{s}-1d-{d.isoformat()}.zip", True)
        if b is not None:
            out.update(zip_rows(b))
        d += timedelta(days=1)
    return out


def kraken_spot(base):
    pair = ("XBT" if base == "BTC" else base) + "USD"
    d = fetch(f"https://api.kraken.com/0/public/OHLC?pair={pair}&interval=1440")
    if not d or d.get("error") or not d.get("result"):
        return {}
    k = [v for key, v in d["result"].items() if key != "last"][0]
    return {datetime.fromtimestamp(r[0], timezone.utc).date(): float(r[4]) for r in k if datetime.fromtimestamp(r[0], timezone.utc).date() <= YESTERDAY}


def summary(series):
    days = sorted(series)
    if not days:
        return {"first_day": None, "days": 0, "days_in_window": 0, "covered": False}
    inwin = [d for d in days if d >= FIRST_NEEDED]
    return {"first_day": days[0].isoformat(), "days": len(days), "days_in_window": len(inwin),
            "covered": days[0] <= FIRST_NEEDED and len(inwin) >= NEED - 5}


def main():
    uni = json.loads((HERE / "universe.json").read_text())["instruments"]
    fut = {}
    with gzip.open(HERE / "daily_futures.csv.gz", "rt") as f:
        for r in csv.DictReader(f):
            fut.setdefault(r["symbol"], {})[date.fromisoformat(r["day"])] = float(r["close"])
    res, rows = {}, []
    todo = []
    for u in uni:
        if not u["tradeable"]:
            continue
        s = fut.get(u["symbol"], {})
        s = {d: c for d, c in s.items() if d <= YESTERDAY}
        res[u["symbol"]] = {"coin": u["coin"], "futures": summary(s)}
        if not res[u["symbol"]]["futures"]["covered"]:
            todo.append(u)
    print("futures covers", len(res) - len(todo), "of", len(res), "; to look elsewhere:", len(todo), flush=True)

    def other(u):
        sp = kraken_spot(u["coin"])
        bn = binance(u["coin"]) if u["coin"].isalnum() else {}
        return u["symbol"], sp, bn
    with ThreadPoolExecutor(6) as ex:
        for k, (sym, sp, bn) in enumerate(ex.map(other, todo)):
            res[sym]["kraken_spot"] = summary(sp); res[sym]["binance"] = summary(bn)
            rows += [("kraken_spot", sym, d.isoformat(), c) for d, c in sp.items()] + [("binance", sym, d.isoformat(), c) for d, c in bn.items()]
            if k % 10 == 0:
                print(k, sym, res[sym]["kraken_spot"]["days"], res[sym]["binance"]["days"], flush=True)
    with gzip.open(HERE / "daily_other.csv.gz", "wt", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "symbol", "day", "close"]); w.writerows(rows)
    (HERE / "sources.json").write_text(json.dumps({"measured_utc": datetime.now(timezone.utc).isoformat(), "needed_days": NEED,
                                                    "first_needed_day": FIRST_NEEDED.isoformat(), "last_day": YESTERDAY.isoformat(), "coins": res}, indent=1) + "\n")
    print("done")


if __name__ == "__main__":
    main()
