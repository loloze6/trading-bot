"""15-minute candles of Binance's dollar perpetuals (what the bot trades is a perpetual), 2022-01 to 2026-08, for the 25 research coins (data.binance.vision, free, no key).
  VENV_PYTHON calm/bars.py         fetches once into ~/perp_15m/ (outside git), one file a coin; resumes
  import bars; P = bars.load("BTC")     open high low close value(USDT) n(trades) taker(USDT bought by takers), index = the bar's START, UTC
PEPE is Binance's 1000PEPE (same moves). Rule 19: these years are observed; nothing after 2026-08-31 is fetched. A coin starts at its perpetual's first month."""
import io, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import fast
D = Path.home() / "perp_15m"; MS = [str(m) for m in pd.period_range("2021-11", "2026-08", freq="M")]; COLS = {1: "open", 2: "high", 3: "low", 4: "close", 7: "value", 8: "n", 10: "taker"}
def month(a):
    c, m = a; s = {"PEPE": "1000PEPE"}.get(c, c)
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/klines/{s}USDT/15m/{s}USDT-15m-{m}.zip", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); ms = d[0].where(d[0] < 1e14, d[0] // 1000); return d[list(COLS)].rename(columns=COLS).set_axis(pd.to_datetime(ms.astype("int64"), unit="ms"))
def load(c): return pd.read_pickle(D / f"{c}.pkl")
def coins(): return [c for c in fast.COINS if (D / f"{c}.pkl").exists()]
if __name__ == "__main__":
    D.mkdir(exist_ok=True)
    with ThreadPoolExecutor(24) as ex:
        todo = [c for c in fast.COINS if not (D / f"{c}.pkl").exists()]; got = list(ex.map(month, [(c, m) for c in todo for m in MS]))
    for i, c in enumerate(todo):
        k = [x for x in got[i * len(MS):(i + 1) * len(MS)] if x is not None]
        if not k: print(c, "no perpetual"); continue
        d = pd.concat(k); d = d[~d.index.duplicated()].sort_index()[:"2026-08-31 23:59"].asfreq("15min"); d.astype("float32" if False else float).to_pickle(D / f"{c}.pkl"); print(c, d.index[0], d.index[-1], len(d), "missing", int(d.close.isna().sum()), flush=True)
