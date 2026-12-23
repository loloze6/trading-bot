"""Candles of 15 minutes and more from Binance's own spot market, 2017-08 to 2021-12-31, for the 25 research coins (data.binance.vision, free, no key).
  VENV_PYTHON candles.py              fetches once into ~/binance_15m/ (outside git), one file a coin; resumes
  import candles; px = candles.panel("15min")   same shape as fast.panel: open, high, low, close, volume (coins traded), "bar", "from"; bars 15min, 1h, 2h, 4h, 8h, 1d
                                      judged by fast.judge(pos, px, name). A coin starts 90 days after its first bar, as in fast.py.
Unit: USDT (a dollar). An hour without a trade or an outage is a missing bar (NaN), never filled here.
Why this can't leak: a bar is stamped at its START and holds its own time only; so a decision using the bar stamped t is made at t + bar. Months after 2021-12 are never
fetched. Which coins exist is today's list of the 25 (the same hindsight as fast.py's: they are coins still listed in 2026)."""
import io, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1]))
import fast
DIR = Path.home() / "binance_15m"; MONTHS = [str(m) for m in pd.period_range("2017-08", "2021-12", freq="M")]; COLS = ["open", "high", "low", "close", "volume"]
def month(a):
    c, m = a; u = f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/15m/{c}USDT-15m-{m}.zip"
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None      # not listed that month
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    d.index = pd.to_datetime(d[0].astype("int64"), unit="ms").rename("t"); return d[[1, 2, 3, 4, 5]].set_axis(COLS, axis=1)
def fetch():
    DIR.mkdir(exist_ok=True); todo = [c for c in fast.COINS if not (DIR / f"{c}.pkl").exists()]
    with ThreadPoolExecutor(24) as ex: got = list(ex.map(month, [(c, m) for c in todo for m in MONTHS]))
    for i, c in enumerate(todo):
        k = [x for x in got[i * len(MONTHS):(i + 1) * len(MONTHS)] if x is not None]
        if not k: print(c, "never listed on Binance to 2021"); continue
        d = pd.concat(k); d = d[~d.index.duplicated()].sort_index()[:fast.CHOOSE]; d.to_pickle(DIR / f"{c}.pkl"); print(c, len(d), d.index[0], d.index[-1], "missing bars", len(d.asfreq("15min")) - len(d), flush=True)
def panel(bar, coins=None):
    out = {k: {} for k in COLS}
    for c in coins or fast.COINS:
        f = DIR / f"{c}.pkl"
        if not f.exists(): continue
        d = pd.read_pickle(f)[:fast.CHOOSE]
        if bar != "15min": d = d.resample(bar).agg(fast.AGG).dropna(subset=["close"])
        d = d[d.index[0] + pd.Timedelta("90D"):]
        for k in COLS: out[k][c] = d[k]
    p = {k: pd.DataFrame(v).asfreq(bar) for k, v in out.items()}; p["bar"], p["from"] = bar, None; return p
if __name__ == "__main__": fetch()
