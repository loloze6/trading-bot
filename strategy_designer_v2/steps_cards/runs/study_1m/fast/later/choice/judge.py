"""Ours, alike, by rule: the gap cut in three (RUN.md, rules written before).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/choice/judge.py [try] [norest] [25]   -> later/choice/tables/judge.json
Why this can't leak: finished coin-days of the engine; groups made at each quarter's first day from the quarter before (match.py); weights decided on the windows before; no day after 2026-08-31 (asserted)."""
import gzip, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H.parent / "held"), str(H.parent / "more"), str(H), str(FA), str(FA.parent)]
import run_2025 as R25, replay_days as rd, match as MT, held as HE
trial, norest = "try" in sys.argv, "norest" in sys.argv; m, jr = R25.m, rd.jr; Z = pd.Timestamp("2026-08-31"); MA = json.loads((H / "tables/match.json").read_text()); PLACE = MA["table"]; only25 = "25" in sys.argv; QQ = [q for q in MA["match"] if not only25 or q >= "2025"]; out = {}
W = json.loads((m.B.RS / "04_backtest/windows/research_2016.json").read_text()); held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); R = []; gone = []
for per, old, lo, hi in (("22", "/root/moving", 18, 26), ("25", "/root/more", 27, 31))[only25:]:
    bar = {j["k"]: j["bar"] for j in json.loads(Path(old, "jobs.json").read_text())}; C = Path("/root/choice") / per
    for s in range(lo, hi + 1):
        t = W[s]["test"]
        for k, w in jr.weights(held[str(s)], None, "erc", frozenset(range(1, s + 1)), alls).items():
            if bar[k] != "1d": continue
            for folder in [Path(old, "days"), C / "days_match"] + ([] if norest or per == "25" else [C / "days_rest"]):
                f = folder / f"{m.name(k)}.csv.gz"
                if not f.exists(): gone.append((per, folder.name, k)); continue
                d = pd.read_csv(f, parse_dates=["day"]); d = d[(d.window == f"w{s + 1}") & d.day.between(t["start"], t["end"])].fillna(0); R.append(pd.DataFrame({"sk": f"{s}|{k}", "day": d.day, "coin": d.coin.str.removesuffix("USD"), "ret": d.ret * w, "p": d.prev_pos * w, "t": d.turn * w}))
print("files missing", len(gone), sorted({g[:2] for g in gone})); assert trial or not gone; x = pd.concat(R, ignore_index=True); assert not x.duplicated(["sk", "day", "coin"]).any() and x.day.max() <= Z; e = {c: rd.bt.engine_cost(c) for c in x.coin.unique()}; x["g"] = x.ret + x.t * x.coin.map(e); x = x.groupby(["day", "coin"], as_index=False)[["g", "p", "t"]].sum(); x["q"] = x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d")
F = HE.tables()[4]; F.columns = [c[:-4] for c in F]; f = F.stack().reindex(pd.MultiIndex.from_frame(x[["day", "coin"]])).to_numpy(); print("coin-days without a funding rate, of 100:", round(100 * np.isnan(f).mean(), 2)); x["f"] = x.p * np.where(np.isnan(f), np.where(x.p > 0, .000237, 0), f)
def scale(k, y): return (9.5 if k < 12 else 15 if k < 25 else 20 if k < 60 else 25) * {2022: 1.6, 2023: 1.4}.get(y, 1.) * .82e-4
S = pd.read_csv(FA / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(str(v).split(" ")[0]) if pd.notna(v) else np.nan).bfill(axis=1); S.index = ["1000PEPE" if c == "PEPE" else c for c in S.index]
last = {c: pd.Timestamp(d) for c, d in (json.loads(Path("/root/choice/25/last_day.json").read_text())).items()}; l22 = {c: pd.Timestamp(d) for c, d in json.loads(Path("/root/choice/22/last_day.json").read_text()).items()} if Path("/root/choice/22/last_day.json").exists() else {}
x = x[x.q.isin(QQ)]; x["pl"] = [PLACE[q].get(c, [0, -1])[1] for q, c in zip(x.q, x.coin)]; x = x[x.pl >= 0]; x = x[[d <= (l22 if d.year < 2025 else last).get(c, Z) for d, c in zip(x.day, x.coin)]]; x["c"] = x.t * [scale(k, d.year) for k, d in zip(x.pl, x.day)]; x["own c"] = x.t * [S.at[c, str(d.year)] * .82e-4 if c in S.index else np.nan for c, d in zip(x.coin, x.day)]; x["net"] = x.g - x.f - x.c; x["net own"] = x.g - x.f - x["own c"]
K = ["g", "net", "net own", "c", "t"]; cell = x.groupby(["q", "coin"])[K].sum(); n_days = {q: (min(pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), Z) - pd.Timestamp(q)).days + 1 for q in QQ}; zero = pd.Series(0., K); idle = {"ours": [], "alike": [], "by rule": []}
def get(q, c, who):
    if (q, c) in cell.index: return cell.loc[(q, c)]
    idle[who].append((q, c)); return zero
