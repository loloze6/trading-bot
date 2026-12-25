"""Part 1 of RUN.md: a coin sold for a fixed share of the account, the quantity held a month or set again each day.   VENV_PYTHON -W ignore opposites/one_coin.py test | days | hours   -> opposites/tables/one_coin.json, worst.csv
Why this can't leak: the list and the share of a month use the 90 days before it; a reset happens at or after the close it reads; nothing after 2026-08-31 is on disk (asserted in held.tables)."""
import io, json, sys, urllib.request, zipfile; from pathlib import Path; import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; FA = H.parent; sys.path[:0] = [str(FA / "later/held"), str(FA / "failed_rise")]; import held as h
NOT = set(__import__("ast").literal_eval("'''" + (FA / "failed_rise/look.py").read_text().split('NOT = set("""')[1].split('"""')[0] + "'''").split()) | h.NOT - {"CAT"}; D1 = pd.Timedelta("1D"); O = Path("/root/opposites"); END = pd.Timestamp("2026-08-31")
SPLIT = {"spot": {"COCOSUSDT": ("2021-01-23", 1000.), "DREPUSDT": ("2021-04-02", 100.), "BTCSTUSDT": ("2021-03-19", .1), "SUNUSDT": ("2021-06-18", .001)}, "perp": {"BNXUSDT": ("2023-02-22", .01)}}      # one coin exchanged for another number of coins: trading stopped 4 days (BNX 21) and started again at exactly that price (BNX x 0.0165)
def tables():
    """held.tables with the prices before an exchange of tokens put in the new coin: nobody gained or lost by it."""
    PC, PV, SC, SV, F = h.tables(); PC, SC = PC.copy(), SC.copy()
    for C, k in ((PC, "perp"), (SC, "spot")):
        for c, (d, x) in SPLIT[k].items(): C.loc[:pd.Timestamp(d) - D1, c] *= x
    return PC, PV, SC, SV, F
LISTS = {"places 1 to 60": (0, 60), "places 1 to 100": (0, 100), "places 1 to 200": (0, 200), "places 101 to 160": (100, 160)}
S = pd.read_csv(FA / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(str(v).split("±")[0]) if isinstance(v, str) else np.nan).bfill(axis=1)
def rate(p, k, d): b = h.base(p); return S.at[b, str(max(d.year, 2022))] * 1e-4 if b in S.index and pd.notna(S.at[b, str(max(d.year, 2022))]) else h.rate(p, k, d)
def ways(x):
    """x: prices, the first is the one sold at. Gain of a short of 1, both ways, and the daily way's trades (closing in included, first entry too)."""
    x = np.asarray(x, float); r = x[1:] / x[:-1] - 1; return 1 - x[-1] / x[0], -r.sum(), np.abs(r).sum()
def months(C, V, lo, hi, a, z, least=15, half=True):
    C = C[[p for p in C if h.base(p) not in NOT]]; V = V[C.columns]; born = C.apply(pd.Series.first_valid_index); full = C.ffill(); R = []
    for s in pd.date_range(a, z, freq="MS"):
        d = s - D1; e = min(s + pd.offsets.MonthEnd(0), END); w = V[d - 89 * D1:d].sum(); ok = [p for p in C if pd.notna(born[p]) and born[p] <= d - 89 * D1 and pd.notna(C.at[d, p])]; rank = w[ok].sort_values(ascending=False, kind="stable").index; L = [(k, p) for k, p in enumerate(rank) if lo <= k < hi and p != "BTCUSDT"]
        if len(L) < max(least, (hi - lo) * .5 if hi > 60 and half else least): continue
        X = full.loc[d:e, [p for _, p in L]].to_numpy(float); r = X[1:] / X[:-1] - 1
        for j, (k, p) in enumerate(L): m, g, t = ways(X[:, j]); ln = np.log(X[:, j]); R.append((s, p, k, 1 / len(L), X[-1, j] / X[0, j] - 1, m, g, t, rate(p, k, s), float(r[:, j].max()), abs(ln[-1] - ln[0]) / max(np.abs(np.diff(ln)).sum(), 1e-9), len(r)))
    return pd.DataFrame(R, columns=["month", "coin", "place", "s", "move", "month_way", "day_way", "turn", "rate", "worst_day", "steady", "days"])
