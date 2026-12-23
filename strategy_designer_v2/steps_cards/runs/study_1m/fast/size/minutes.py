"""One-minute candles of Binance, 2017-08 to 2021-12-31, for the 25 research coins (data.binance.vision, free, no key). The bot trades Kraken Futures: these minutes stand in for it.
  VENV_PYTHON size/minutes.py [spot|perp]     fetches once into ~/binance_1m/ (outside git; spot 1.0 GB, perp 0.6 GB as downloaded), one file a coin; resumes
  import minutes; M = minutes.load("BTC", "spot")    a full grid of minutes from the coin's first: open, high, low, close, volume (coins), taker (coins bought by takers), n (trades); a minute without a bar is NaN
Unit: USDT. Why this can't leak: a minute is stamped at its START and holds its own time only; nothing after 2021-12 is fetched. The coins are today's 25 (the hindsight of fast.py)."""
import io, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent / "scales/share")]
import fast
DIR = Path.home() / "binance_1m"; MONTHS = [str(m) for m in pd.period_range("2017-08", "2021-12", freq="M")]; COLS = ["open", "high", "low", "close", "volume", "n", "taker"]
PATH = {"spot": "spot", "perp": "futures/um"}
def month(a):
    c, m, k = a; u = f"https://data.binance.vision/data/{PATH[k]}/monthly/klines/{c}USDT/1m/{c}USDT-1m-{m}.zip"
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4, 5, 8, 9], low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    d.index = pd.to_datetime(d[0].astype("int64"), unit="ms").rename("t"); return d[[1, 2, 3, 4, 5, 8, 9]].set_axis(COLS, axis=1)
def fetch(kind):
    (DIR / kind).mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(16) as ex:
        for c in fast.COINS:
            f = DIR / kind / f"{c}.npz"
            if f.exists(): continue
            k = [x for x in ex.map(month, [(c, m, kind) for m in MONTHS]) if x is not None]
            if not k: print(c, "never listed there to 2021", flush=True); continue
            d = pd.concat(k); d = d[~d.index.duplicated()].sort_index()[:fast.CHOOSE + " 23:59"]; g = d.asfreq("1min"); tmp = f.with_suffix(".tmp.npz")
            np.savez(tmp, start=np.int64(g.index[0].value), **{x: g[x].to_numpy() for x in COLS}); tmp.rename(f); print(kind, c, len(g), g.index[0], "missing minutes", int(g.close.isna().sum()), flush=True)
def coins(kind="spot"): return [c for c in fast.COINS if (DIR / kind / f"{c}.npz").exists()]
def load(c, kind="spot", cols=("open", "high", "low", "close")):
    z = np.load(DIR / kind / f"{c}.npz"); t0 = pd.Timestamp(int(z["start"])); return t0, {k: z[k] for k in cols}
if __name__ == "__main__": fetch(sys.argv[1] if len(sys.argv) > 1 else "spot")
