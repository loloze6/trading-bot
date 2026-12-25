"""Daily money of every dollar pair of Binance, spot and perpetual, dead ones in, 2020-10 to 2026-08 (observation: BRIEFS.md rule 19); funding; open contracts on the 1st of each month; coins in circulation as CoinMarketCap published them.
  /root/venv/bin/python -W ignore later/data.py bars | first | funding | supply | open     -> /root/later/*.pkl
Why this can't leak: each day holds its own trades; a page of supply is the one of its date; nothing after 2026-08-31 is asked for; the 4 final coins are never fetched."""
import io, json, os, re, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "events"), str(HERE.parent), str(HERE.parents[1])]
import numpy as np, pandas as pd, prices as P, cross_section_wide as CW
from fetch_binance_daily import ls, get
O = Path(os.environ.get("LATER_DIR", "/root/later")); O.mkdir(exist_ok=True); A, Z = os.environ.get("LATER_FROM", "2020-10"), os.environ.get("LATER_TO", "2026-08"); NEVER = {"ICP", "CVX", "QNT", "MANA"}; EX = ThreadPoolExecutor(40); U = "https://data.binance.vision/"
def base(p): return p[:-4].removeprefix("1000000").removeprefix("1000")
def pairs(root): return [p for p in (x.split("/")[-2] for x in ls(root, "/")) if re.fullmatch(r"[A-Z0-9]+USDT", p) and base(p) not in NEVER and CW.ok(p)]
def table(k):
    b = P._z(U + k); assert b, k; z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).to_numpy()
def when(t): return pd.to_datetime(np.where(t > 1e14, t / 1000, t).astype("int64"), unit="ms")
def bars():
    for kind, root in (("perp", "data/futures/um/monthly/klines/"), ("spot", "data/spot/monthly/klines/")):
        L = pairs(root); J = [(p, k) for p, ks in zip(L, EX.map(lambda p: ls(f"{root}{p}/1d/"), L)) for k in ks if k.endswith(".zip") and A <= k[-11:-4] <= Z]; print(kind, len(L), "pairs", len(J), "files", flush=True); R = {}
        for (p, _), x in zip(J, EX.map(lambda a: table(a[1]), J)): R.setdefault(p, []).append(x)
        out = {n: {} for n in ("close", "high", "value", "buy", "trades")}
        for p, x in R.items():
            x = np.concatenate(x); d = pd.DataFrame(x[:, [4, 2, 7, 10, 8]], when(x[:, 0]).normalize(), list(out)); d = d[~d.index.duplicated()].sort_index(); d = d[d.value > 0]
            for n in out: out[n][p] = d[n]
        out = {n: pd.DataFrame(v).asfreq("D") for n, v in out.items()}; assert out["close"].index.max() <= pd.Timestamp("2026-08-31"); pd.to_pickle(out, O / f"{kind}.pkl"); print(kind, out["close"].shape, flush=True)
def holes(n=5):
    """The monthly files miss whole days (2022-02-26 to 28 and 2022-04-01, 02 for 47 perpetuals; a few others): filled from the daily files. A day the daily files do not have stays empty: trading was stopped."""
    for kind, root in (("perp", "data/futures/um/daily/klines/"), ("spot", "data/spot/daily/klines/")):
        T = pd.read_pickle(O / f"{kind}.pkl"); C = T["close"]; a = C.ffill(limit=n).notna() & C.bfill(limit=n).notna() & C.isna(); J = [(p, d) for d, p in a.stack()[lambda x: x].index]
        def one(j): b = P._z(f"{U}{root}{j[0]}/1d/{j[0]}-1d-{j[1].date()}.zip"); x = pd.read_csv(io.BytesIO(zipfile.ZipFile(io.BytesIO(b)).read(zipfile.ZipFile(io.BytesIO(b)).namelist()[0])), header=None, low_memory=False) if b else None; return None if x is None else x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float).iloc[0]
        R = list(EX.map(one, J)); k = 0
        for (p, d), x in zip(J, R):
            if x is None or not x[7] > 0: continue
            assert when(np.array([x[0]]))[0].normalize() == d; k += 1
            for m, i in (("close", 4), ("high", 2), ("value", 7), ("buy", 10), ("trades", 8)): T[m].at[d, p] = x[i]
        pd.to_pickle(T, O / f"{kind}.pkl"); print(kind, len(J), "coin-days without a price,", k, "found in the daily files", flush=True)
