"""Open contracts (coins and dollars) of Binance's dollar perpetuals at the end of each day, 2021-12 to 2026-08, 25 research coins (data.binance.vision daily "metrics", free, no key).   VENV_PYTHON calm/open.py   -> ~/perp_15m/open/<COIN>.pkl (outside git); resumes by coin
Only the day's last line is kept (23:55 or before): known at the midnight that follows. Nothing after 2026-08-31."""
import io, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
import pandas as pd, bars
D = bars.D / "open"; DAYS = [str(d.date()) for d in pd.date_range("2021-12-01", "2026-08-31")]
def day(a):
    c, d = a; s = {"PEPE": "1000PEPE"}.get(c, c) + "USDT"
    for i in range(6):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/daily/metrics/{s}/{s}-metrics-{d}.zip", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); l = z.read(z.namelist()[0]).decode().strip().split("\n"); h = l[0].split(","); q = max(l[1:]).split(","); return float(q[h.index("sum_open_interest")]), float(q[h.index("sum_open_interest_value")])
if __name__ == "__main__":
    D.mkdir(exist_ok=True)
    with ThreadPoolExecutor(32) as ex:
        for c in bars.coins():
            if (D / f"{c}.pkl").exists(): continue
            ds = [d for d in DAYS if d >= str(bars.load(c).index[0].date())]; g = {d: v for d, v in zip(ds, ex.map(day, [(c, d) for d in ds])) if v}
            pd.DataFrame(g, ["coins", "dollars"]).T.pipe(lambda u: u.set_axis(pd.to_datetime(u.index))).to_pickle(D / f"{c}.pkl"); print(c, len(g), flush=True)
