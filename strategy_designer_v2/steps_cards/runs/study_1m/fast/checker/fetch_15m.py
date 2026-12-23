"""Binance spot 15-minute candles to 2021-12 (public archive, monthly files), the checker's own copy.  CACHE=DIR VENV_PYTHON fetch_15m.py
Why this can't leak: finished candles; no month after 2021-12 is asked for."""
import io, os, sys, zipfile, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
from my_judge import COINS
D = Path(os.environ["CACHE"]) / "15m"; D.mkdir(parents=True, exist_ok=True)
def month(a):
    c, m = a; u = f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/15m/{c}USDT-15m-{m}.zip"
    for k in range(4):
        try:
            z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()))
            return c, pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4, 5, 7], names=["t", "open", "high", "low", "close", "volume", "a", "dollars"] if False else None)
        except urllib.error.HTTPError as e:
            if e.code == 404: return c, None
        except Exception as e: err = e
    raise RuntimeError(f"{c} {m}: {err}")
if __name__ == "__main__":
    M = [str(p) for p in pd.period_range("2017-08", "2021-12", freq="M")]
    with ThreadPoolExecutor(24) as ex: R = list(ex.map(month, [(c, m) for c in COINS + ["BCC"] for m in M]))
    R = [("BCH" if c == "BCC" else c, d) for c, d in R]
    for c in COINS:
        x = [d for k, d in R if k == c and d is not None]
        if not x: print(c, "none to 2021"); continue
        x = pd.concat(x); x.columns = ["t", "open", "high", "low", "close", "volume", "dollars"]; x.index = pd.to_datetime(x.t, unit="ms"); x = x[~x.index.duplicated()].sort_index(); x.drop(columns="t").to_pickle(D / f"{c}.pkl"); print(c, x.index[0], len(x), x.index[-1])
