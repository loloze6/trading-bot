"""Dig 19 (the bot and its opposite), made BEFORE the author's rule or any number: my own list of the coins of the time, and the hours of the worst jumps, so that a rebuild owes nothing to the author's files.
  CACHE=DIR VENV_PYTHON -W ignore opposites_lists.py lists | jumps | hours | read    -> opposites_lists.csv.gz, opposites_jumps.json, CACHE/opp_1h/
LISTS. At each month's first day, 2020-09 to 2026-08: Binance's dollar perpetuals ranked by dollars traded over the 90 days before, first traded 90 days before or more, still traded the day before; dead ones in; stocks, metals, indices, stablecoins out (not_coins.json); ICP, CVX, QNT, MANA never read. Places 1 to 200 kept. Contract prices as Binance quotes them (1000PEPE is one contract).
JUMPS. For a coin SOLD: a month held in units loses last / first - 1 of its share; set again each day at a fixed share it loses the SUM of the days' moves; the worst day; the worst moment inside a day (that day's high over the close before): what a margin account sees.
HOURS. Binance's hourly candles of the 30 coin-months worst for a seller among places 1 to 160, RAVE's April 2026 whatever its rank.
No result of the pair, of a rule or of the bot is computed here.
Why this can't leak: a list reads the days before its month; jumps are described after the fact, to bound what could happen; no day after 2026-08-31 is asked for or kept."""
import io, json, os, sys, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
import fetch_all_15m as A
from moving_lists import FINAL, NOT, base, V
from fact_choice import STOCKS
C = Path(os.environ["CACHE"]); H = Path(__file__).resolve().parent; D1 = pd.Timedelta("1D"); END = pd.Timestamp("2026-08-31"); OH = C / "opp_1h"; OH.mkdir(exist_ok=True)
def raw():
    f = C / "opp_raw.pkl"
    if f.exists(): return pd.read_pickle(f)
    X = {}
    for p in sorted({f.stem for f in (C / "perp1d").glob("*USDT.pkl")} | {f.stem[:-8] for f in (C / "fd").glob("*_2025-01.pkl")}):
        if base(p) in FINAL | NOT or p[:-4] in STOCKS: continue
        x = [pd.read_pickle(g) for g in (C / "perp1d" / f"{p}.pkl", C / "fd" / f"{p}_2025-01.pkl") if g.exists()]; x = [v for v in x if v is not None and len(v)]
        if x: x = pd.concat(x).sort_index(); x = x[~x.index.duplicated()][:END]; X[p[:-4]] = x[x.dollars > 0]
    out = {k: pd.DataFrame({c: x[k] for c, x in X.items() if k in x}).asfreq("D") for k in ("open", "high", "low", "close", "dollars")}; pd.to_pickle(out, f); return out
def lists():
    X = raw(); M = X["dollars"]; first = M.apply(pd.Series.first_valid_index); R = []
    for q in pd.date_range("2020-09-01", "2026-08-01", freq="MS"):
        s = M[q - 90 * D1:q - D1].sum(); ok = [c for c in M if pd.notna(first[c]) and first[c] <= q - 90 * D1 and pd.notna(M.at[q - D1, c])]; s = s[ok].sort_values(ascending=False)[:200]; R += [(str(q.date()), c, i, round(v / 90e6, 2), str(first[c].date())) for i, (c, v) in enumerate(s.items(), 1)]
    d = pd.DataFrame(R, columns=["month", "coin", "place", "dollars a day, millions", "first day"]); d.to_csv(H / "opposites_lists.csv.gz", index=False, compression={"method": "gzip", "mtime": 0}); print(len(d), "rows", d.month.nunique(), "months", d.coin.nunique(), "coins; coins in a month: least", d.groupby("month").size().min()); return d
