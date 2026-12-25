"""Stage 2 of LATER_PLAN.md: the links and what may break them.   VENV_PYTHON later_check.py   -> later_check.csv (one line a book), later_check.json"""
import json, glob, pathlib, re, math, csv
import numpy as np, pandas as pd
K = pathlib.Path("/root/chk"); HERE = pathlib.Path(__file__).parent; S = HERE.parents[3]; NEW = pd.Timestamp("2022-01-01"); LAST = pd.Timestamp("2026-08-31"); rng = np.random.default_rng(20261226)
EM = json.loads((S.parents[1] / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]; eng = lambda c: (EM["fee_bps"] + EM["slippage_bps"].get(c, EM["slippage_bps"]["default"])) / 1e4
C = pd.read_csv(K / "spread/by_coin.csv", index_col=0); COST = {(c + "USD", y): float(str(C.at[c, str(y)]).split()[0]) / 1e4 for c in C.index for y in range(2022, 2027) if str(C.at[c, str(y)])[0].isdigit()}
MK = None
def book(d):
    d = d[d.day <= LAST].copy(); d["coin"] = d.coin.str.removesuffix("USD") + "USD"; y = d.day.dt.year.clip(2022, 2026); g = d.ret + d.turn * d.coin.map(eng); c = d.turn * np.array([COST.get(z, .0012) for z in zip(d.coin, y)])
    return pd.DataFrame({"day": d.day, "g": g, "n": g - c, "c": c, "long": (d.prev_pos > 0).astype(float), "short": (d.prev_pos < 0).astype(float), "pos": d.prev_pos}).groupby("day").mean()
sh = lambda v: float(v.mean() / v.std() * 365 ** .5) if len(v) >= 250 and v.std() > 0 else np.nan
tn = lambda v: float(v.mean() / v.std() * len(v) ** .5) if v.std() > 0 and (v != 0).sum() >= 30 else np.nan
def grid(x, kind, pool=True):
    e = x.r - x.groupby("coin").r.transform("mean"); k = x.f.notna() & (x.f != 0); x, e = x[k], e[k].to_numpy(); f = x.f.to_numpy(float); day = x.day.to_numpy()
    if len(x) == 0 or pd.Series(day).nunique() < 30: return np.nan
    if kind == "slope": u = f - f.mean(); b = (u * e).sum() / (u * u).sum() if (u * u).sum() > 1e-9 else np.nan; s = u * (e - e.mean() - b * u); D = (u * u).sum()
    else: w = np.abs(f) if kind == "sized" else np.ones(len(f)); z = e * np.sign(f); b = (w * z).sum() / w.sum(); s = w * (z - b); D = w.sum()
    s = pd.Series(s).groupby(day if pool else np.arange(len(s))).sum(); return float(b / (math.sqrt((s ** 2).sum() * len(s) / (len(s) - 1)) / D)) if (s ** 2).sum() > 0 else np.nan
def beta_out(v, m):
    v, m = v.align(m, join="inner"); b = v.cov(m) / m.var() if len(v) > 249 and v.std() > 0 else np.nan; return v - b * m
fam = lambda i: re.split(r"[._]", i)[0]
# market: the plain average of the 25 coins, from the drawn book with most coin-days is not needed: prices' own daily moves
def market():
    import sys; sys.path.insert(0, str(S / "common")); import coins; X = []
    for c in coins.common_record_coins():
        q = pd.read_csv(S.parents[1] / f"trading-bot/local_data/kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); t = pd.to_datetime(q.timestamp).dt.tz_localize(None).dt.floor("D"); X.append(pd.Series(q.close.to_numpy(float), index=t).loc[lambda s: ~s.index.duplicated()].pct_change(fill_method=None).iloc[90:].rename(c))
    return pd.concat(X, axis=1).mean(axis=1)[:LAST]
def main():
    MK = market(); P = {"days": [], "bets": []}; R, L, G = [], {}, {}; grp = pd.read_csv(K / "groups.csv").set_index("key").group; seen = set()
    def add(who, key, i, bar, days, N, x, kd, extra):
        b = book(days); a, z = b[b.index < NEW], b[b.index >= NEW]; cd = pd.Series(x.day).nunique() if x is not None and len(x) else 0
        cd = x[x.f.notna() & (x.f != 0)].day.nunique() if cd else 0
        r = dict(who=who, key=key, family=fam(i), bar=bar, casedays=cd, dpast=len(a), dlater=len(z), **{k: tn(N[k]) if N is not None and len(N) else np.nan for k in ("A", "B", "avg", "slp")}, kind=kd, own=grid(x, kd) if cd else np.nan, past=sh(a.n), past_gross=sh(a.g), later=sh(z.n), later_gross=sh(z.g), past_cost=a.c.mean(), past_long=a.long.mean(), past_net_long=(a.long - a.short).mean(), past_pos=a.pos.mean(), past_alpha=sh(beta_out(a.n, MK)), later_alpha=sh(beta_out(z.n, MK)), later_mkt=float(z.n.corr(MK.reindex(z.index))), idle=float((z.g == 0).mean()), **extra)
        for y in range(2022, 2027): v = z.n[z.index.year == y]; r[f"y{y}"] = v.mean() / v.std() * 365 ** .5 if len(v) > 100 and v.std() > 0 else np.nan
        for y in (2022, 2023, 2024): r[f"past{y}"] = sh(b.n[b.index.year <= y]); r[f"after{y}"] = sh(b.n[b.index.year > y])
        r["usable"] = cd >= 30 and len(a) >= 250 and len(z) >= 250; R.append(r); L[key] = z.n; G[key] = beta_out(z.n, MK)
    for r in csv.DictReader((K / "later/draw.csv").open()):
        n = f"{int(r['n']):03d}"; m = K / "later/made"; d = pd.read_csv(m / f"{n}.days.csv.gz", parse_dates=["day"]); N = pd.read_csv(m / f"{n}.bets.csv.gz", index_col=0); x = pd.read_csv(m / f"{n}.cases.csv.gz"); e = json.loads((m / f"{n}.json").read_text()); f = K / f"cache/d_{n}.pkl"
        import sys; from later_build import kind, hz
        pl = (S / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md").read_text(); kd = kind(pl)
        if f.exists():
            o = pd.read_pickle(f); j = d.merge(o["own"], on=["day", "coin"], how="outer", suffixes=("", "_o")); P["days"].append((n, len(d), len(o["own"]), *[float((j[c] - j[c + "_o"]).abs().max()) for c in ("ret", "prev_pos", "turn")], int(j.ret.isna().sum() + j.ret_o.isna().sum()))); P["bets"].append((n, *[round(abs(tn(N[k]) - tn(o["nogrid"][k])), 4) for k in ("A", "B", "avg", "slp")]))
        st = (e["early"].get("main_measure") or {}).get("statistic"); t = None
        if isinstance(st, dict): t = st.get("value", next((v for v in st.values() if isinstance(v, (int, float))), None))
        add("drawn", "d" + n, r["id"], r["bar"], d, N, x, kd, {"early": e["early"].get("status"), "prog_t": t, "all_years": e["all years"]["step5"]["status"]})
    for f in sorted(glob.glob(str(K / "cache/r_*.pkl"))):
        o = pd.read_pickle(f); q = grp.get(o["key"])
        if q is not None and q == q:
            if (q, o["h"]) in seen: continue
            seen.add((q, o["h"]))
        add("recorded", o["key"], o["key"].split("__", 1)[1], o["bar"], o["full"] if o["full"] is not None else o["own"], o["nogrid"], o["cases"], o["kind"], {})
    R = pd.DataFrame(R); R["w"] = np.where(R.who == "drawn", 1705 / (R.usable & (R.who == "drawn")).sum(), 1.); R.to_csv(HERE / "later_check.csv", index=False, float_format="%.5g"); pd.to_pickle((R, pd.DataFrame(L), pd.DataFrame(G), P), K / "read.pkl")
    p = pd.DataFrame(P["days"], columns=["n", "theirs", "mine", "gap ret", "gap pos", "gap turn", "only one"]); print(p.drop(columns="n").agg(["max", "sum"]).to_string()); print("bets, largest gap of t:", np.array([q[1:] for q in P["bets"]]).max(0))
    print(R.groupby("who").agg(books=("key", "size"), usable=("usable", "sum")), R[~R.usable].groupby("who")[["casedays", "dpast", "dlater"]].min())
if __name__ == "__main__": main()
