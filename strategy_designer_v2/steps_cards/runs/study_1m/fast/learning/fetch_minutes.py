"""Average price (value / volume) of the 1st, 2nd, 5th and 15th minute after each hour, Binance spot's one-minute candles, 2018-04 to 2021-12, the coins the candidate trades.
  VENV_PYTHON fetch_minutes.py [seconds]     resumes, stops after that many seconds (100)     -> LEARN_CACHE/minutes/<coin>-<month>.pkl, then LEARN_CACHE/minutes.pkl {1, 2, 5, 15: frame hour x coin}
A minute without a trade has no price. Why this can't leak: used only as the price paid after a decision; no file after 2021-12 is asked for."""
import io, sys, time, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import walk, fast, signals as S, fetch_hours as F     # fast before fetch_hours, which puts the folder above on the path
D = S.CACHE / "minutes"; T0 = time.time(); STOP = float(sys.argv[1]) if len(sys.argv) > 1 else 100
def one(a):
    c, m = a; f = D / f"{c}-{m}.pkl"
    if f.exists() or time.time() - T0 > STOP: return f.exists()
    z = zipfile.ZipFile(io.BytesIO(F.fb.get(f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1m/{c}USDT-1m-{m}.zip"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 5, 7]).apply(pd.to_numeric, errors="coerce").dropna(); t = pd.to_datetime(d[0].astype("int64"), unit="ms").dt.floor("min"); assert t.max() < pd.Timestamp("2022-01-01")
    d = pd.DataFrame({"hour": t.dt.floor("h"), "k": t.dt.minute + 1, "p": (d[7] / d[5]).where(d[5] > 0)}); d = d[d.k.isin([1, 2, 5, 15])].drop_duplicates(["hour", "k"]).pivot(index="hour", columns="k", values="p"); d.to_pickle(f); return True
if __name__ == "__main__":
    D.mkdir(exist_ok=True); todo = []
    for c in fast.COINS:
        f = S.CACHE / "hours" / f"{c}.pkl"
        if f.exists(): s = max(pd.read_pickle(f).index[0], pd.Timestamp("2018-03-31")); todo += [(c, str(m)) for m in pd.period_range(s, "2021-12", freq="M")]
    with ThreadPoolExecutor(16) as ex: ok = list(ex.map(one, todo))
    print(sum(ok), "of", len(todo), "coin-months", flush=True)
    if all(ok): A = {c: pd.concat([pd.read_pickle(D / f"{x}-{m}.pkl") for x, m in todo if x == c]).sort_index() for c in {c for c, _ in todo}}; pd.to_pickle({k: pd.DataFrame({c: v[k] for c, v in A.items()}) for k in (1, 2, 5, 15)}, S.CACHE / "minutes.pkl"); print("done")
