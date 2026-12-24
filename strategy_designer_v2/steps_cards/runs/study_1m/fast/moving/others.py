"""Inside list (a): our coins against the others, by year, bar, age and size; and our 25 by age (RUN.md, rules written before).
  STUDY_CACHE=/root/study_cache /root/venv/bin/python -W ignore moving/others.py first | judge [partial]      -> tables/first_days.json | tables/others[_partial].json
Why this can't leak: a coin's age is counted from its first day to the quarter's first day, its size comes from the quarter before; nothing after 2024-12-31."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "events")]; FIRST = HERE / "tables/first_days.json"
def first():
    import io, zipfile, bot_moving as m, prices as P; from fetch_binance_daily import ls
    names = sorted({c for v in m.lists()["a"].values() for c in v} | set(m.OURS)); assert not {"ICP", "CVX", "QNT", "MANA"} & set(names)
    def one(a):
        c, kind = a; s = c if kind == "futures/um" else c.removeprefix("1000") if c not in ("1000SATS", "1000CAT", "1000CHEEMS") else c
        ks = sorted(k for k in ls(f"data/{kind}/monthly/klines/{s}USDT/1d/") if k.endswith(".zip"))
        if not ks: return None
        z = zipfile.ZipFile(io.BytesIO(P._z(f"https://data.binance.vision/{ks[0]}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); t = pd.to_numeric(d[0], errors="coerce").dropna().iloc[0]; return str(pd.Timestamp(int(t), unit="us" if t > 1e14 else "ms").date())
    A = [(c, k) for c in names for k in ("spot", "futures/um")]; got = dict(zip(A, ThreadPoolExecutor(16).map(one, A))); out = {c: min(d for d in (got[c, "spot"], got[c, "futures/um"]) if d) for c in names}
    FIRST.write_text(json.dumps(out, indent=1) + "\n"); print(len(out), "coins;", json.dumps(out))
def judge(partial):
    import check_judge as C; m, sh = C.m, C.fast.sh; x = C.rows(partial); F = json.loads(FIRST.read_text()); days = pd.date_range(m.A0, "2024-12-31"); blk = np.arange(len(days)) // 30; nb = blk.max() + 1; Ma, Mf = m.member("a"), m.member("fixed"); T = m.lists()["top12"]
    q0 = pd.Series(days.to_period("Q").start_time, days); old = pd.DataFrame({c: (q0 - pd.Timestamp(F[c])).dt.days >= 730 if c in F else False for c in Ma}, days); big = pd.DataFrame(False, days, Ma.columns)
    for q, v in T.items(): big.loc[q:pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), [c for c in v if c in big]] = True
    ours = pd.DataFrame({c: c in m.OURS for c in Ma}, days); at = pd.MultiIndex.from_frame(x[["day", "coin"]])
    def book(M, rows=None):
        """daily result of the book on M; and its money gained and traded, by 30-day block, all added up."""
        s = lambda M: M.stack().reindex(at).fillna(False).to_numpy(bool); now, was = s(M), s(M.shift(1, fill_value=False)); k = np.ones(len(x), bool) if rows is None else rows; now, was = now & k, was & k
        g, t = (x.ret + x.turn * x.e) * now, x.turn * now + x.prev_pos.abs() * (now != was); n = x[now].groupby("day").coin.nunique(); d = ((g - x.prev_pos * x.f * now - t * x.cost).groupby(x.day).sum() / n).reindex(days).fillna(0)
        G = pd.DataFrame({"g": g, "t": t}).groupby(x.day).sum().reindex(days).fillna(0); return d, G, n.reindex(days).fillna(0)
    def show(b):
        d, G, n = b; e = lambda y: round(1e4 * float(y.g.sum() / y.t.sum()), 1) if y.t.sum() else None; return {"sharpe": round(float(sh(d)), 2), "years": {int(y): round(float(sh(v)), 2) for y, v in d.groupby(d.index.year)}, "bps a dollar traded": e(G), "bps by year": {int(y): e(v) for y, v in G.groupby(G.index.year)}, "coins a day": round(float(n.mean()), 1)}
    def less(a, b, on=None):
        """a less b, with the error of 30-day blocks drawn again."""
        on = np.ones(len(days), bool) if on is None else on; r = np.random.default_rng(0); D = np.c_[a[0], b[0]]; H = np.c_[a[1].g, a[1].t, b[1].g, b[1].t]; B = [np.flatnonzero((blk == i) & on) for i in range(nb)]; B = [i for i in B if len(i)]; S = np.array([H[i].sum(0) for i in B])
        z = lambda y: y.mean(0) / y.std(0, ddof=1) * 365 ** .5; e = lambda s: 1e4 * (s[0] / s[1] - s[2] / s[3]); X = []
        for _ in range(2000): p = r.integers(0, len(B), len(B)); X.append((np.subtract(*z(D[np.concatenate([B[i] for i in p])])), e(S[p].sum(0))))
        X = np.array(X); five = lambda v: [round(float(u), 2) for u in np.nanpercentile(v, [5, 95])]; return {"sharpe": round(float(np.subtract(*z(D[on]))), 2), "its error": round(float(np.nanstd(X[:, 0])), 2), "sharpe, 5 to 95": five(X[:, 0]), "bps": round(float(e(S.sum(0))), 1), "bps, 5 to 95": five(X[:, 1])}
    qd = [pd.Timestamp(q) for q in T]; seats = lambda M: int(sum(M.loc[q].sum() for q in qd)); out = {"partial": partial}
    def pair(name, cond, rows=None, base=Ma):
        O, H = base & ours & cond, base & ~ours & cond; bo, bh = book(O, rows), book(H, rows); l = less(bh, bo); u, v = out[name + ": ours"], out[name + ": others"] = show(bo) | {"coin-quarters": seats(O)}, show(bh) | {"coin-quarters": seats(H)}; o, h = u["bps a dollar traded"], v["bps a dollar traded"]
        l["others against ours, part"] = round(h / o, 2) if o > 0 else None; lo, hi = l["bps, 5 to 95"]; few = min(u["coin-quarters"], v["coin-quarters"]) < 20; l["reading"] = "too few" if few else "ours earn nothing" if o <= 0 else ("three quarters or more" if h >= .75 * o else "less than half" if h < .5 * o else "between") + (", uncertain" if lo < 0 < hi else ""); out[name + ": others less ours"] = l; return bo, bh
    yes = pd.DataFrame(True, days, Ma.columns); bo, bh = pair("all", yes)
    for y in (2022, 2023, 2024): out[f"others less ours, {y}"] = less(bh, bo, days.year == y)
    for b in ("1d", "4h") + (() if partial else ("1h",)): pair(f"bar {b}", yes, (x.bar == b).to_numpy())
    for n, c in (("2 years or older", old), ("under 2 years", ~old), ("first 12", big), ("places 13 to 25", ~big), ("old and first 12", old & big)): pair(n, c)
    Mc = m.member("c"); pair("(c) settled", pd.DataFrame(True, days, Mc.columns), base=Mc); b = book(Mc); out["(c) settled: all"] = show(b); out["(c) settled, coins alive by quarter: ours, others"] = {str(q.date()): [int((Mc & ours).loc[q].sum()), int((Mc & ~ours).loc[q].sum())] for q in qd}
    for y in (2022, 2023, 2024): out[f"(c) settled: others less ours, {y}"] = less(book(Mc & ~ours), book(Mc & ours), days.year == y)
    out["(c) settled less (a)"], out["(c) settled less fixed"] = less(b, book(Ma)), less(b, book(Mf))
    out["ANSWER, on the old coins"] = {"three": "youth", "less ": "not being picked", "betwe": "both"}.get(out["2 years or older: others less ours"]["reading"][:5], "cannot say") + (", uncertain" if "uncertain" in out["2 years or older: others less ours"]["reading"] else "")
    was = pd.DataFrame({c: F.get(c, "9") < "2020" for c in Mf}, days); a, b = book(Mf & was), book(Mf & ~was); out["fixed: before 2020"], out["fixed: later"] = show(a) | {"coins": [c for c in m.OURS if F[c] < "2020"]}, show(b) | {"coins": [c for c in m.OURS if F[c] >= "2020"]}; out["fixed: later less before 2020"] = less(b, a)
    (HERE / f"tables/others{'_partial' if partial else ''}.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, "|", json.dumps(v)) for k, v in out.items()]
if __name__ == "__main__": first() if sys.argv[1] == "first" else judge("partial" in sys.argv)
