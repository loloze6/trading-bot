"""Binance spot 1h and 1m candles of the 20 coins, 2017-08 to 2021-12 only, into /root/d (outside git).
  VENV_PYTHON fetch.py 1h | 1m      resumable, one file a coin (1h) or a coin-month (1m)
Why this can't leak: no month after 2021-12 is asked."""
import io, sys, urllib.request, urllib.error, zipfile, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
bar = sys.argv[1]
COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE".split()
PAIRS = {c: [c + "USDT"] for c in COINS}; PAIRS["BCH"] = ["BCCUSDT", "BCHABCUSDT", "BCHUSDT"]
MONTHS = [f"{y}-{m:02d}" for y in range(2017, 2022) for m in range(1, 13) if (y, m) >= (2017, 8)]
def one(a):
    pair, m = a; out = f"/root/d/{bar}/{pair}-{m}.npz"
    if os.path.exists(out): return 1
    u = f"https://data.binance.vision/data/spot/monthly/klines/{pair}/{bar}/{pair}-{bar}-{m}.zip"
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return 0
        except Exception: pass
    else: print("FAILED", pair, m, flush=True); return -1
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0,1,2,3,4,5,7,8,9,10]).to_numpy(float)
    np.savez(out, t=d[:, 0].astype("int64"), x=d[:, 1:].astype("float64" if bar == "1h" else "float32")); return 1
os.makedirs(f"/root/d/{bar}", exist_ok=True)
jobs = [(p, m) for c in COINS for p in PAIRS[c] for m in MONTHS]
with ThreadPoolExecutor(16) as ex: r = list(ex.map(one, jobs))
print(bar, len(jobs), {k: r.count(k) for k in set(r)})
