"""One-minute prices for direction 13 (free, no key; large, outside git).   DELAY_CACHE=DIR VENV_PYTHON delay/fetch.py spot | mark
spot: Binance spot, the 25 research coins, 2017-08 to 2024-12 -> DIR/spot/COIN.npy : float32, one price a minute from START = that minute's OPEN (a minute without a trade: the last close). NaN before the listing and
      from the coin's last trade on Binance. mark: Kraken Futures' MARK price (made from quotes), 2022-03-22 to 2024-12 -> DIR/mark/COIN.npy, the same shape.
Why this can't leak: the price at minute m is the first of that minute, so an order decided at a bar's close (= the start of minute 0) never uses a price known before it. No month from 2025 on is asked for."""
import io, json, os, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
CACHE = Path(os.environ.get("DELAY_CACHE", "/root/delay_cache")); START, STOP = pd.Timestamp("2017-08-01"), pd.Timestamp("2025-01-01"); N = (STOP - START).days * 1440
COINS = ["BTC", "LTC", "XRP", "BCH", "ETH", "ADA", "ATOM", "ALGO", "TRX", "DOT", "AVAX", "NEAR", "SUI", "ZEC", "XMR", "CRV", "AAVE", "INJ", "LDO", "ONDO", "FIL", "GRT", "TAO", "DOGE", "PEPE"]
def get(u):
    for i in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(1.5 ** i)
    raise err
def put(f, x):
    """x: minute (since START), open, close"""
    x = x[(x[:, 0] >= 0) & (x[:, 0] < N)]; i = x[:, 0].astype(int); O, C = np.full(N, np.nan), np.full(N, np.nan); O[i], C[i] = x[:, 1], x[:, 2]; last = pd.Series(C).ffill().shift(1).to_numpy(); O = np.where(np.isnan(O), last, O); O[i.max() + 1:] = np.nan; f.parent.mkdir(parents=True, exist_ok=True); t = f.with_name(f"tmp_{f.name}"); np.save(t, O.astype("float32")); t.rename(f); return i.min(), i.max(), len(i)
def month(j):
    b = get(f"https://data.binance.vision/data/spot/monthly/klines/{j[0]}USDT/1m/{j[0]}USDT-1m-{j[1]}.zip")
    if b is None: return None
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 4]); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).to_numpy(); d[:, 0] = np.floor((np.where(d[:, 0] > 1e14, d[:, 0] / 1000, d[:, 0]) - START.value / 1e6) / 60000); return d
def spot():
    for c in COINS:
        f = CACHE / "spot" / f"{c}.npy"
        if f.exists(): continue
        with ThreadPoolExecutor(24) as ex: g = [x for x in ex.map(month, [(c, str(m)) for m in pd.period_range("2017-08", "2024-12", freq="M")]) if x is not None]
        if not g: print(c, "not on Binance", flush=True); continue
        a, z, n = put(f, np.concatenate(g)); print(c, START + pd.Timedelta(minutes=int(a)), START + pd.Timedelta(minutes=int(z)), "minutes", n, flush=True)
def mark():
    t0, t1 = int(pd.Timestamp("2022-03-22").timestamp()), int(STOP.timestamp()); step = 1900 * 60
    for c in COINS:
        f = CACHE / "mark" / f"{c}.npy"
        if f.exists(): continue
        s = "XBT" if c == "BTC" else c
        def part(a):
            b = get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{s}USD/1m?from={a}&to={min(a + step - 1, t1 - 1)}"); r = json.loads(b)["candles"] if b else []; return np.array([[(q["time"] - START.value / 1e6) // 60000, float(q["open"]), float(q["close"])] for q in r if q["time"] / 1000 < t1]).reshape(-1, 3)
        with ThreadPoolExecutor(8) as ex: g = np.concatenate(list(ex.map(part, range(t0, t1, step))))
        if not len(g): print(c, "no mark", flush=True); continue
        a, z, n = put(f, g); print(c, START + pd.Timedelta(minutes=int(a)), START + pd.Timedelta(minutes=int(z)), "minutes", n, flush=True)
if __name__ == "__main__": {"spot": spot, "mark": mark}[sys.argv[1]]()
