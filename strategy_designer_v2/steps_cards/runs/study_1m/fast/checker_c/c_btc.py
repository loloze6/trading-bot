"""15-minute candles of Binance's BTC pairs to 2021-12, and the 15-minute panel of both kinds of pair.
  c_btc.py fetch  -> /root/m1/btc15.pkl     c_btc.py panel -> /root/m1/q15.npz
A coin's price: its USDT pair (from my own minutes); before that pair exists, its BTC pair x BTCUSDT, FLAGGED. Why this can't leak: each candle holds its own quarter of an hour; no month after 2021-12."""
import sys, io, zipfile, re, glob, os, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from c_fetch import get, ls, STABLE, FINAL
D = "/root/m1/"; A = int(np.datetime64("2017-08-17T00:00", "m").astype(int)); END = int(np.datetime64("2022-01-01T00:00", "m").astype(int)); NQ = (END - A) // 15
OUTB = set(STABLE) | set(FINAL) | set("WBTC RENBTC BETH BTCB PAXG BTCST USTC WETH VAI BIDR".split())
def month(k):
    z = zipfile.ZipFile(io.BytesIO(get("https://data.binance.vision/" + k))); a = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 4, 7, 8]).to_numpy(float); return a
def many(ks): 
    with ThreadPoolExecutor(12) as ex: return ks, list(ex.map(month, ks))
def hour15(f):
    z = np.load(f); t = z["t"]; ok = (t >= A) & (t < END); q = (t[ok] - A) // 15; o = np.full(NQ, np.nan); c = o.copy(); v = np.zeros(NQ); c[q] = z["c"][ok]; o[q[::-1]] = z["o"][ok][::-1]; np.add.at(v, q, z["v"][ok].astype(float)); return os.path.basename(f)[:-8], o, c, v
if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        ps = [k.split("/")[-2] for k in ls("data/spot/monthly/klines/", 1)]; ps = [p for p in ps if p.isascii() and p.endswith("BTC") and p[:-3] not in OUTB and not re.search(r"(UP|DOWN|BULL|BEAR)$", p[:-3])]
        with ThreadPoolExecutor(32) as ex: K = [k for ks in ex.map(lambda p: ls(f"data/spot/monthly/klines/{p}/15m/"), ps) for k in ks if k.endswith(".zip") and k[-11:-4] <= "2021-12"]
        print(len(K), "months", flush=True)
        with ProcessPoolExecutor(4) as ex: R = [x for ks, g in ex.map(many, [K[i::40] for i in range(40)]) for x in zip(ks, g)]
        S = {}
        for k, a in R: S.setdefault(k.split("/")[4][:-3], []).append(a)
        pd.to_pickle({p: (lambda x: x[np.argsort(x[:, 0])])(np.concatenate(a)) for p, a in S.items()}, D + "btc15.pkl"); print(len(S), "BTC pairs")
    else:
        fs = [f for f in sorted(glob.glob(D + "*USDT.npz")) if os.path.basename(f)[:-8] not in FINAL]
        with ProcessPoolExecutor(3) as ex: U = {r[0]: r[1:] for r in ex.map(hour15, fs)}
        B = pd.read_pickle(D + "btc15.pkl"); btc = pd.Series(U["BTC"][1]).ffill().to_numpy(); names = sorted(set(U) | set(B)); n = len(names); o, c = np.full((2, NQ, n), np.nan, "f8"); v = np.zeros((NQ, n)); kind = np.zeros((NQ, n), "i1"); tr = np.zeros((NQ, n), "f4")
        for j, p in enumerate(names):
            s = NQ
            if p in U: o[:, j], c[:, j], v[:, j] = U[p]; s = int(np.argmax(np.isfinite(U[p][1]))); kind[s:, j] = 1
            if p in B:
                a = B[p]; q = (a[:, 0] // 60000 - A).astype(int) // 15; m = (q >= 0) & (q < s); q = q[m]; a = a[m]; prev = btc[np.maximum(q - 1, 0)]
                o[q, j] = a[:, 1] * prev; c[q, j] = a[:, 2] * btc[q]; v[q, j] = a[:, 3] * btc[q]; kind[:s, j] = 2; tr[q, j] = a[:, 4]
        np.savez(D + "q15.npz", names=names, o=o, c=c, v=v, kind=kind, trades=tr); print(n, "coins,", int((kind == 2).any(0).sum()), "with a BTC-pair time,", sum(p not in U for p in names), "never had a USDT pair to 2021")
