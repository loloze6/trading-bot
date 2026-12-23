"""15-minute bars (open, close, value traded) of every USDT and BTC pair Binance spot listed to 2021-12, the removed ones included; not the 4 final coins (ICP, CVX, QNT, MANA). Public archive, no key.
  /root/venv/bin/python events/fetch_bars.py    -> /root/events_data/bars15/<PAIR>.npz (t in ms, o, h, l, c, v); resumable
Why this can't leak: a bar holds its own 15 minutes; pairs are there whatever happened to them later; no month after 2021-12 is asked for."""
import io, re, sys, zipfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import os; os.environ.setdefault("STUDY_CACHE", "/root/events_data"); from fetch_binance_daily import ls, get
D = Path("/root/events_data/bars15"); D.mkdir(parents=True, exist_ok=True); LAST = "2021-12"
def read(k):
    z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4, 7]); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).values
def pair(p):
    if (D / f"{p}.npz").exists(): return 0
    ks = [k for k in ls(f"data/spot/monthly/klines/{p}/15m/") if k.endswith(".zip") and k[-11:-4] <= LAST]
    if not ks: return 0
    a = np.concatenate([read(k) for k in ks]); a = a[np.argsort(a[:, 0])]; np.savez_compressed(D / f"{p}.npz", t=a[:, 0].astype("int64"), **{n: a[:, i + 1].astype("float64") for i, n in enumerate("ohlcv")}); return len(ks)
if __name__ == "__main__":
    P = [p.split("/")[-2] for p in ls("data/spot/monthly/klines/", "/")]; P = [p for p in P if p.isascii() and re.search("(USDT|BTC)$", p) and re.sub("(USDT|BTC)$", "", p) not in ("ICP", "CVX", "QNT", "MANA")]; print(len(P), "pairs", flush=True)
    with ThreadPoolExecutor(20) as ex: n = sum(ex.map(pair, P))
    print("months", n, "pairs with bars to 2021", len(list(D.glob("*.npz"))))
