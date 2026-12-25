"""v8 and v28 on the bot's coins and on the coins alike (RUN.md, rules written before).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/two/judge.py [try] [12]   -> later/two/tables/judge[_12].json, days_<v8|v28>.csv.gz
Why this can't leak: finished coin-days of the engine up to 2026-08-31 (asserted); alike coins chosen on days before each quarter; chooses nothing."""
import hashlib, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H.parent / "held"), str(H), str(H.parent / "choice"), str(FA), str(FA.parent)]
import replay_days as rd, held as HE
spec = __import__("importlib.util").util.spec_from_file_location("two_match", H / "match.py"); TM = __import__("importlib.util").util.module_from_spec(spec); spec.loader.exec_module(TM); PF = TM.PF
trial, twelve = "try" in sys.argv, "12" in sys.argv; MA = json.loads((H / "tables/match.json").read_text()); M = MA["match 12 months" if twelve else "match"]; TAB = MA["table"]; Z = pd.Timestamp("2026-08-31"); W = json.loads(next(iter(rd.STEPS.glob("**/research_2016.json"))).read_text()); C = Path("/root/choice"); O = Path("/root/two"); out = {}; todo = json.loads((O / "todo.json").read_text())
SC = {p: d["size"] * d["coin_scaling"]["default_scalar"] for p, d in PF.items()}; tot = {p: sum(s["weight"].get(p, 0) for s in todo) for p in PF}; last = {c: pd.Timestamp(v) for f in (C / "25", C / "25L") for c, v in json.loads((f / "last_day.json").read_text()).items()}; l22 = {c: pd.Timestamp(v) for f in (O / "extra22", C / "22", C / "22L") for c, v in json.loads((f / "last_day.json").read_text()).items()}
def complete(s):
    n = hashlib.md5(s["k"].encode()).hexdigest()[:12]
    for kind, gs in (("main", ("alike", "ours")), *([("twelve", ("alike 12",))] if twelve else [])):
        ws = {w for g in gs for v in s["want"][g].values() for w in v}
        for per, ok in (("22", any(w < 28 for w in ws)), ("25", any(w >= 28 for w in ws))):
            if ok and not (O / "days" / f"{n}.{per}.{kind}.csv.gz").exists(): return False
    return True
trial or __import__("subprocess").run([sys.executable, "-W", "ignore", str(H / "complete.py"), "twelve" if twelve else "two"], check=True)  # stops here if a strategy is missing on a coin and window without a reason
use = [s for s in todo if complete(s)]; R = {}; out["weight in, of 100"] = {p: {b: round(100 * sum(s["weight"].get(p, 0) for s in use if s["bar"] == b) / tot[p], 1) for b in ("1d", "4h", "1h")} for p in PF}; out["left out"] = [{"k": s["k"], "bar": s["bar"], **{p: round(100 * s["weight"].get(p, 0) / tot[p], 1) for p in PF}} for s in todo if s not in use]; print(len(use), "strategies of", len(todo), out["weight in, of 100"])
for s in use:
    n = hashlib.md5(s["k"].encode()).hexdigest()[:12]; D = []
    for per, old in (("22", "/root/moving"), ("25", "/root/more")):
        for f in (Path(old, "days", n + ".csv.gz"), C / per / "days_match" / (n + ".csv.gz"), C / per / "days_rest" / (n + ".csv.gz"), C / (per + "L") / "days_long" / (n + ".csv.gz"), O / "days" / f"{n}.{per}.main.csv.gz", O / "days" / f"{n}.{per}.mend.csv.gz", *([O / "days" / f"{n}.{per}.twelve.csv.gz"] if twelve else [])):
            if f.exists(): D.append(pd.read_csv(f, parse_dates=["day"]).fillna({"ret": 0, "prev_pos": 0, "turn": 0}))
    d = pd.concat(D).drop_duplicates(["coin", "day", "window"]); d["coin"] = d.coin.astype(str).str.removesuffix("USD"); d = d[(d.day >= "2022-01-01") & (d.day <= Z)]; assert not d.duplicated(["coin", "day"]).any(), s["k"]; d["g"] = d.ret + d.turn * d.coin.map({c: rd.bt.engine_cost(c) for c in d.coin.unique()})
    for p in PF:
        if p in s["weight"]: w = s["weight"][p] * SC[p]; R.setdefault(p, []).append(pd.DataFrame({"day": d.day, "coin": d.coin, "gross": d.g * w, "traded": d.turn * w, "held": d.prev_pos * w}))