A, B = [], []
for q in QQ:
    for c, al in MA["match"][q].items():
        r = {"q": q, "coin": c, "days": n_days[q], "matched": bool(al), **{f"o {k}": v for k, v in get(q, c, "ours").items()}}; z = pd.DataFrame([get(q, a, "alike") for a in al]).mean() if al else pd.Series(np.nan, K); A.append(r | {f"a {k}": z[k] for k in K})
    B += [{"q": q, "coin": c, "days": n_days[q], **get(q, c, "by rule")} for c in MA["rule 60"][q]]
A, B = pd.DataFrame(A), pd.DataFrame(B); A["y"], B["y"] = A.q.str[:4], B.q.str[:4]; A["o net own2"] = A["o net own"]
def parts(a, b, k): z = a[a.matched]; mean = lambda d, col: 1000 * 365 * d[col].sum() / d.days.sum(); o, om, al, ru = mean(a, f"o {k}"), mean(z, f"o {k}"), mean(z, f"a {k}"), mean(b, k); return np.array([o, ru, al, om, o - ru, al - ru, om - al, o - om])
N = ["ours", "by rule", "alike", "ours matched", "GAP ours less by rule", "visible", "LEFT", "unmatched"]
def line(a, b, k, n=1000):
    v = parts(a, b, k); r = np.random.default_rng(0); ga, gb = ([g for _, g in d.groupby("coin")] for d in (a, b)); qa, qb = ({q: g for q, g in d.groupby("q")} for d in (a, b)); qs = sorted(qa); X = []
    for by in ("coin", "quarter"):
        Y = []
        for _ in range(n):
            if by == "coin": Y.append(parts(pd.concat([ga[i] for i in r.integers(0, len(ga), len(ga))]), pd.concat([gb[i] for i in r.integers(0, len(gb), len(gb))]), k))
            else: i = r.integers(0, len(qs), len(qs)); Y.append(parts(pd.concat([qa[qs[j]] for j in i]), pd.concat([qb[qs[j]] for j in i]), k))
        X.append(np.nanstd(Y, axis=0))
    return {nm: f"{u:.1f} ({max(s, t):.1f})" for nm, u, s, t in zip(N, v, *X)}
def show(n, t): t = pd.DataFrame(t); out[n] = json.loads(t.to_json(orient="index")); trial or print("\n" + n + "\n" + t.T.to_string())
PER = {"2022-24": ["2022", "2023", "2024"], "2025-26": ["2025", "2026"], **{y: [y] for y in ("2022", "2023", "2024", "2025", "2026")}, "all": ["2022", "2023", "2024", "2025", "2026"]}
if only25: PER = {k: PER[k] for k in ("2025-26", "2025", "2026")}
for z, a0 in (("with ZEC", A), ("without ZEC", A[A.coin != "ZEC"])):
    for k, w in (("g", "prices alone"), ("net", "net, one cost scale")): show(f"{w}, {z}", {p: line(a0[a0.y.isin(ys)], B[B.y.isin(ys)], k) for p, ys in PER.items()})
