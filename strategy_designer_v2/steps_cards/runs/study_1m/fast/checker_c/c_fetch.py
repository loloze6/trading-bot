"""One-minute candles of Binance spot's USDT pairs, dead ones in, to 2021-12 (data.binance.vision), one file per pair.
  VENV_PYTHON c_fetch.py first|all    -> /root/m1/PAIR.npz: t (minute, unix/60), o h l c, v (USDT traded), tick (per row: the month's price step)
  VENV_PYTHON c_fetch.py funding      -> /root/m1/funding.pkl
Why this can't leak: each candle holds its own minute; the pair list is the archive's, whatever happened later; no month after 2021-12 is asked."""
import io, re, sys, os, urllib.request, zipfile, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
S = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"; OUT = "/root/m1/"
FIRST = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()
FINAL = "ICP CVX QNT MANA".split()   # the final coins: never read, so never fetched
STABLE = "USDC TUSD BUSD PAX USDP USDS USDSB SUSD UST DAI EUR GBP AUD FDUSD BKRW BVND IDRT NGN RUB TRY UAH BRL ZAR".split()
def get(u):
    for i in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except Exception as e: err = e
    raise err
def ls(prefix, delim=""):
    out, mark = [], ""
    while True:
        t = get(f"{S}?prefix={prefix}&marker={mark}" + ("&delimiter=/" if delim else "")).decode()
        k = re.findall(r"<Prefix>([^<]+)</Prefix>", t)[1:] if delim else re.findall(r"<Key>([^<]+)</Key>", t); out += k
        if "<IsTruncated>true" not in t: return out
        m = re.search(r"<NextMarker>([^<]+)", t); mark = m[1] if m else k[-1]
def month(k):
    z = zipfile.ZipFile(io.BytesIO(get("https://data.binance.vision/" + k)))
    d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4, 7]); a = d.to_numpy(float)
    p = np.rint(a[:, 1:5] * 1e8).astype(np.int64); tick = np.gcd.reduce(p.ravel()) / 1e8
    return (a[:, 0] // 60000).astype(np.int64), a[:, 1:5], a[:, 5], np.full(len(a), tick)
def pair(p):
    f = OUT + p + ".npz"
    if os.path.exists(f): return p, 0
    keys = sorted(k for k in ls(f"data/spot/monthly/klines/{p}/1m/") if k.endswith(".zip") and k[-11:-4] <= "2021-12")
    if not keys: return p, 0
    with ThreadPoolExecutor(6) as ex: r = list(ex.map(month, keys))
    t, x, v, k = (np.concatenate([q[i] for q in r]) for i in range(4)); t, i = np.unique(t, return_index=True); x = x[i]
    np.savez(f + ".tmp.npz", t=t, o=x[:, 0], h=x[:, 1], l=x[:, 2], c=x[:, 3], v=v[i].astype("f4"), tick=k[i]); os.rename(f + ".tmp.npz", f)
    return p, len(t)
def fund(p):
    out = []
    for k in ls(f"data/futures/um/monthly/fundingRate/{p}/"):
        if k.endswith(".zip") and k[-11:-4] <= "2021-12":
            z = zipfile.ZipFile(io.BytesIO(get("https://data.binance.vision/" + k))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()]   # some files have no header
            out.append(pd.DataFrame({"pair": p, "t": d.iloc[:, 0].astype("int64") // 60000, "rate": d.iloc[:, -1].astype(float)}))
    return pd.concat(out) if out else None
if __name__ == "__main__":
    if sys.argv[1] == "funding":
        ps = [k.split("/")[-2] for k in ls("data/futures/um/monthly/fundingRate/", 1)]; ps = [p for p in ps if p.isascii() and p.endswith("USDT") and p[:-4] not in FINAL]
        with ThreadPoolExecutor(24) as ex: r = [x for x in ex.map(fund, ps) if x is not None]
        d = pd.concat(r); d.to_pickle(OUT + "funding.pkl"); print(len(d), d.pair.nunique()); sys.exit()
    if sys.argv[1] == "first": ps = [c + "USDT" for c in FIRST] + ["BCHABCUSDT"]
    else:
        ps = [k.split("/")[-2] for k in ls("data/spot/monthly/klines/", 1)]
        ps = [p for p in ps if p.isascii() and p.endswith("USDT") and p[:-4] not in STABLE + FINAL and not (re.search(r"(UP|DOWN|BULL|BEAR)$", p[:-4]) and p[:-4] not in ("JUP", "SYRUP", "UP"))]
        print(len(ps), "pairs asked", flush=True)
    with ProcessPoolExecutor(4) as ex:
        for p, n in ex.map(pair, ps): print(p, n, flush=True) if n else None
