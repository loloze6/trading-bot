"""2022-01 to 2026-08-31 23:59, for the ONE reading of learning_trees_4h, opened by the study session on 2026-12-24 (fast/final_reads/learning_trees_4h.json exists: the single reading is spent; this recounts it).
  VENV_PYTHON fetch_final.py binance | hours | minutes      -> /root/d/1h_final, /root/d/kh, /root/d/km (outside git); resumable
Binance spot 1h; Kraken Futures' own candles, mark (from quotes) and trade, 1h and 1m. Not the 4 final coins. No day after 2026-08-31 is asked for."""
import io, json, os, sys, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
ALL = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE SUI LDO ONDO TAO PEPE".split()
A, Z = int(pd.Timestamp("2022-03-01").timestamp()), int(pd.Timestamp("2026-09-01").timestamp())
def get(u):
    for i in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 ** i / 2)
        except Exception: time.sleep(2 ** i / 2)
    raise RuntimeError(u)
def binance(a):
    c, m = a; o = f"/root/d/1h_final/{c}USDT-{m}.npz"
    if os.path.exists(o): return 1
    b = get(f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1h/{c}USDT-1h-{m}.zip")
    if b is None: return 0
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4, 5, 7, 8, 9, 10]); d = d[pd.to_numeric(d[0], errors="coerce").notna()].to_numpy(float); t = np.where(d[:, 0] > 1e14, d[:, 0] / 1000, d[:, 0]).astype("int64"); np.savez(o, t=t, x=d[:, 1:]); return 1
def kraken(a):
    kind, c, bar, s, e = a; o = f"/root/d/k{bar[-1]}/{kind}-{c}-{s}.npy"
    if os.path.exists(o): return 1
    b = get(f"https://futures.kraken.com/api/charts/v1/{kind}/PF_{'XBT' if c == 'BTC' else c}USD/{bar}?from={s}&to={e - 1}"); k = json.loads(b)["candles"] if b else []
    np.save(o, np.array([[int(x["time"]) // 1000, float(x["open"]), float(x["high"]), float(x["low"]), float(x["close"]), float(x["volume"])] for x in k]).reshape(-1, 6)); return len(k)
if __name__ == "__main__":
    for f in ("1h_final", "kh", "km"): os.makedirs(f"/root/d/{f}", exist_ok=True)
    w = sys.argv[1]
    if w == "binance": f, jobs, n = binance, [(c, f"{y}-{m:02d}") for c in ALL for y in range(2020, 2027) for m in range(1, 13) if (y >= 2022) and (y, m) <= (2026, 8)], 16
    else:
        bar, step = ("1h", 1900 * 3600) if w == "hours" else ("1m", 1980 * 60); f, n = kraken, 12; first = lambda c: A if w == "hours" else max(A, int(FIRST[c]))
        if w == "minutes": FIRST = {c: min(x[0, 0] for x in (np.load(f"/root/d/kh/mark-{c}-{s}.npy") for s in range(A, Z, 1900 * 3600)) if len(x)) // 3600 * 3600 for c in ALL}
        jobs = [(k, c, bar, s, min(s + step, Z)) for s0 in (0,) for c in ALL for s in range(first(c), Z, step) for k in ("mark", "trade")]
        jobs.sort(key=lambda j: (hash((j[3] - A) // step % 7), j[3]))     # spread over the years first, so that a part already covers them all
    t0 = time.time(); done = 0
    with ThreadPoolExecutor(n) as ex:
        for i, r in enumerate(ex.map(f, jobs)):
            if i % 2000 == 0: print(w, i, "of", len(jobs), round(time.time() - t0), "s", flush=True)
    print(w, "done", len(jobs), round(time.time() - t0), "s", flush=True)
