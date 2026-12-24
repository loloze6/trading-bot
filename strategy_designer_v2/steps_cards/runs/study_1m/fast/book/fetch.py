"""Dig 5, book: Binance futures' archive, 2023-01-01 to 2026-08-31, on 5 minutes and on hours (rule 19 of BRIEFS.md: 2025-26 may be observed).   VENV_PYTHON fetch.py book | price   -> /root/book (outside git, resumes by coin and year; every row kept, `table` puts them on 5 minutes or hours)
book:  daily/bookDepth: money (USDT) of all orders within 0.2 (from the day the archive has it), 1, 2 and 5 % under (-) and over (+) the price. Hours exactly as depth/fetch.py (a row is known ONE MINUTE after its stamp; hour H = rows stamped in (H - 61 min, H - 1 min]; average, last row, count),
       so the frozen rule reads the same thing. 5 minutes T: the average of the rows stamped in (T - 6 min, T - 1 min], and their number.
price: 1-minute candles, 2022-11 to 2026-08: price at T and at T + 1 minute, money traded in the 5 minutes before T and the part of it bought by the hurried side (the taker), highest and lowest price.
CAN'T LEAK: everything at T is stamped before T, except `after`, the price one can have a minute later. Nothing after 2026-08-31 is fetched (asserted)."""
import io, sys, time; from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
import importlib.util as iu; s_ = iu.spec_from_file_location("depth_fetch", HERE.parent / "depth/fetch.py"); F = iu.module_from_spec(s_); s_.loader.exec_module(F)
D = Path("/root/book"); COINS = F.COINS; YEARS = (2023, 2024, 2025, 2026); END = "2026-08-31"; LV = [-5, -2, -1, -.2, .2, 1, 2, 5]
def rows(c, d):
    b = F.get(f"daily/bookDepth/{F.sym(c)}/{F.sym(c)}-bookDepth-{d}.zip")
    if b is None: return None
    x = pd.read_csv(io.BytesIO(b)); x["timestamp"] = pd.to_datetime(x.timestamp); x["percentage"] = x.percentage.astype(float); w = x[x.percentage.isin(LV)].pivot_table(index="timestamp", columns="percentage", values="notional", aggfunc="last").sort_index().reindex(columns=LV); return w[w[[-5, -2, -1, 1, 2, 5]].notna().all(axis=1)].astype("float32")
def book(a):
    c, y = a; f = D / f"rows_{c}_{y}.pkl"; days = [str(d.date()) for d in pd.date_range(f"{y}-01-01", min(f"{y}-12-31", END))]; assert days[-1] <= END
    if f.exists(): return c, y, "had"
    with ThreadPoolExecutor(6) as ex: S = [w for w in ex.map(lambda d: rows(c, d), days) if w is not None]
    pd.to_pickle(pd.concat(S).sort_index() if S else None, f); return c, y, len(days) - len(S), "days without a file"
def table(c, fr):
    """the rows on 5 minutes ("5min") or hours ("h"): mean and last of each level, n"""
    S = [pd.read_pickle(D / f"rows_{c}_{y}.pkl") for y in YEARS]; w = pd.concat([s for s in S if s is not None]).astype(float); w.columns = list(w.columns); g = w.groupby((w.index + pd.Timedelta("1min")).ceil(fr)); o = pd.concat({"mean": g.mean(), "last": g.last()}, axis=1); o["n"] = g.size(); return o[:END + " 23:59"]
def price(c):
    f = D / f"price_{c}.pkl"
    if f.exists(): return c, "had"
    S = []
    for m in pd.period_range("2022-11", "2026-08", freq="M"):
        b = F.get(f"monthly/klines/{F.sym(c)}/1m/{F.sym(c)}-1m-{m}.zip")
        if b is None: continue
        x = pd.read_csv(io.BytesIO(b), header=None, usecols=[0, 1, 2, 3, 7, 10], skiprows=1 if b[:4] == b"open" else 0); x.index = pd.to_datetime(x[0], unit="ms"); S.append(x[[1, 2, 3, 7, 10]].set_axis(["o", "hi", "lo", "v", "tb"], axis=1))
    x = pd.concat(S); x = x[~x.index.duplicated()].sort_index(); T = x.index[x.index.minute % 5 == 0]; g = x.groupby((x.index + pd.Timedelta("1min")).ceil("5min"))
    o = pd.DataFrame({"at": x.o.reindex(T), "after": x.o.reindex(T + pd.Timedelta("1min")).to_numpy()}); o["money"], o["bought"], o["hi"], o["lo"] = (g[k].agg(h).reindex(T) for k, h in (("v", "sum"), ("tb", "sum"), ("hi", "max"), ("lo", "min"))); assert o.index[-1] <= pd.Timestamp(END + " 23:55"); o.to_pickle(f); return c, len(o)
if __name__ == "__main__":
    s = time.time(); W = [(c, y) for y in (2025, 2026, 2024, 2023) for c in COINS] if sys.argv[1] == "book" else COINS
    with ProcessPoolExecutor(8 if sys.argv[1] == "book" else 4) as ex:
        for o in ex.map({"book": book, "price": price}[sys.argv[1]], W): print(*o, round((time.time() - s) / 60, 1), "min", flush=True)
