"""F4 coin ranking: hourly high/low/close of each perpetual over the last 365 days (Kraken Futures charts API), for the
Corwin-Schultz spread estimate. Writes hourly_hl.csv.gz.   python3 fetch_hl.py"""
import csv, gzip, json, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
H = 3600; NOW = int(time.time()) // H * H


def get(url):
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}), timeout=40) as r:
                return json.loads(r.read())
        except Exception:
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(url)


def one(sym):
    out, t = [], NOW - 365 * 86400
    while t < NOW:
        for c in get(f"https://futures.kraken.com/api/charts/v1/trade/{sym}/1h?from={t}&to={min(NOW, t + 2000 * H)}")["candles"]:
            out.append((sym, c["time"] // 1000, c["high"], c["low"]))
        t += 2000 * H
    return out


syms = [i["symbol"] for i in json.loads((HERE / "universe.json").read_text())["instruments"] if i["tradeable"]]
with ThreadPoolExecutor(10) as ex, gzip.open(HERE / "hourly_hl.csv.gz", "wt", newline="") as f:
    w = csv.writer(f); w.writerow(["symbol", "time", "high", "low"])
    for k, rows in enumerate(ex.map(one, syms)):
        w.writerows(sorted(set(rows), key=lambda r: r[1]))
print("done", len(syms))
