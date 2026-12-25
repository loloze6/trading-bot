"""Fall months: who earns when the market falls. The rules are in RUN.md, written before.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore fall_months/who.py days | read   -> tables/
The stretch December 2021 to January 2022 is cut at the end of 2021 in look 3 (nothing of 2022 enters the choice); whole in look 2.
Why this can't leak: finished days to 2026-08-31; the group is chosen on days to 2021-12-31."""
import sys; what = sys.argv[1]; sys.argv = ["whole.py", "x"]
from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "pull")); import whole as w
import json, numpy as np, pandas as pd; T = H / "tables"; O = w.O; V = w.V.parent
B = pd.read_csv(O / "by_coin.csv", index_col=0)[[str(y) for y in range(2022, 2027)]].map(lambda s: float(str(s).split("±")[0]) if str(s) != "nan" else np.nan); B = B.fillna(B.max()); B.columns = range(2022, 2027)
def net(d):
    """after our costs: the engine's cost put back, the coin's own of the year taken, 2.37 bps a day on longs"""
    c = d.coin.str.removesuffix("USD").replace({"1000SHIB": "SHIB"}); y = d.day.dt.year.clip(lower=2022); L = B.stack(); L = pd.Series(L.reindex(pd.MultiIndex.from_arrays([c, y])).to_numpy(), index=d.index); L = L.fillna(y.map(B.max())); return d.ret + d.turn * (c.map({x: w.bt.engine_cost(x) for x in c.unique()}) - L * 1e-4) - d.prev_pos.clip(lower=0) * .000237
M = pd.read_csv(H.parent / "falling/pool/tables/months.csv", index_col=0, parse_dates=True)["2018":]; f = M.move < -.10; ST = (f != f.shift()).cumsum()[f]; ST = {m: i for m, i in zip(ST.index, pd.factorize(ST)[0])}
wt = lambda v: {b["key"]: b["weight"] for b in json.loads((V / v / "portfolio.json").read_text())["books"]}; W8, W28 = wt("v8"), wt("v28")
mon = lambda ix: ix.to_period("M").to_timestamp(); st = lambda ix: pd.Series([ST.get(m, -1) for m in mon(ix)], index=ix); name = lambda i: [m.strftime("%Y-%m") for m, j in ST.items() if j == i][0]
short = lambda k: k.split("__")[-1].split("_")[0] + " " + k.rsplit("_", 1)[0].split(".")[-1].split("_", 1)[-1] + " " + k[-2:]
def days():
    A = {}; P = {}; Q = []
    for i, (k, r) in enumerate((k, r) for k, r in w.jr.ROWS.items() if w.up.has_common_record(r)):
        d = w.bt.book_days(w.up.record_dir(r), w.cn.common_record_coins()).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; m = w.missing(k); d = d if m is None else pd.concat([d, m]); d = d[~d.index.duplicated()].reset_index(); d = d[(d.day >= "2018") & d.coin.isin(w.CO) & d.ret.notna()]; assert d.day.max() <= pd.Timestamp("2026-08-31"); d["net"] = net(d); g = d.groupby("day"); A[k] = g.net.mean(); P[k] = g.prev_pos.mean()
        if k in W8: Q.append(d[["day", "coin", "net"]].assign(x=d.net * W8[k]))
    pd.to_pickle({"net": pd.DataFrame(A), "pos": pd.DataFrame(P)}, O / "fall_days.pkl"); q = pd.concat(Q); n = q.groupby("day").coin.nunique(); (q.groupby("day").x.sum() / n).to_pickle(O / "fall_v8.pkl"); print(len(A), "records", pd.DataFrame(A).shape)
def lead(g, z):
    """points of the sum by stretch"""
    s = st(g.index); x = g[s >= 0].groupby(s[s >= 0]).sum() * 100; return x
