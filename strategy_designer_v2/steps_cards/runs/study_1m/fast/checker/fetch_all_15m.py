"""Every USDT pair Binance spot listed to 2021-12, dead ones included, 15-minute closes and dollars.  CACHE=DIR VENV_PYTHON fetch_all_15m.py   -> DIR/all15/PAIR.pkl (resumes)
Left out: leveraged tokens, stablecoins and other currencies, and the 4 final coins (never read). Why this can't leak: finished candles; no month after 2021-12 is asked for."""
import io, os, re, sys, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import pandas as pd
D = Path(os.environ["CACHE"]) / "all15"; D.mkdir(exist_ok=True); S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
def get(u):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except Exception as e: err = e
    raise RuntimeError(f"{u}: {err}")
def ls(prefix, tag):
    out, mark = [], ""
    while True:
        x = get(f"{S3}?delimiter=/&prefix={prefix}&marker={mark}").decode(); k = re.findall(rf"<{tag}>([^<]+)</{tag}>", x); k = [q for q in k if q != prefix]; out += k
        if "<IsTruncated>true" not in x or not k: return out
        mark = k[-1]
NOT = set("BUSD USDC TUSD PAX USDS USDSB SUSD DAI UST USDP FDUSD EUR GBP AUD BVND IDRT BIDR BKRW RUB TRY NGN UAH BRL PAXG ICP CVX QNT MANA".split())
def pair(p):
    if (D / f"{p}.pkl").exists(): return
    ks = [k for k in ls(f"data/spot/monthly/klines/{p}/15m/", "Key") if k.endswith(".zip") and k[-11:-4] <= "2021-12"]
    if not ks: return
    def one(k): z = zipfile.ZipFile(io.BytesIO(get("https://data.binance.vision/" + k))); return pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4, 7])
    with ThreadPoolExecutor(6) as ex: x = pd.concat(ex.map(one, ks))
    x.index = pd.to_datetime(x[0], unit="ms"); x = x[~x.index.duplicated()].sort_index()[[4, 7]].set_axis(["close", "dollars"], axis=1); x.to_pickle(D / f"{p}.pkl")
if __name__ == "__main__":
    P = [k.split("/")[-2] for k in ls("data/spot/monthly/klines/", "Prefix")]; P = [p for p in P if p.endswith("USDT") and p[:-4] not in NOT and not re.search(r"(UP|DOWN|BULL|BEAR)USDT$", p) or p in ("JUPUSDT",)]; print(len(P), "pairs", flush=True)
    with ThreadPoolExecutor(8) as ex: list(ex.map(pair, P))
    print(len(list(D.glob("*.pkl"))), "with days to 2021")