def funding():
    root = "data/futures/um/monthly/fundingRate/"; L = pairs(root); J = [(p, k) for p, ks in zip(L, EX.map(lambda p: ls(f"{root}{p}/"), L)) for k in ks if k.endswith(".zip") and os.environ.get("LATER_FROM", "2021-06") <= k[-11:-4] <= Z]; print(len(J), "files", flush=True); R = {}
    for (p, _), x in zip(J, EX.map(lambda a: table(a[1]), J)): R.setdefault(p, []).append(pd.Series(x[:, 2], when(x[:, 0])))
    d = pd.DataFrame({p: pd.concat(x).resample("D").sum() for p, x in R.items()}); assert d.index.max() <= pd.Timestamp("2026-08-31 23:59"); d.to_pickle(O / "funding.pkl"); print(d.shape)
def supply():
    f = O / "supply.json"; D = json.loads(f.read_text()) if f.exists() else {}
    for m in pd.date_range("2020-12-01", "2026-08-01", freq="MS"):
        s = m + pd.offsets.Week(0, weekday=6)          # the first Sunday of the month: the weekly pages are Sundays'
        if str(s.date()) in D: continue
        h = get(f"https://coinmarketcap.com/historical/{s:%Y%m%d}/").decode(); j = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S)[1]); x = json.loads(j["props"]["initialState"])["cryptocurrency"]["listingHistorical"]["data"]
        D[str(s.date())] = [{k: c.get(k) for k in ("symbol", "slug", "cmcRank", "circulatingSupply", "totalSupply", "maxSupply", "dateAdded")} | {"price": c["quote"]["USD"]["price"], "worth": c["quote"]["USD"]["marketCap"]} for c in x if c["symbol"] not in NEVER]; f.write_text(json.dumps(D)); print(s.date(), len(x), flush=True); time.sleep(1.5)
def open_():
    L = pairs("data/futures/um/daily/metrics/"); days = [str(d.date()) for d in pd.date_range("2021-12-01", "2026-08-01", freq="MS")]; q = pd.read_pickle(O / "perp.pkl")["value"]
    J = [(p, d) for d in days for p in L if p in q and pd.notna(q[p].get(pd.Timestamp(d)))]; print(len(J), "coin-days", flush=True)
    def one(a):
        b = P._z(f"{U}data/futures/um/daily/metrics/{a[0]}/{a[0]}-metrics-{a[1]}.zip")
        if not b: return None
        z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0])); v = pd.to_numeric(d.sum_open_interest_value, errors="coerce"); return float(v[v > 0].median()) if (v > 0).any() else None
    d = pd.Series(dict(zip(J, EX.map(one, J)))).unstack(0); d.index = pd.to_datetime(d.index); d.astype(float).to_pickle(O / "open.pkl"); print(d.shape, int(d.notna().sum().sum()))
def first():
    out = {}
    for kind, root in (("perp", "data/futures/um/monthly/klines/"), ("spot", "data/spot/monthly/klines/")):
        L = pairs(root); [out.setdefault(p, {}).update({kind: k[0]}) for p, k in zip(L, EX.map(lambda p: sorted(x[-11:-4] for x in ls(f"{root}{p}/1d/") if x.endswith(".zip")), L)) if k]
    (O / "first.json").write_text(json.dumps(out))
if __name__ == "__main__": {"first": first, "bars": bars, "funding": funding, "supply": supply, "open": open_, "holes": holes}[sys.argv[1]]()