def jumps():
    X = raw(); cl, hi = X["close"], X["high"]; d = pd.read_csv(H / "opposites_lists.csv.gz"); d = d[~d.coin.isin(["BTC"])]; R = []; r = cl / cl.shift(1) - 1; up = hi / cl.shift(1) - 1
    for q, g in d.groupby("month"):
        a = pd.Timestamp(q); z = a + pd.offsets.MonthEnd(0)
        for c, pl in zip(g.coin, g.place):
            y = r.loc[a:z, c].dropna(); u = up.loc[a:z, c].dropna()
            if len(y) and len(u): R.append((q, c, pl, float((1 + y).prod() - 1), float(y.sum()), float(y.max()), str(y.idxmax().date()), float(u.max()), str(u.idxmax().date()), len(y), (z - a).days + 1))
    j = pd.DataFrame(R, columns=["month", "coin", "place", "held", "daily", "worst day", "on", "worst moment", "at", "days", "of"]); j.to_pickle(C / "opp_jumps.pkl"); o = {"coin-months": len(j), "stopped inside a month (dead or removed)": int((j.days < j.of).sum())}
    for n, m in (("places 2 to 60", j.place <= 60), ("61 to 100", j.place.between(61, 100)), ("101 to 160", j.place.between(101, 160))):
        k = j[m]; o[n] = {"coin-months": len(k), "months of +100 % or more": int((k.held >= 1).sum()), "days of +50, +100, +200, +400 % close to close": [int((r_ >= v).sum()) for r_ in [np.concatenate([r.loc[pd.Timestamp(q):pd.Timestamp(q) + pd.offsets.MonthEnd(0), g.coin].to_numpy().ravel() for q, g in k.groupby("month")])] for v in (.5, 1, 2, 4)], "worst, as many times the share sold: a month held; set again each day; a day; a moment": [round(float(k[v].max()), 2) for v in ("held", "daily", "worst day", "worst moment")], "of whom": [f"{k.loc[k[v].idxmax()].coin} {k.loc[k[v].idxmax()].month[:7]}" for v in ("held", "daily", "worst day", "worst moment")], "largest share of the account a coin can be sold at for 3 % at most, %: by the worst day; by the worst moment; by the month set again each day": [round(3 / float(k[v].max()), 2) for v in ("worst day", "worst moment", "daily")]}
    t = j[j.place <= 160].sort_values("held", ascending=False).head(30); o["the 30 worst months held, places to 160"] = [[a, b, int(c), *[round(float(v), 2) for v in w]] for a, b, c, *w in t[["month", "coin", "place", "held", "daily", "worst day", "worst moment"]].to_numpy()]; w = j[j.coin == "RAVE"]; o["RAVE, by month: place, held, daily, worst day, worst moment"] = [[a, int(b), *[round(float(v), 2) for v in z]] for a, b, *z in w[["month", "place", "held", "daily", "worst day", "worst moment"]].to_numpy()]; y = r["RAVE"]["2026-04"]; o["RAVE, April 2026, day by day: close, %, high over the close before, %"] = {str(q.day): [round(float(cl.at[q, "RAVE"]), 3), round(100 * float(v)), round(100 * float(up.at[q, "RAVE"]))] for q, v in y.items()}
    (H / "opposites_jumps.json").write_text(json.dumps(o, indent=1) + "\n"); [print(a, json.dumps(b)) for a, b in o.items()]
def klines(p, bar, m, day=None):
    """a month (or a day) of Binance's perpetual candles, None if the archive has none"""
    k = f"data/futures/um/{'daily' if day else 'monthly'}/klines/{p}/{bar}/{p}-{bar}-{day or m}.zip"
    try: b = A.get(V + k)
    except RuntimeError as e:
        if "404" in str(e): return None
        raise
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=range(9), low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); x.index = pd.to_datetime(x[0], unit="ms"); return x[[1, 2, 3, 4, 7]].set_axis(["open", "high", "low", "close", "dollars"], axis=1)
def highs():
    """the days' open, high, low of 2025-26, which my earlier files lack"""
    d = pd.read_csv(H / "opposites_lists.csv.gz"); d = d[d.month >= "2025"]; f = C / "opp_hi"; f.mkdir(exist_ok=True); J = sorted({(c, m[:7]) for c, m in zip(d.coin, d.month)}); J = [j for j in J if not (f / f"{j[0]}_{j[1]}.pkl").exists()]
    def one(j): x = klines(j[0] + "USDT", "1d", j[1]); (x if x is not None else pd.DataFrame()).to_pickle(f / f"{j[0]}_{j[1]}.pkl"); return x is not None
    with ThreadPoolExecutor(32) as ex: r = list(ex.map(one, J))
    print("coin-months asked", len(r), "found", sum(r)); X = raw(); G = [(p.stem.rsplit("_", 1)[0], pd.read_pickle(p)) for p in f.glob("*.pkl")]; G = [(c, x[:END]) for c, x in G if len(x)]; gap = []
    for k in ("open", "high", "low"):
        y = pd.concat([x[k].rename(c) for c, x in G]).to_frame("v").assign(c=[c for c, x in G for _ in range(len(x))]).pivot_table(index=lambda i: i, columns="c", values="v") if False else pd.DataFrame({c: pd.concat([x[k] for q, x in G if q == c]) for c in {q for q, _ in G}}); X[k] = X[k].reindex(index=X["close"].index, columns=X["close"].columns).combine_first(y)
    y = pd.DataFrame({c: pd.concat([x["close"] for q, x in G if q == c]) for c in {q for q, _ in G}}); g = (y / X["close"].reindex(index=y.index, columns=y.columns) - 1).abs().stack(); print("closes against my earlier files: largest gap", float(g.max()), "days", len(g)); pd.to_pickle(X, C / "opp_raw.pkl")
