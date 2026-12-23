"""One-minute candles of Binance's own spot market, 2017-08 to 2021-12-31, for the research coins (data.binance.vision, free, no key).
  VENV_PYTHON minutes.py          fetches once into ~/binance_1m/ (outside git), one array a coin (minutes x open, high, low, close); resumes by coin
  import minutes; A = minutes.load("BTC")      row i = the minute starting at START + i minutes
Minutes without a trade hold the last close (nothing can be hit there; the first live minute after a gap opens where it opens). NaN before the coin's first minute.
Why this can't leak: a row is stamped at its START and holds its own minute only; months after 2021-12 are never fetched."""
import io, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); DIR = Path.home() / "binance_1m"
START, STOP = pd.Timestamp("2017-08-01"), pd.Timestamp("2022-01-01"); N = (STOP - START).days * 1440; MONTHS = [str(m) for m in pd.period_range("2017-08", "2021-12", freq="M")]
def month(c, m):
    u = f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1m/{c}USDT-1m-{m}.zip"
    for i in range(6):
        try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=90).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None      # not listed that month
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4], dtype=float).to_numpy(); return d
def fetch(c):
    f = DIR / f"{c}.npy"
    if f.exists(): return
    with ThreadPoolExecutor(12) as ex: got = [x for x in ex.map(lambda m: month(c, m), MONTHS) if x is not None]
    if not got: print(c, "not on Binance to 2021", flush=True); return
    x = np.concatenate(got); i = ((x[:, 0] - START.value / 1e6) // 60000).astype(int); ok = (i >= 0) & (i < N); A = np.full((N, 4), np.nan); A[i[ok]] = x[ok, 1:]
    c0 = pd.Series(A[:, 3]).ffill().to_numpy(); empty = np.isnan(A[:, 3]); A[empty] = c0[empty, None]; np.save(DIR / f"tmp_{c}.npy", A); (DIR / f"tmp_{c}.npy").rename(f); print(c, START + pd.Timedelta(f"{int(i[ok].min())}min"), "minutes", int(ok.sum()), "empty after the start", int(empty[i[ok].min():].sum()), flush=True)
def load(c): f = DIR / f"{c}.npy"; return np.load(f, mmap_mode="r") if f.exists() else None
if __name__ == "__main__":
    import fast
    DIR.mkdir(exist_ok=True)
    with ThreadPoolExecutor(3) as ex: list(ex.map(fetch, fast.COINS))
