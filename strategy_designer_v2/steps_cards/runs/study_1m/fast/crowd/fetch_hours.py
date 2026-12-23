"""Binance spot's hourly candles of the 25 research coins, 2017-08 to 2021-12, with what the crowd did in each hour: trades, dollars, dollars bought in a hurry.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON runs/study_1m/fast/crowd/fetch_hours.py      -> STUDY_CACHE/hours.pkl (about 1 minute; not in git); with 15m: quarters.pkl, the closes only
Source: data.binance.vision (public archive, no key). Months after 2021-12 are never fetched. BCH before 2019-11 is the pair BCCUSDT (to 2018-11).
Why this can't leak: a candle's row is final at its close and is stamped here by its START, as fast.panel's; a signal may use it from the bar's close."""
import io, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
FAST = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(FAST), str(FAST.parent)]
import fast, fetch_binance_daily as b
NAMES = {0: "t", 1: "open", 2: "high", 3: "low", 4: "close", 7: "value", 8: "trades", 10: "bought"}
def month(k):
    z = zipfile.ZipFile(io.BytesIO(b.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None)[list(NAMES)].rename(columns=NAMES).astype(float)
    p = k.split("/")[4]; d["coin"] = {"BCCUSDT": "BCH"}.get(p, p[:-4]); d["t"] = pd.to_datetime(d.t, unit="ms").dt.floor("h" if "/1h/" in k else "15min"); return d if "/1h/" in k else d[["t", "coin", "close"]]
if __name__ == "__main__":
    size = sys.argv[1] if len(sys.argv) > 1 else "1h"
    pairs = [c + "USDT" for c in fast.COINS] + ["BCCUSDT"]
    with ThreadPoolExecutor(16) as ex:
        keys = [k for ks in ex.map(lambda p: b.ls(f"data/spot/monthly/klines/{p}/{size}/"), pairs) for k in ks if k.endswith(".zip") and k[-11:-4] <= "2021-12"]
        d = pd.concat(ex.map(month, keys))
    d = d.drop_duplicates(["t", "coin"], keep="last").pivot(index="t", columns="coin").sort_index(); assert d.index[-1] <= pd.Timestamp("2021-12-31 23:59")
    d.to_pickle(Path(os.environ["STUDY_CACHE"]) / {"1h": "hours.pkl", "15m": "quarters.pkl"}[size]); print(len(keys), "months", d.shape, d["close"].apply(lambda s: s.first_valid_index()).to_string())
