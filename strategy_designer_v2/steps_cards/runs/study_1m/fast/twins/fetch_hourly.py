"""Hourly closes and traded value of every coin Binance spot listed to 2021-12-31, the ones since removed included (data.binance.vision, free, no key).
  TWINS_CACHE=DIR VENV_PYTHON twins/fetch_hourly.py      -> DIR/hourly_USDT.pkl, DIR/hourly_BTC.pkl (float32: close, value; hour x coin)
A coin's price in dollars is its USDT pair's; before that pair exists, its BTC pair x BTCUSDT (most coins of 2017 to 2019 traded against BTC only).
Left out: the 4 final coins, dollars and other currencies, gold, copies of a coin (WBTC, BETH...), leveraged tokens.
Why this can't leak: a bar holds its own hour, stamped at its start; pairs are listed whatever became of them; NO file after 2021-12 is asked for, except by final.py."""
import io, os, re, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); os.environ.setdefault("STUDY_CACHE", "/tmp")
from fetch_binance_daily import ls, get
CACHE = Path(os.environ["TWINS_CACHE"]); FIRST, LAST = os.environ.get("TWINS_FIRST", "2017-01"), os.environ.get("TWINS_LAST", "2021-12")      # later than 2021-12: only final.py sets it, once, after the study session's yes
OUT = {"ICP", "CVX", "QNT", "MANA"} | set("USDC TUSD PAX USDP BUSD USDS USDSB SUSD DAI UST USTC FDUSD EUR GBP AUD BKRW IDRT NGN RUB TRY UAH BRL ZAR BIDR BVND PAXG WBTC RENBTC BETH BTCB WBETH WETH VAI TUSDB AEUR EURI XUSD USD1 USDE BFUSD RLUSD PYUSD GUSD FRAX LUSD USDD XAUT EURC USD0".split())
def month(k):
    z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4, 7])
    d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype({0: "int64", 4: float, 7: float})
    return pd.DataFrame({"t": pd.to_datetime(d[0].where(d[0] < 1e14, d[0] // 1000), unit="ms").dt.floor("h"), "close": d[4].astype("float32"), "value": d[7].astype("float32")})
if __name__ == "__main__":
    allp = [p.split("/")[-2] for p in ls("data/spot/monthly/klines/", "/")]
    for q in ("USDT", "BTC"):
        f = CACHE / f"hourly_{q}.pkl"
        if f.exists(): continue
        base = {p[:-len(q)] for p in allp if p.endswith(q) and p.isascii()}
        lev = {b for b in base if b in ("BULL", "BEAR") or any(b.endswith(s) and b[:-len(s)] in base | {"ETH", "EOS", "XRP", "BNB"} for s in ("UP", "DOWN", "BULL", "BEAR"))}
        base = sorted(base - OUT - lev)
        with ThreadPoolExecutor(48) as ex:
            keys = {b: [k for k in ks if k.endswith(".zip") and FIRST <= k[-11:-4] <= LAST] for b, ks in zip(base, ex.map(lambda b: ls(f"data/spot/monthly/klines/{b}{q}/1h/"), base))}
            keys = {b: k for b, k in keys.items() if k}; print(q, len(base), "pairs ever,", len(keys), "to", LAST, sum(map(len, keys.values())), "months", flush=True)
            flat = [(b, k) for b, ks in keys.items() for k in ks]; got = list(ex.map(lambda x: month(x[1]), flat))
        d = {}
        for (b, _), g in zip(flat, got): d.setdefault(b, []).append(g)
        d = {b: pd.concat(g).drop_duplicates("t").set_index("t").sort_index() for b, g in d.items()}
        out = {c: pd.DataFrame({b: x[c] for b, x in d.items()}).asfreq("h") for c in ("close", "value")}
        assert str(out["close"].index[-1])[:7] <= LAST; pd.to_pickle(out, f); print(q, out["close"].shape, out["close"].index[[0, -1]], flush=True)
