"""Dig 22 `own_part`: what later/data.py does not fetch, for the coins of the lists only. Public, free, no key.   VENV_PYTHON -W ignore own_part/fetch.py premium | held | hour      -> /root/own (outside git; resumes)
 premium  Binance's archive of the perpetual's gap to its index, daily candles (close of the day), monthly files
 held     Binance's archive of who holds what: one file a coin and day, a row every 5 minutes. Kept for day d: the last row stamped at or before 23:50 of d, not older than 23:00: open contracts (coins; dollars), long/short of the large accounts by count, by size, of all accounts; buyers' over sellers' volume, mean of the day's rows to 23:50.
 hour     the perpetual's price one hour after each day's close: close of the candle 00:00 to 01:00 of the next day, monthly files
Asked for: every coin of a month's list (lists.csv, places 1 to 100) from 31 days before the month to its end. The four final coins (ICP, CVX, QNT, MANA) are taken out by name before anything is asked; nothing after 2026-08-31.
Why this can't leak: rows count 10 minutes after their stamp (positions/fetch_metrics.py's rule); whether the archive corrected old rows cannot be seen."""
import io, sys, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; O = Path("/root/own"); O.mkdir(exist_ok=True); A = "https://data.binance.vision/data/futures/um/"; END = pd.Timestamp("2026-08-31"); NEVER = {"ICP", "CVX", "QNT", "MANA"}; COLS = ["oi", "oi_usd", "top_n", "top_size", "all_n", "taker"]
def base(p): return p[:-4].removeprefix("1000000").removeprefix("1000")
def get(u):
    for i in range(8):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(min(2 ** i, 30))
    raise err
def table(u, **k):
    b = get(u)
    if b is None: return None
    z = zipfile.ZipFile(io.BytesIO(b)); return pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), low_memory=False, **k)
def asked():
    L = pd.read_csv(O / "lists.csv", parse_dates=["month"]); L = L[(L.kind == "perp") & ~L.pair.map(base).isin(NEVER)]; L["pair"] = L.pair.str.replace("OLDUSDT", "USDT"); return L
def held():
    L = asked(); D = O / "held"; D.mkdir(exist_ok=True); W = {}
    for m, g in L.groupby("month"):
        for p in g.pair: W.setdefault(p, set()).update(pd.date_range(max(m - pd.Timedelta("31D"), pd.Timestamp("2020-09-01")), min(m + pd.offsets.MonthEnd(0), END)))
    todo = [p for p in sorted(W) if not (D / f"{p}.pkl").exists()]; print(len(W), "pairs,", len(todo), "to do,", sum(len(W[p]) for p in todo), "coin-days", flush=True)
    def day(a):
        p, d = a; x = table(f"{A}daily/metrics/{p}/{p}-metrics-{d.date()}.zip")
        if x is None or not len(x): return None
        t = pd.to_datetime(x.iloc[:, 0], format="mixed"); y = x.iloc[:, 2:8].apply(pd.to_numeric, errors="coerce").set_axis(COLS, axis=1).set_index(t).sort_index(); y = y[(y.index >= d) & (y.index <= d + pd.Timedelta("23h50min"))]
        if not len(y) or y.index[-1] < d + pd.Timedelta("23h"): return None
        r = y[COLS[:5]].ffill(limit=6).iloc[-1]; r["taker"] = y.taker.mean(); r.name = d; return r
    t0 = time.time()
    with ThreadPoolExecutor(48) as ex:
        for i, p in enumerate(todo, 1):
            R = [r for r in ex.map(day, [(p, d) for d in sorted(W[p])]) if r is not None]; pd.to_pickle(pd.DataFrame(R).astype("float64") if R else pd.DataFrame(columns=COLS), D / f"{p}.pkl")
            if i % 20 == 0: print(i, "of", len(todo), f"{(time.time() - t0) / 60:.0f} min", flush=True)
    print("HELD done", flush=True)
def premium():
    L = asked(); J = sorted({(p, str(q)) for p, m in zip(L.pair, L.month) for q in pd.period_range(m - pd.DateOffset(months=3), m, freq="M")})
    def one(a):
        x = table(f"{A}monthly/premiumIndexKlines/{a[0]}/1d/{a[0]}-1d-{a[1]}.zip", header=None)
        if x is None: return None
        x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); t = x[0].where(x[0] < 1e14, x[0] / 1000); return pd.Series(x[4].to_numpy(), pd.to_datetime(t.astype("int64").to_numpy(), unit="ms").normalize())
    with ThreadPoolExecutor(40) as ex: R = list(ex.map(one, J))
    out = {}; [out.setdefault(p, []).append(r) for (p, _), r in zip(J, R) if r is not None]; d = pd.DataFrame({p: (lambda s: s[~s.index.duplicated()])(pd.concat(v).sort_index()) for p, v in out.items()})[:END]; d.to_pickle(O / "premium.pkl"); print("PREMIUM", d.shape, "files", len(J), "not there", sum(r is None for r in R), flush=True)
def hour():
    L = asked(); J = sorted({(p, str(q)) for p, m in zip(L.pair, L.month) for q in pd.period_range(m, m + pd.DateOffset(months=1), freq="M") if str(q) <= "2026-08"})
    def one(a):
        x = table(f"{A}monthly/klines/{a[0]}/1h/{a[0]}-1h-{a[1]}.zip", header=None)
        if x is None: return None
        x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); t = pd.to_datetime(x[0].where(x[0] < 1e14, x[0] / 1000).astype("int64").to_numpy(), unit="ms"); k = (t.hour == 0) & (x[7] > 0).to_numpy(); return pd.Series(x[4].to_numpy()[k], t[k].normalize() - pd.Timedelta("1D"))
    with ThreadPoolExecutor(40) as ex: R = list(ex.map(one, J))
    out = {}; [out.setdefault(p, []).append(r) for (p, _), r in zip(J, R) if r is not None]; d = pd.DataFrame({p: (lambda s: s[~s.index.duplicated()])(pd.concat(v).sort_index()) for p, v in out.items()})[:END]; d.to_pickle(O / "hour.pkl"); print("HOUR", d.shape, "files", len(J), "not there", sum(r is None for r in R), flush=True)
if __name__ == "__main__": {"held": held, "premium": premium, "hour": hour}[sys.argv[1]]()