o2 = {p: {"ours net at their own measured rates": round(1000 * 365 * z["o net own"].sum() / z.days.sum(), 1), "same, matched only": round(1000 * 365 * z[z.matched]["o net own"].sum() / z[z.matched].days.sum(), 1)} for p, ys in PER.items() for z in [A[A.y.isin(ys)]]}; show("beside: ours at their own rates", o2)
def dollar(a, b): z = a[a.matched]; return {n: f"{1e4 * d[p + 'g'].sum() / d[p + 't'].sum():.1f} bps before costs x {100 * d[p + 't'].sum() / d.days.sum():.2f} % a day" for n, d, p in (("ours matched", z, "o "), ("alike", z, "a "), ("by rule", b, ""))}
show("a dollar traded x dollars traded", {p: dollar(A[A.y.isin(ys)], B[B.y.isin(ys)]) for p, ys in PER.items()}); T = MT.table(); T = T.set_index(["q", "coin"]); rt = [(np.log(T.at[(q, a), "money"] / T.at[(q, c), "money"]), np.log(min(T.at[(q, a), "age"], MT.OLD) / min(T.at[(q, c), "age"], MT.OLD))) for q in QQ for c, al in MA["match"][q].items() for a in al]
al = [(q, a) for q in QQ for v in MA["match"][q].values() for a in v]; dead = {(q, a) for q, a in al if (l22 if q < "2025" else last).get(a, Z) < min(pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), Z)}
out["counts"] = {"coin-quarters of ours": len(A), "matched": int(A.matched.sum()), "without": {c: int(n) for c, n in A[~A.matched].coin.value_counts().items()}, "ours not yet 90 days on a perpetual or not traded, coin-quarters": 25 * len(QQ) - len(A), "alike, coin-quarters used": len(al), "alike, coins": len({a for _, a in al}), "by rule, coins": B.coin.nunique(), "alike that stopped inside a quarter": sorted(f"{a} {q}" for q, a in dead), "money, alike over ours, median": round(float(np.exp(np.median([r[0] for r in rt]))), 2), "days of history, alike over ours, median": round(float(np.exp(np.median([r[1] for r in rt]))), 2), "idle coin-quarters (no strategy could trade)": {k: len(set(v)) for k, v in idle.items()}}
P = x.pivot_table(index="day", columns="coin", values="net", aggfunc="sum", fill_value=0.); D = pd.date_range(QQ[0], Z); P = P.reindex(D, fill_value=0.); wt = {n: pd.DataFrame(0., D, sorted(set(P) | {c for q in QQ for c in list(MA["match"][q]) + MA["rule 60"][q]} | {a for _, a in al})) for n in ("ours", "ours matched", "alike", "by rule")}
for q in QQ:
    s = slice(q, str((pd.Timestamp(q) + pd.Timedelta(days=n_days[q] - 1)).date())); mt = {c: v for c, v in MA["match"][q].items() if v}
    for n, cs in (("ours", {c: 1 / len(MA["match"][q]) for c in MA["match"][q]}), ("ours matched", {c: 1 / len(mt) for c in mt}), ("by rule", {c: 1 / len(MA["rule 60"][q]) for c in MA["rule 60"][q]})): wt[n].loc[s, list(cs)] = list(cs.values())
    for c, v in mt.items(): wt["alike"].loc[s, v] += 1 / len(mt) / len(v)
bk = {n: (P.reindex(columns=w.columns, fill_value=0.) * w).sum(axis=1) for n, w in wt.items()}; sh = lambda v: round(float(v.mean() / v.std() * 365 ** .5), 2); show("Sharpe, equal shares, net, one cost scale", {n: {p: sh(v[v.index.year.isin([int(y) for y in ys])]) for p, ys in PER.items()} for n, v in bk.items()})
v = np.c_[bk["ours matched"], bk["alike"]]; r = np.random.default_rng(0); err = {}
for p, ys in PER.items(): u = v[D.year.isin([int(y) for y in ys])]; nb = len(u) // 30; u = u[:nb * 30].reshape(nb, 30, 2); s2 = lambda q: q.mean(0) / q.std(0) * 365 ** .5; X = [np.subtract(*s2(u[r.integers(0, nb, nb)].reshape(-1, 2))) for _ in range(2000)]; err[p] = {"ours matched less alike, Sharpe": round(float(np.subtract(*s2(u.reshape(-1, 2)))), 2), "error": round(float(np.std(X)), 2)}
show("difference of Sharpe", err)
if trial: print("trial: runs to the end; no gain shown, nothing written"); print(json.dumps(out["counts"], indent=0)[:3000])
else: print(json.dumps(out["counts"], indent=0)); A.to_csv(H / f"tables/ours_and_alike{'_2025' if only25 else ''}.csv.gz", index=False, float_format="%.6g"); (H / f"tables/judge{'_2025' if only25 else ''}.json").write_text(json.dumps(out | {"rest of the 60 in": not norest}, indent=1) + "\n")