def stretch(g):
    """The most one coin takes over any run of months it stays in the list (peak to trough of its sums), points at its s."""
    v = -(g.sort_values("month").s * g.sort_values("month").day_way).to_numpy(); best = cur = 0.
    for x in v: cur = max(cur + x, 0.); best = max(best, cur)
    return best
def lists():
    PC, PV, SC, SV, _ = tables(); D = {n: months(PC, PV, lo, hi, "2020-01-01", "2026-08-01") for n, (lo, hi) in LISTS.items()}; D["spot, places 1 to 60, 2018-21"] = months(SC, SV, 0, 60, "2018-01-01", "2021-12-01", 8); return D, PC, SC
def table(D):
    out = {}
    for n, d in D.items():
        for per, z in (("2022 to 2026-08", d[d.month >= "2022"]), ("2020-21" if "spot" not in n else "2018 to 2021", d[d.month < "2022"])):
            if not len(z): continue
            yrs = z.month.nunique() / 12; pt = lambda v: round(100 * float(v.sum()) / yrs, 1); fee = z.s * z.turn * z.rate; bins = pd.cut(z.move, [-1.01, -.5, -.2, 0, .5, 1, 1e9], labels=["fell over 50 %", "fell 20 to 50 %", "fell under 20 %", "rose under 50 %", "rose 50 to 100 %", "at least doubled"]); f = z[z.move < -.2]; q = pd.qcut(f.steady, 3, labels=["jagged falls", "middle", "steady falls"]) if len(f) > 9 else None
            w = lambda c, k=3: [f"{h.base(p)} {str(m)[:7]} {100 * v:.1f}" for p, m, v in z.assign(v=-z.s * z[c]).nlargest(k, "v")[["coin", "month", "v"]].itertuples(index=False)]
            st = z.groupby("coin").apply(stretch); dw = z.assign(v=z.s * z.worst_day).nlargest(3, "v"); row = lambda k: {"coin-months": int(len(k)), "month way": pt(k.s * k.month_way), "day way": pt(k.s * k.day_way), "fees of the day way": pt(k.s * k.turn * k.rate)}
            out[f"{n}, {per}"] = {"months": int(z.month.nunique()), "coins a month": [int(z.groupby("month").size().min()), int(z.groupby("month").size().median())], "points a year, all": row(z), "by the coin's month": {b: row(z[bins == b]) for b in bins.cat.categories}, "falls over 20 %, by how steady": {b: row(f[q == b]) for b in q.cat.categories} if q is not None else None, "half the sum of squared daily moves is what a round trip costs; mean cost of the day way in months that ended within 5 % of the start, % of the short": round(100 * float(-z[z.move.abs() < .05].day_way.mean()), 1), "by year: month way, day way, fees": {int(y): [round(100 * float((g.s * g[c]).sum()) / (g.month.nunique() / 12), 1) for c in ("month_way", "day_way")] + [round(100 * float((g.s * g.turn * g.rate).sum()) / (g.month.nunique() / 12), 1)] for y, g in z.groupby(z.month.dt.year)}, "worst coin-months, points: month way": w("month_way"), "day way": w("day_way"), "worst single day, day way": [f"{h.base(p)} {str(m)[:7]} {100 * v:.1f}" for p, m, v in dw[["coin", "month", "v"]].itertuples(index=False)], "worst over any stretch, day way": [f"{h.base(p)} {100 * v:.1f}" for p, v in st.nlargest(3).items()], "coin-months over 3 points: month way, day way": [int((-z.s * z[c] > .03).sum()) for c in ("month_way", "day_way")]}
    return out