F = HE.tables()[4]; F.columns = [c[:-4] for c in F]; F = F.stack(); X = {}
for p in PF:
    x = pd.concat(R[p]).groupby(["day", "coin"], as_index=False).sum(); assert x.day.max() <= Z; x["q"] = x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); x["pl"] = [TAB[q].get(c, [0, -1])[1] for q, c in zip(x.q, x.coin)]; x = x[x.pl >= 0]; x = x[[d <= (l22 if d.year < 2025 else last).get(c, Z) for d, c in zip(x.day, x.coin)]]
    f = F.reindex(pd.MultiIndex.from_frame(x[["day", "coin"]])).to_numpy(); f = np.where(np.isnan(f), np.where(x.held > 0, .000237, 0), f); x["net"] = x.gross - x.held * f - x.traded * [(9.5 if k < 12 else 15 if k < 25 else 20 if k < 60 else 25) * {2022: 1.6, 2023: 1.4}.get(d.year, 1.) * .82e-4 for k, d in zip(x.pl, x.day)]; X[p] = x
    if not trial and not twelve: x.drop(columns=["q", "pl"]).assign(day=x.day.dt.strftime("%Y-%m-%d")).to_csv(H / f"tables/days_{p}.csv.gz", index=False, float_format="%.5g")
QQ = list(M); nd = {q: (min(pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), Z) - pd.Timestamp(q)).days + 1 for q in QQ}; cell = {p: x.groupby(["q", "coin"])[["gross", "net", "traded"]].sum() for p, x in X.items()}; days = pd.date_range("2022-01-01", Z); A = []; idle = set()
def get(p, q, c):
    if (q, c) in cell[p].index: return cell[p].loc[(q, c)].to_numpy()
    idle.add((p, q, c)); return np.zeros(3)
for q in QQ:
    for c, al in M[q].items():
        if al: A.append({"q": q, "coin": c, "days": nd[q], **{f"{p} {g} {k}": v for p in PF for g, cs in (("bot", [c]), ("alike", al)) for k, v in zip(("gross", "net", "traded"), np.mean([get(p, q, a) for a in cs], axis=0))}})
A = pd.DataFrame(A); A["y"] = A.q.str[:4]; wt = {g: pd.DataFrame(0., days, sorted({c for x in X.values() for c in x.coin})) for g in ("bot", "alike")}
for q in QQ:
    s = slice(q, str((pd.Timestamp(q) + pd.Timedelta(days=nd[q] - 1)).date())); mt = {c: v for c, v in M[q].items() if v}
    for c, v in mt.items():
        for g, cs in (("bot", [c]), ("alike", v)): cs = [a for a in cs if a in wt[g]]; wt[g].loc[s, cs] += 1 / len(mt) / (1 if g == "bot" else len(v))