def spot():
    """2018-01 to 2021-12, Binance spot (the futures are too young): the same list on spot dollars, from my 15-minute files"""
    f = C / "opp_spot.pkl"
    if not f.exists():
        L = {}
        for p in sorted((C / "all15").glob("*USDT.pkl")):
            b = base(p.stem)
            if b in FINAL | NOT or b in STOCKS: continue
            x = pd.read_pickle(p); L[p.stem[:-4]] = x
        k = next(iter(L.values())); print("15-minute columns", list(k.columns), k.index[:2].tolist()); D = {c: x.set_axis(["close", "dollars"], axis=1) if list(x.columns) != ["close", "dollars"] else x for c, x in L.items()}; pd.to_pickle({"close": pd.DataFrame({c: x.close.resample("D").last() for c, x in D.items()}), "high": pd.DataFrame({c: x.close.resample("D").max() for c, x in D.items()}), "dollars": pd.DataFrame({c: x.dollars.resample("D").sum() for c, x in D.items()})}, f)
    X = pd.read_pickle(f); M = X["dollars"].where(X["dollars"] > 0); first = M.apply(pd.Series.first_valid_index); R = []
    for q in pd.date_range("2018-01-01", "2021-12-01", freq="MS"):
        s = M[q - 90 * D1:q - D1].sum(); ok = [c for c in M if pd.notna(first[c]) and first[c] <= q - 90 * D1 and pd.notna(M.at[q - D1, c])] if q - D1 in M.index else []; s = s[ok].sort_values(ascending=False)[:200]; R += [(str(q.date()), c, i, round(v / 90e6, 2), str(first[c].date())) for i, (c, v) in enumerate(s.items(), 1)]
    d = pd.DataFrame(R, columns=["month", "coin", "place", "dollars a day, millions", "first day"]); d.to_csv(H / "opposites_lists_spot.csv.gz", index=False, compression={"method": "gzip", "mtime": 0}); n = d.groupby("month").size(); print(len(d), "rows", d.coin.nunique(), "coins; by month", {k[:7]: int(v) for k, v in n.items() if k[5:7] in ("01", "07")})
def mark(p, m):
    """Binance's MARK price by the hour, the one a margin account is judged on"""
    k = f"data/futures/um/monthly/markPriceKlines/{p}/1h/{p}-1h-{m}.zip"
    try: b = A.get(V + k)
    except RuntimeError: return None
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=range(5), low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); x.index = pd.to_datetime(x[0], unit="ms"); return x[[1, 2, 3, 4]].set_axis(["open", "high", "low", "close"], axis=1)
def hours():
    j = pd.read_pickle(C / "opp_jumps.pkl"); j = j[j.place <= 160]; T = {("RAVE", "2026-04")}
    for v in ("held", "daily", "worst day", "worst moment"): t = j.sort_values(v, ascending=False).head(30); T |= set(zip(t.coin, t.month.str[:7]))
    def one(t):
        f = OH / f"{t[0]}_{t[1]}.pkl"
        if not f.exists(): pd.to_pickle((klines(t[0] + "USDT", "1h", t[1]), mark(t[0] + "USDT", t[1])), f)
        return t, *[x is not None for x in pd.read_pickle(f)]
    with ThreadPoolExecutor(16) as ex: r = list(ex.map(one, sorted(T)))
    print(len(r), "coin-months; trades there", sum(a for _, a, _ in r), "mark there", sum(b for *_, b in r), "without mark", [t for t, _, b in r if not b][:12])