def test():
    m, d, t = ways([1, 2, 4]); assert (m, d, t) == (-3, -2, 2); x = np.exp(np.linspace(0, np.log(.5), 1000)); m, d, _ = ways(x); assert abs(m - .5) < 1e-9 and abs(d - np.log(2)) < 1e-3; m, d, _ = ways([1, 1.1, 1]); assert abs(m) < 1e-12 and abs(d - (-.1 + .1 / 1.1)) < 1e-12
    ix = pd.date_range("2020-01-01", "2020-08-31"); C = pd.DataFrame(100., ix, ["BTCUSDT", "AUSDT", "BUSDT"]); C.loc["2020-06-15":, "AUSDT"] = 200; C.loc["2020-06-20":, "BUSDT"] = np.nan; z = months(C, C * 0 + 1, 0, 60, "2020-06-01", "2020-07-01", 2); a = z[z.coin == "AUSDT"].iloc[0]; assert (a.s, a.month_way, a.day_way, a.days) == (.5, -1, -1, 30); assert set(z[z.month == "2020-07-01"].coin) <= {"AUSDT"}; assert "NVDA" in NOT and "CAT" in NOT and "SOL" not in NOT; print("tests: a double, a halving in small steps, a round trip, a dead coin leaves the list: ok")
def hour_file(p, s, kind):
    f = O / "h" / f"{kind}_{p}_{str(s)[:7]}.csv"; f.parent.mkdir(exist_ok=True)
    if not f.exists():
        u = f"https://data.binance.vision/data/{'futures/um' if kind == 'perp' else 'spot'}/monthly/klines/{p}/1h/{p}-1h-{str(s)[:7]}.zip"; b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read(); z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).iloc[:, :5]; d.to_csv(f, index=False, header=["t", "o", "h", "l", "c"])
    d = pd.read_csv(f); u = 1000 if d.t.iloc[0] > 1e14 else 1; d.index = pd.to_datetime(d.t // u, unit="ms"); return d[~d.index.duplicated()].sort_index()
def hourly(p, s, share, kind, close0):
    """Both ways through the month's hours. Day way: brought back to `share` at the open of 01:00 each day (one hour after the close)."""
    x = hour_file(p, s, kind); q0 = share / close0; out = {"month way, end": 100 * q0 * (x.c.iloc[-1] - close0), "month way, worst hour": 100 * q0 * (x.h.max() - close0)}; lost = 0.; ref = close0; worst = (0., None); tot = 0.; t0 = x.index[0]
    for t, o, hi, c in zip(x.index, x.o, x.h, x.c):
        if t.hour == 1 or (t.hour > 1 and t.normalize() != t0.normalize()): lost += share * (o / ref - 1); ref = o; t0 = t
        now = share * (hi / ref - 1); worst = max(worst, (now, str(t)[:13])); tot = max(tot, lost + now)
    return out | {"day way one hour late, end": 100 * (lost + share * (x.c.iloc[-1] / ref - 1)), "day way, worst moment of the month": 100 * tot, "day way, worst single day at its worst hour": 100 * worst[0], "when": worst[1]}
if __name__ == "__main__":
    test()
    if sys.argv[1] in ("days", "hours"):
        D, PC, SC = lists()
        if sys.argv[1] == "days": out = table(D); (H / "tables/one_coin.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
        else:
            A = pd.concat([d.assign(list=n) for n, d in D.items()]); A["per60"] = 1 / 60; pick = {}
            for c in ("month_way", "day_way"):
                z = A.assign(k=["spot" if "spot" in n else "perp" for n in A.list]).sort_values(c).drop_duplicates(["coin", "month", "k"]).head(20); [pick.setdefault((p, m, k), set()).add(c) for p, m, k in z[["coin", "month", "k"]].itertuples(index=False)]
            rows = []
            for (p, m, k), why in pick.items():
                d = A[(A.coin == p) & (A.month == m) & (A.list.str.contains("spot") == (k == "spot"))].iloc[0]; c0 = float((SC if k == "spot" else PC).at[m - D1, p])
                try: x = hourly(p, m, 1 / 60, k, c0)
                except Exception as e: x = {"when": f"no hours: {type(e).__name__} {str(e)[:60]}"}
                rows.append({"coin": h.base(p), "month": str(m)[:7], "market": k, "place": int(d.place) + 1, "among the worst": " and ".join(sorted(w.split("_")[0] for w in why)), "move x": round(1 + d.move, 2), "month way": -100 * d.month_way / 60, "day way at closes": -100 * d.day_way / 60, "fees": 100 * d.turn * d.rate / 60, **x})
            T = pd.DataFrame(rows).sort_values("month way", ascending=False).round(2); T.to_csv(H / "tables/worst.csv", index=False); print(T.to_string(index=False))
