"""Binance's public archive of who holds what on its dollar perpetuals: one file a coin and day, a row every 5 minutes. Free, no key. NOTHING after 2024-12-31 is asked for (rule 18).
  /root/venv/bin/python positions/fetch_metrics.py ours | PAIR PAIR ...   -> /root/pos_data/m/<PAIR>.npz, by whole hours; resumable by pair
Kept for each hour H: the last row stamped at or before H minus 10 minutes, and not older than 70 minutes: open contracts (coins; dollars), long/short of the large accounts by count and by size, of all accounts, buyers'/sellers' volume (its
mean over the hour's rows). `age`: minutes between that row and H.
Why this can't leak: a row is stamped every 5 minutes; whether the stamp opens or closes its 5 minutes, and how late the row was served, cannot be measured from here (Binance's API refuses this host, its archive
answers), so a row counts 10 minutes after its stamp. Rows corrected later cannot be seen: said in RUN.md."""
import io, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "events")); import prices as P
from fetch_binance_daily import ls
D = Path("/root/pos_data/m"); D.mkdir(parents=True, exist_ok=True); LAST = "2024-12-31"; NEVER = {"ICPUSDT", "CVXUSDT", "QNTUSDT", "MANAUSDT"}
COLS = ["oi", "oi_usd", "top_n", "top_size", "all_n", "taker"]; EX = ThreadPoolExecutor(32)
def day(k):
    b = P._z(f"https://data.binance.vision/{k}"); assert b, k; z = zipfile.ZipFile(io.BytesIO(b)); return pd.read_csv(z.open(z.namelist()[0]))
def pair(p):
    f = D / f"{p}.npz"
    if f.exists(): return
    assert p not in NEVER; ks = [k for k in ls(f"data/futures/um/daily/metrics/{p}/") if k.endswith(".zip") and k[-14:-4] <= LAST]
    if not ks: print(p, "none", flush=True); return
    d = pd.concat(EX.map(day, ks)); d.index = pd.to_datetime(d.create_time, format="mixed"); d = d.iloc[:, 2:8].apply(pd.to_numeric, errors="coerce"); d.columns = COLS; d = d[~d.index.duplicated(keep="last")].sort_index(); assert d.index[-1] < pd.Timestamp("2025-01-01 00:01")
    d["stamp"] = d.index; k = (d.index + pd.Timedelta("10min")).ceil("h"); g = d.groupby(k); x = g[COLS[:5]].last(); x["taker"] = g.taker.mean(); x["age"] = (x.index - g.stamp.last()).dt.total_seconds() / 60; x["rows"] = g.size()
    x = x[x.index <= "2025-01-01"].asfreq("h"); P.save(f, np.savez_compressed, t=x.index.values.astype("datetime64[ms]").astype("int64"), **{c: x[c].values for c in x}); print(p, len(ks), "days", ks[0][-14:-4], flush=True)
def load(p): z = np.load(D / f"{p}.npz"); return pd.DataFrame({c: z[c] for c in z.files if c != "t"}, index=pd.to_datetime(z["t"], unit="ms"))
if __name__ == "__main__":
    if sys.argv[1] == "ours": from fast_coins import COINS; L = ["1000PEPEUSDT" if c == "PEPE" else c + "USDT" for c in COINS]
    else: L = sys.argv[1:]
    with ThreadPoolExecutor(3) as ex: list(ex.map(pair, L))
    print("done", flush=True)