def read():
    """what the seller of a share set again each day at 00:00 UTC goes through inside the days: on trades, and on the mark"""
    j = pd.read_pickle(C / "opp_jumps.pkl").set_index(["coin", "month"]); o = json.loads((H / "opposites_jumps.json").read_text()); R = []
    for f in OH.glob("*.pkl"):
        c, m = f.stem.rsplit("_", 1); x, k = pd.read_pickle(f)
        if x is None: continue
        q = j.loc[(c, m + "-01")]; d = x.index.normalize(); o0 = x.open.groupby(d).transform("first"); u = x.high / o0 - 1; h = x.close / x.open - 1; r = [c, m, int(q.place), round(float(q.held), 2), round(float(q.daily), 2), round(float(q["worst day"]), 2), round(float(u.max()), 2), str(u.idxmax())[:13], round(float((x.high / x.open - 1).max()), 2)]
        if k is not None: k = k[k.index.isin(x.index)]; r += [round(float((k.high / k.open.groupby(k.index.normalize()).transform("first") - 1).max()), 2)]
        R.append(r)
    R.sort(key=lambda r: -r[6]); o["inside the day, hours: coin, month, place, month held, set again each day, worst day, worst moment on trades since 00:00, when, worst hour, worst moment on the mark"] = R; ok = [r for r in R if len(r) > 9]; o["worst moment, trades and mark differ by a third or more"] = [[*r[:2], r[6], r[9]] for r in ok if r[6] > 1.33 * max(r[9], .01)]
    x, k = pd.read_pickle(OH / "RAVE_2026-04.pkl"); y = x["2026-04-08":"2026-04-21"]; o["RAVE, the 12 worst hours for a seller: hour, close over open, high over open, dollars traded millions"] = [[str(i)[:13], round(float(y.close[i] / y.open[i] - 1), 2), round(float(y.high[i] / y.open[i] - 1), 2), round(float(y.dollars[i]) / 1e6, 1)] for i in (y.close / y.open).nlargest(12).index]
    rs = {}
    for n in (1, 4, 8, 12, 24): z = x.close.resample(f"{n}h").last(); g = z.pct_change().fillna(z.iloc[0] / x.open.iloc[0] - 1); rs[f"every {n} h"] = [round(float(g.sum()), 2), round(float(g.max()), 2)]
    o["RAVE, April 2026: share lost by a seller who sets it again every n hours; its worst step"] = rs; (H / "opposites_jumps.json").write_text(json.dumps(o, indent=1) + "\n"); [print(a, json.dumps(b)) for a, b in list(o.items())[-5:]]
def funding():
    """what a seller paid (+) or received (-) in funding over the same coin-months, as a share of what he sold, set again each day; its worst day; and whether Kraken Futures lists the coin (contracts tradeable now, with the day they opened; those Kraken removed cannot be seen)"""
    o = json.loads((H / "opposites_jumps.json").read_text()); K = {}
    for q in json.loads(A.get("https://futures.kraken.com/derivatives/api/v3/instruments"))["instruments"]:
        if q["symbol"].startswith("PF_") and q["symbol"].endswith("USD"): K[q["symbol"][3:-3].replace("XBT", "BTC")] = str(q.get("openingDate", ""))[:10]
    assert not set(K) & {"nothing"}; R = []
    def one(f):
        c, m = f.stem.rsplit("_", 1)
        try: b = A.get(V + f"data/futures/um/monthly/fundingRate/{c}USDT/{c}USDT-fundingRate-{m}.zip")
        except RuntimeError: return None
        z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0])); t = pd.to_datetime(x.iloc[:, 0], unit="ms"); r = pd.Series(x.iloc[:, -1].astype(float).to_numpy(), t); d = r.resample("D").sum(); k = K.get(base(c + "USDT")); return [c, m, round(-100 * float(r.sum()), 1), round(-100 * float(d.min()), 1), str(d.idxmin().date()), len(r), k if k and k <= m + "-28" else f"later: {k}" if k else "no"]
    with ThreadPoolExecutor(16) as ex: R = [r for r in ex.map(one, sorted(OH.glob("*.pkl"))) if r]
    R.sort(key=lambda r: -r[2]); o["funding a seller paid, % of what is sold: coin, month, the month, its worst day, when, payments, Kraken's contract"] = R; h = {tuple(r[:2]): r for r in o["inside the day, hours: coin, month, place, month held, set again each day, worst day, worst moment on trades since 00:00, when, worst hour, worst moment on the mark"]}; w = sorted(((r[9], *r[:3]) for r in h.values() if len(r) > 9), reverse=True); o["worst moment on the MARK, by list: how many times the share sold, coin, month, place; share for 3 % at most, %"] = {n: [*q, round(3 / q[0], 2)] for n, a, b in (("places 2 to 60", 2, 60), ("61 to 100", 61, 100), ("101 to 160", 101, 160)) for q in [next(z for z in w if a <= z[3] <= b)]}; s = {tuple(r[:2]) for r in R if r[6][:2] == "20"}; o["of these 65 worst coin-months, on Kraken Futures at the time"] = [len(s), sorted(" ".join(z) for z in s)]; (H / "opposites_jumps.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(R[:14])); [print(a, json.dumps(b)) for a, b in list(o.items())[-2:]]; print("RAVE", K.get("RAVE"), "UNFI", K.get("UNFI"), "HIFI", K.get("HIFI"), "Kraken contracts", len(K))
if __name__ == "__main__": {"funding": funding, "hours": hours, "read": read, "lists": lists, "jumps": jumps, "highs": highs, "spot": spot}[sys.argv[1]]()