bk = {(p, g): (X[p].pivot(index="day", columns="coin", values="net").reindex(index=days, columns=wt[g].columns).fillna(0) * wt[g]).sum(axis=1) for p in PF for g in wt}; K = {g: float(bk["v8", g].std() / bk["v28", g].std()) for g in wt}; out["v28 multiplied by, for equal swing"] = {g: round(k, 3) for g, k in K.items()}
PER = {"all": A.y > "0", "2022-24": A.y < "2025", "2025-26": A.y >= "2025", **{y: A.y == y for y in sorted(A.y.unique())}}; eu = lambda z, v: 365e3 * v.sum() / z.days.sum()
def err(z, v, n=1000): a = z.assign(v=v).pivot(index="q", columns="coin", values="v").fillna(0).to_numpy(); d = z.pivot(index="q", columns="coin", values="days").fillna(0).to_numpy(); r = np.random.default_rng(0); return float(np.std([365e3 * a[np.ix_(i, j)].sum() / d[np.ix_(i, j)].sum() for _ in range(n) for i, j in [(r.integers(0, len(a), len(a)), r.integers(0, a.shape[1], a.shape[1]))]]))
for kn, k in (("net", "net"), ("before costs", "gross")):
    for sn, sw in (("at equal swing", True), ("as they are", False)):
        T = {}
        for p, b in PER.items():
            z = A[b]; u = {(v, g): z[f"{v} {g} {k}"] * (K[g] if sw and v == "v28" else 1) for v in PF for g in ("bot", "alike")}; L = {g: u["v28", g] - u["v8", g] for g in ("bot", "alike")}; s = lambda v: f"{eu(z, v):.1f} ({err(z, v):.1f})"
            T[p] = {**{f"{v} on {g}": s(u[v, g]) for v in PF for g in ("bot", "alike")}, **{f"gap of {v}, bot less alike": s(u[v, "bot"] - u[v, "alike"]) for v in PF}, "v28 LESS v8, bot's coins": s(L["bot"]), "v28 LESS v8, ALIKE": s(L["alike"]), "difference of the leads": s(L["bot"] - L["alike"]), "coin-quarters": len(z)}
        out[f"{kn}, {sn}"] = T; trial or print(f"\n{kn}, {sn}\n" + pd.DataFrame(T).to_string())
sh = lambda v: float(v.mean() / v.std() * 365 ** .5); r = np.random.default_rng(0); S = {}
for p, ys in (("all", range(2022, 2027)), ("2022-24", range(2022, 2025)), ("2025-26", (2025, 2026)), *((str(y), (y,)) for y in range(2022, 2027))):
    b = days.year.isin(list(ys)); S[p] = {f"{v}, {g}": round(sh(bk[v, g][b]), 2) for v in PF for g in ("bot", "alike")}
    for g in ("bot", "alike"): u = np.c_[bk["v28", g][b], bk["v8", g][b]]; n = len(u) // 30; w = u[:n * 30].reshape(n, 30, 2); q = lambda y: y.mean(0) / y.std(0) * 365 ** .5; e = np.std([np.subtract(*q(w[r.integers(0, n, n)].reshape(-1, 2))) for _ in range(1000)]); S[p][f"v28 less v8, {g} (error)"] = f"{np.subtract(*q(u)):.2f} ({e:.2f})"
out["Sharpe, net, equal shares"] = S; trial or print("\nSharpe, net, equal shares\n" + pd.DataFrame(S).to_string()); T = {f"{v}, {g}": f"{1e4 * A[f'{v} {g} gross'].sum() / A[f'{v} {g} traded'].sum():.1f} bps x {100 * A[f'{v} {g} traded'].sum() / A.days.sum():.1f} % a day" for v in PF for g in ("bot", "alike")}; out["gain a dollar traded before costs x traded a day of the coin's money"] = T; trial or print(T)
lead = eu(A, A["v28 alike net"] * K["alike"] - A["v8 alike net"]); out["counts"] = {"coin-quarters": len(A), "without an alike coin": sum(not v for q in QQ for v in M[q].values()), "alike coins": len({a for q in QQ for v in M[q].values() for a in v}), "no strategy could trade": len({i[1:] for i in idle})}; out["DECIDING LINE, v28 less v8 on the alike coins, net, equal swing, 2022-26"] = round(lead, 1)
print(out["counts"], [f"{l['bar']} {l['k'][:40]} {l['v8']} {l['v28']}" for l in out["left out"]][:60 if not trial else 3])
if trial: print("trial: runs to the end, no gain shown, nothing written")
else: print("DECIDING LINE", round(lead, 1), "at or under 0:", lead <= 0); (H / f"tables/judge{'_12' if twelve else ''}.json").write_text(json.dumps(out, indent=1) + "\n")
