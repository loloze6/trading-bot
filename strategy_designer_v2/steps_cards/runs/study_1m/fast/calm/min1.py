"""One-minute closes of Binance's dollar perpetuals, 2021-12 to 2026-08, 25 research coins (data.binance.vision, free, no key).   VENV_PYTHON calm/min1.py   -> ~/perp_1m/<COIN>.npy (float32, one minute a place from 2021-12-01 00:00 UTC, NaN = no bar); outside git; resumes
Place i holds the close of the minute that STARTS at 2021-12-01 + i minutes: known one minute later. Nothing after 2026-08-31."""
import io, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, bars
D = Path.home() / "perp_1m"; A, Z = pd.Timestamp("2021-12-01"), pd.Timestamp("2026-09-01"); N = int((Z - A) / pd.Timedelta("1min")); MS = [str(m) for m in pd.period_range("2021-12", "2026-08", freq="M")]
def month(a):
    c, m = a; s = {"PEPE": "1000PEPE"}.get(c, c)
    for i in range(6):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/klines/{s}USDT/1m/{s}USDT-1m-{m}.zip", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4], low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); ms = d[0].where(d[0] < 1e14, d[0] // 1000); return ((ms.to_numpy() - A.value // 10**6) // 60000).astype(int), d[4].to_numpy("float32")
def load(c): return np.load(D / f"{c}.npy")
if __name__ == "__main__":
    D.mkdir(exist_ok=True)
    with ThreadPoolExecutor(12) as ex:
        for c in bars.coins():
            if (D / f"{c}.npy").exists(): continue
            v = np.full(N, np.nan, "float32")
            for g in ex.map(month, [(c, m) for m in MS]):
                if g: i, p = g; k = (i >= 0) & (i < N); v[i[k]] = p[k]
            np.save(D / f"{c}.npy", v); print(c, round(100 * np.isfinite(v).mean(), 1), flush=True)
