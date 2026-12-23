"""Hourly candles of every USDT pair Binance spot listed, removed ones included, 2017-08 to 2021-12 (data.binance.vision, free, no key).
  LEARN_CACHE=/root/cache/learning VENV_PYTHON fetch_hours.py    -> LEARN_CACHE/hours/<COIN>.pkl: open high low close value(USDT) trades taker(USDT bought by takers), index = the hour's start, UTC
Left out: the 4 final coins (never read), coins that are money (stable or state currencies), tokens with built-in borrowing.
Why this can't leak: no file after 2021-12 is asked for; a candle holds its own hour only and is final at its close; pairs are listed whatever happened to them later."""
import io, os, re, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
CACHE = Path(os.environ.get("LEARN_CACHE", "/root/cache/learning")); OUT = CACHE / "hours"; os.environ.setdefault("STUDY_CACHE", str(CACHE))
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import fetch_binance_daily as fb
FINAL4 = {"ICP", "CVX", "QNT", "MANA"}; MONEY = {"USDC", "TUSD", "PAX", "BUSD", "USDS", "USDSB", "SUSD", "DAI", "USDP", "UST", "FDUSD", "EUR", "GBP", "AUD", "TRY", "BRL", "RUB", "NGN", "BIDR", "BKRW", "IDRT", "UAH", "BVND", "PAXG", "WBTC", "FRAX"}
def month(k):
    z = zipfile.ZipFile(io.BytesIO(fb.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    return pd.DataFrame({"open": d[1], "high": d[2], "low": d[3], "close": d[4], "value": d[7], "trades": d[8], "taker": d[10]}).set_axis(pd.to_datetime(d[0].astype("int64"), unit="ms"))
if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True); pairs = [p.split("/")[-2] for p in fb.ls("data/spot/monthly/klines/", "/")]; coins = [p[:-4] for p in pairs if p.endswith("USDT") and p.isascii()]
    coins = [c for c in coins if c not in FINAL4 | MONEY and not re.search(r"(UP|DOWN|BULL|BEAR)$", c) or c == "JUP"]
    def keys(c): return c, [k for k in fb.ls(f"data/spot/monthly/klines/{c}USDT/1h/") if k.endswith(".zip") and k[-11:-4] <= "2021-12"]
    with ThreadPoolExecutor(32) as ex:
        todo = [(c, ks) for c, ks in ex.map(keys, coins) if ks and not (OUT / f"{c}.pkl").exists()]; print(len(coins), "coins,", len(todo), "to fetch,", sum(len(k) for _, k in todo), "months", flush=True)
        for c, fs in [(c, [ex.submit(month, k) for k in ks]) for c, ks in todo]:
            d = pd.concat([f.result() for f in fs]).sort_index(); d.index = d.index.floor("h"); d = d[~d.index.duplicated()]; assert d.index[-1] < pd.Timestamp("2022-01-01"); d.astype("float64").to_pickle(OUT / f"{c}.pkl")
    f = list(OUT.glob("*.pkl")); print("done:", len(f), "coins", round(sum(x.stat().st_size for x in f) / 1e6), "MB", flush=True)
