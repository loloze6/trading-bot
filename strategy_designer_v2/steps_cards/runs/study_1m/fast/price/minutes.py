"""The price ONE MINUTE after each hour, our 25 coins, Binance's perpetuals, 2022-01 to 2026-08: the open of the 1-minute candle of hh:01, and of hh:00 beside it.   CACHE=DIR VENV_PYTHON price/minutes.py    -> CACHE/minute.pkl
Public files, no key. Why this can't leak: finished candles; nothing after 2026-08 is asked for; none of the 4 final coins."""
import io, os, sys, zipfile; from concurrent.futures import ProcessPoolExecutor; from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "checker")); import fetch_all_15m as A; from moving_fetch import OURS
D = Path(os.environ["CACHE"]); M = D / "m1"
def one(a):
    c, k = a; f = M / f"{c}_{k[-11:-4]}.pkl"
    if not f.exists():
        z = zipfile.ZipFile(io.BytesIO(A.get("https://data.binance.vision/" + k))); x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1], low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); t = pd.to_datetime(x[0], unit="ms"); s = pd.Series(x[1].to_numpy(), t); pd.DataFrame({m: s[s.index.minute == m].pipe(lambda q: q.set_axis(q.index.floor("h"))) for m in (0, 1)}).to_pickle(f)
    return c, f
if __name__ == "__main__":
    M.mkdir(exist_ok=True); J = [(c, k) for c in OURS for k in A.ls(f"data/futures/um/monthly/klines/{c}USDT/1m/", "Key") if k.endswith(".zip") and "2022-01" <= k[-11:-4] <= "2026-08"]; print(len(J), "files", flush=True); X = {}
    with ProcessPoolExecutor(4) as ex:
        for i, (c, f) in enumerate(ex.map(one, J, chunksize=2)): X.setdefault(c, []).append(f); i % 200 or print(i, flush=True)
    pd.to_pickle({m: pd.DataFrame({c: pd.concat([pd.read_pickle(f)[m] for f in v]).sort_index() for c, v in X.items()}).rename(columns={"1000PEPE": "PEPE"}).asfreq("h") for m in (0, 1)}, D / "minute.pkl"); print("done")
