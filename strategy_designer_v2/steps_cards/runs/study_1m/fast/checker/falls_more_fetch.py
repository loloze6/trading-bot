"""Prices for fall_shaken.py and fall_hour.py, Binance's archive.   CACHE=DIR VENV_PYTHON falls_more_fetch.py quarter|places
quarter: 15-minute closes of the 121 perpetuals that were among the 25 most traded of a quarter (or ours), 2021-11 to 2026-08 -> CACHE/q15/PAIR.pkl
places:  hourly closes of the perpetuals at places 26 to 75 of a quarter's list -> CACHE/fh2/PAIR.pkl, the lists of 75 -> CACHE/lists_q75.json
Why this can't leak: finished candles to 2026-08-31; a list uses the 90 days before its quarter; the 4 final coins are left out."""
import json, sys; from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import facts_fetch as F
def quarter(p):
    f = F.C / "q15" / f"{p}.pkl"
    if f.exists(): return
    ks = [k for k in F.A.ls(f"data/futures/um/monthly/klines/{p}/15m/", "Key") if k.endswith(".zip") and "2021-11" <= k[-11:-4] <= "2026-08"]
    if not ks: return
    x = pd.concat([F.rows(k, [0, 4, 8]) for k in ks]); x.index = pd.to_datetime(x[0], unit="ms"); x = x[~x.index.duplicated()].sort_index()
    for d in sorted({f"{t:%Y-%m-%d}" for t in pd.date_range(x.index[0], x.index[-1], freq="15min").difference(x.index)}):
        try: z = F.rows(f"data/futures/um/daily/klines/{p}/15m/{p}-15m-{d}.zip", [0, 4, 8]); z.index = pd.to_datetime(z[0], unit="ms"); x = pd.concat([x, z])
        except RuntimeError: pass
    x = x[~x.index.duplicated()].sort_index(); x[:x.index[x[8] > 0][-1]][4].astype("float32").to_pickle(f)
if __name__ == "__main__":
    if sys.argv[1] == "quarter":
        (F.C / "q15").mkdir(exist_ok=True); P = sorted(f.stem for f in (F.C / "fh2").glob("*.pkl"))
        with ThreadPoolExecutor(16) as ex: list(ex.map(quarter, P))
    else:
        import falls_time_fetch as T
        L = T.lists(75); (F.C / "lists_q75.json").write_text(json.dumps(L)); P = sorted({p for v in L.values() for p in v}); print(len(P), "pairs", flush=True)
        with ThreadPoolExecutor(16) as ex: list(ex.map(T.one, P))
    print("done")