sm = lambda x: {"stretches": len(x), "above 0": int((x > 0).sum()), "mean, points a stretch": round(float(x.mean()), 2), "error": round(float(x.std() / len(x) ** .5), 2)}
def read():
    out = {}; D = pd.read_pickle(O / "t3_days.pkl"); D = D[D.day >= "2018"].reset_index(drop=True); D["net"] = net(D); N = D.groupby("day").coin.nunique(); D["v8"] = D.net * D.book.map(W8).fillna(0) / D.day.map(N); D["v28"] = D.net * D.book.map(W28).fillna(0) / D.day.map(N)
    p = D.groupby("day")[["v8", "v28"]].sum(); ck = pd.read_csv(H.parent / "pull/tables/test3_daily.csv.gz", index_col=0, parse_dates=True); out["check: link with test 3's own daily gains"] = {c: round(float(p[c].corr(ck[c])), 4) for c in p}
    # 1
    s = .01 / p["2022":].std(); x = D[D.day.dt.year == 2022]; g = pd.DataFrame({c: x[c] * s[c] * 100 for c in p}); x = x.assign(a=g.v8, b=g.v28, gap=g.v28 - g.v8, side=np.where(x.prev_pos > 0, "long", np.where(x.prev_pos < 0, "short", "none at the open")), who=[("both" if k in W8 and k in W28 else "v28 alone" if k in W28 else "v8 alone") for k in x.book])
    G = x.gap.sum(); half = lambda q: int((q.sort_values(ascending=False).cumsum() < G / 2).sum() + 1); bs = x.groupby(["book", "who"])[["a", "b", "gap"]].sum().reset_index(); bs["bar"] = bs.book.str[-2:]; bs["name"] = bs.book.map(short)
    e28 = (p.v28 * s.v28 - p.v8 * s.v8)["2022"]; out["1"] = {"2022, points at 1 % a day of swing: v8, v28, gap": [round(float(v), 1) for v in (x.a.sum(), x.b.sum(), G)], "error of the gap": round(float(e28.std() * len(e28) ** .5 * 100), 1), "strategies": len(bs), "with a gap above 0": int((bs.gap > 0).sum()), "make half": half(bs.set_index("book").gap), "coins make half": half(x.groupby("coin").gap.sum()), "coins with a gap above 0": int((x.groupby("coin").gap.sum() > 0).sum())}
    for c in ("who", "side"): out["1"]["by " + c] = {k: [round(float(v), 1) for v in q] for k, q in x.groupby(c)[["a", "b", "gap"]].sum().T.items()}
    out["1"]["by bar"] = {k: [round(float(v), 1) for v in q] for k, q in bs.groupby("bar")[["a", "b", "gap"]].sum().T.items()}; out["1"]["by month"] = {m.strftime("%Y-%m") + (" falling" if m in ST else ""): round(float(v), 1) for m, v in x.groupby(mon(pd.DatetimeIndex(x.day))).gap.sum().items()}
    bs.sort_values("gap", ascending=False).drop(columns="book").round(2).to_csv(T / "gap_2022.csv", index=False); print(bs.sort_values("gap", ascending=False)[["name", "who", "a", "b", "gap"]].round(1).to_string()); print(x.groupby("coin").gap.sum().sort_values(ascending=False).round(1).to_dict())
    # 2
    z = p / p.std() * .01; g = z.v28 - z.v8; a = lead(g, 0); a.index = [name(i) for i in a.index]; tab = pd.DataFrame({"v8": lead(z.v8, 0).to_numpy(), "v28": lead(z.v28, 0).to_numpy(), "gap": a.to_numpy()}, index=a.index).round(2); tab.to_csv(T / "stretches.csv"); print(tab.to_string()); no = ~a.index.str.startswith("2022") & (a.index != "2021-12")
    o = (g[(st(g.index) < 0)] * 100); om = o.groupby(mon(o.index)).sum(); out["2"] = {"all": sm(a), "without 2022": sm(a[no]), "2018-21": sm(a[a.index < "2021-12"]), "from 2022": sm(a[a.index >= "2022"]), "2023-26": sm(a[a.index >= "2023"]), "v28 itself in them": sm(tab.v28), "v8 itself in them": sm(tab.v8), "other months, a month": sm(om), "other months without 2022": sm(om[om.index.year != 2022])}
    # 3
    q = pd.read_pickle(O / "fall_days.pkl"); R, P = q["net"], q["pos"]; mk = pd.concat([pd.read_csv(w.cn.DATA / f"kraken_{c}_1d.csv", usecols=["timestamp", "close"], index_col=0).close.rename(c) for c in w.CO], axis=1); mk.index = pd.to_datetime(mk.index, format="ISO8601", utc=True).tz_localize(None).normalize(); mk = mk[~mk.index.duplicated()].sort_index().asfreq("D").pct_change(fill_method=None).mean(axis=1).reindex(R.index)
    E, L = R[:"2021"], R["2022":]; ok = [k for k in R if E[k].count() > 365 and (E[k] != 0).sum() > 60 and (L[k] != 0).sum() > 60]; fam = pd.factorize([k.split("__")[-1].split("_")[0].split(".")[0] + k.split("__")[0] for k in ok])[0]; rng = np.random.default_rng(1); out["3"] = {"records": len(R.columns), "read (60 days held in both halves)": len(ok), "families": int(fam.max() + 1)}
    def parts(X, m, out_):
        X = X[ok].copy()
        if out_: X = X.sub(pd.DataFrame(np.outer(m, X.apply(lambda c: c.cov(m) / m[c.notna()].var())), X.index, X.columns))
        X = X / X.std(); s_ = st(X.index); return X[s_ >= 0].groupby(s_[s_ >= 0]), X[s_ < 0]
    rk = lambda a_, b_: float(pd.Series(a_).corr(pd.Series(b_), method="spearman"))
    for nm, mo in (("as it is", False), ("market out", True)):
        (ge, oe), (gl, ol) = parts(E, mk[:"2021"], mo), parts(L, mk["2022":], mo); se, ne, sl, nl = ge.sum(min_count=1), ge.count(), gl.sum(min_count=1), gl.count(); fe, fl = se.sum() / ne.sum(), sl.sum() / nl.sum(); r = rk(fe, fl); dr = []; F = [np.where(fam == i)[0] for i in range(fam.max() + 1)]; a_, an, b_, bn = (np.nan_to_num(u.to_numpy()) for u in (se, ne, sl, nl))
        def draw(fams, sts):
            i = rng.integers(0, len(a_), len(a_)) if sts else np.arange(len(a_)); j = rng.integers(0, len(b_), len(b_)) if sts else np.arange(len(b_)); c = np.concatenate([F[u] for u in rng.integers(0, len(F), len(F))]) if fams else np.arange(len(ok)); u = a_[i].sum(0) / np.maximum(an[i].sum(0), 1); v = b_[j].sum(0) / np.maximum(bn[j].sum(0), 1); return rk(u[c], v[c])
        er = float(np.std([draw(1, 1) for _ in range(2000)])); od = lambda s_, n_: rk(s_.iloc[::2].sum() / n_.iloc[::2].sum(), s_.iloc[1::2].sum() / n_.iloc[1::2].sum()); h = [od(se, ne), od(sl, nl)]; rel = [2 * u / (1 + u) if u > 0 else 0 for u in h]
        o_ = {"link": round(r, 3), "error (stretches and families)": round(er, 3), "error, families alone": round(float(np.std([draw(1, 0) for _ in range(500)])), 3), "odd stretches against even: to 2021, from 2022": [round(u, 2) for u in h], "largest link that could be seen": round((rel[0] * rel[1]) ** .5, 2), "stretches": [len(se), len(sl)], "link of the other months": round(rk(oe.mean(), ol.mean()), 3), "link, falls early with OTHER months late": round(rk(fe, ol.mean()), 3), "link, falls with others, same period: early, late": [round(rk(fe, oe.mean()), 2), round(rk(fl, ol.mean()), 2)]}
        side = np.sign(P[ok]["2018":"2021"].mean()); o_["link inside a side"] = {n_: [int((side == v).sum()), round(rk(fe[side == v], fl[side == v]), 3)] for n_, v in (("long", 1), ("short", -1))}; out["3"][nm] = o_
        if mo:
            u = se / ne; t = u.mean() / (u.std() / u.count() ** .5); gr = [k for k in ok if t[k] >= 2 and oe[k].mean() >= 0]; pas = [k for k in ok if t[k] >= 2]; r2 = lambda X, ks: X[ks].mean(axis=1)
            def rd(ks):
                y = L[ks] / E[ks].std(); y = y.mean(axis=1); y = y / y.std() * .01; s_ = st(y.index); v = y[s_ >= 0].groupby(s_[s_ >= 0]).sum() * 100; oth = y[s_ < 0]; m_ = y - mk["2022":] * (y.cov(mk["2022":]) / mk["2022":].var()); vm = m_[s_ >= 0].groupby(s_[s_ >= 0]).sum() * 100; ot = m_[s_ < 0]; mo_ = lambda q_: sm(q_.groupby(mon(q_.index)).sum() * 100); return {"falls from 2022": sm(v), "falls, market out": sm(vm), "other months": mo_(oth), "other months, market out": mo_(ot), "by year, points": {int(a1): round(float(b1), 1) for a1, b1 in (y.groupby(y.index.year).sum() * 100).items()}}
            out["3"]["group"] = {"above 0 by 2 errors in the falls to 2021": len(pas), "and not under 0 in the others: the group": len(gr), "expected by luck of all read (t of 2 or more)": round(len(ok) * .035, 1), "names": [short(k) for k in gr], "in v8": sum(k in W8 for k in gr), "in v28": sum(k in W28 for k in gr), "sides": pd.Series(side[gr]).value_counts().to_dict(), "families": len({fam[ok.index(k)] for k in gr}), "the group": rd(gr) if len(gr) else None, "all read": rd(ok)}
            if len(gr) >= 3:
                y = (L[gr] / E[gr].std()).mean(axis=1); b8 = pd.read_pickle(O / "fall_v8.pkl")["2022":].reindex(y.index).fillna(0); y = y.fillna(0) / y.std(); a8 = b8 / b8.std(); mix = .75 * a8 + .25 * y; mix = mix / mix.std(); dd = (mix - a8); e = lambda v: f"{v.sum():+.1f} ({v.std() * len(v) ** .5:.1f})"; out["4"] = {"link of the group with v8": round(float(y.corr(a8)), 2), "Sharpe v8, mix": [round(w.sh(a8), 2), round(w.sh(mix), 2)], "points a year at 1 % a day of swing: v8": {int(k_): round(float(v.sum()), 1) for k_, v in a8.groupby(a8.index.year)}, "mix less v8 (error)": {int(k_): e(v) for k_, v in dd.groupby(dd.index.year)}, "all": e(dd)}
    (T / "who.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); print(json.dumps(out, indent=1, default=str))
if __name__ == "__main__": {"days": days, "read": read}[what]()
