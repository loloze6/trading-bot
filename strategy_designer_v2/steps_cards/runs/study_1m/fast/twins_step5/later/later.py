"""Does the stricter answer pick what GOES ON EARNING? (topic 88, asked by the study session, 2026-12-25)   VENV_PYTHON later.py cases | read | names    -> later.json, later.md, books.csv, names.csv        read only
BOOKS. (a) the common records of rule.py, one a book (twins counted once), 25 coins by name. (b) every plan's own record whose daily chart file is in git (766 of the 2,125 plans, on their own coins; 154 of them were NOT confirmed): the only refused ones that can be read. Lists of coins read first: none of the 4 final coins.
t TO A DATE, from cases whose window ends by it, the coin's drift counted on the same windows only: SIZED, AVERAGE, SLOPE (return on the signed forecast), each with the coins of a day pooled or not; OWN = the kind the plan asks for, pooled only if its words say so (rule.py's reading: approximate, my program and not the plan's). At least 30 case days before the date.
AFTER THE DATE, to 2026-08-31: the book's day = average over its coins present (whole/days' full record where one was made, else the committed one: flagged when over 5 % of its windows are missing). Before costs; and net of the cost we measured (spread/by_coin.csv, 250 USD, that year; a coin not in it: 12 bps). Funding not counted. At least 250 days after.
GROUPS at a date: STRICT = SIZED pooled at 2 or more | OWN ONLY = the plan's own kind at 2 or more, SIZED pooled under 2 | NEITHER. Equal weight a book: the average of the books' later Sharpe, and the Sharpe of the group held as one book.
 Errors: families drawn again (the first idea: "031-01"), and months drawn again; the larger of the two is given. RANK LINK of each t to date with later net Sharpe, error by family. Beside it: the book's own past Sharpe.
DATES: end of 2021 first: THE reading. Then end of 2022, 2023, 2024: the same, shown. 2022, 2025, 2026 apart. One rule, no other date, no other threshold than 2.
IT PICKS if, from the end of 2021, STRICT less OWN ONLY in later net Sharpe is above 0 by 2 errors, and the sign holds at two of the three other dates. A t SAYS SOMETHING if its rank link is 2 errors above 0 from the end of 2021 and above 0 at the other dates.
EXPECTED, written before: it does not pick. (a) later net Sharpe, end 2021: STRICT 0.45, OWN ONLY 0.40, NEITHER 0.30, errors about 0.12. Rank links 0.05 to 0.15, error 0.07, no kind beating another by more than its error; the past Sharpe as good as any t (finding D1: no way of choosing beat another). (b) lower everywhere (0.25, 0.20, 0.05), the refused ones lowest BECAUSE their refusal saw the later years too.
FLATTERED, all of it: these books were kept because their own test passed on data that includes the later years; OWN ONLY and NEITHER are flattered more than STRICT, since a book weak to 2021 had to be strong after to be confirmed. This works AGAINST finding that the stricter test picks. (b)'s refused ones are the counterweight, and only partly: why they have a chart file is not known.
VARIANTS: 7 kinds of t and the past Sharpe x 4 dates x 2 samples; one of them is the reading.
NAMES: v8's 15 and v28's 36, SIZED pooled on all years and to the end of 2021. Both were chosen in December 2026 on windows to 2026-08-31: "to the date it was chosen" is all years. Information.
Why this can't leak: t and drift use windows ended by the date; the days after are only averaged."""
import hashlib, json, re, sys; from pathlib import Path
import numpy as np, pandas as pd
L = Path(__file__).resolve().parent; sys.path.insert(0, str(L.parent)); import rule as Q; from groups import S, H, REG, CO, rec, js, ans
sys.path.insert(0, str(S.parents[1] / "live_preparation/coin_choice/helper")); import backtest as bt
C = Path("/root/later_cases"); DATES = ("2021-12-31", "2022-12-31", "2023-12-31", "2024-12-31"); FA = H.parent; COST = pd.read_csv(FA / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(str(v).split(" ")[0]) / 1e4 if str(v)[0].isdigit() else np.nan); COST.columns = COST.columns.astype(int)
FULL = {}      # the records made again (work 19): each part names its files its own way: by number, by short name, or by key
for q in FA.glob("whole/days/*"):
    t = pd.read_csv(FA / f"whole/{q.name}.csv") if (FA / f"whole/{q.name}.csv").exists() else pd.DataFrame()
    for r in t.to_dict("records"):
        for nm in ([f"{int(r['n']):02d}"] if "n" in r and r["n"] == r["n"] else []) + ([str(r["name"])] if "name" in r else []) + [r["key"], r["key"][:200]]:
            if (q / f"{nm}.csv.gz").exists(): FULL.setdefault(r["key"], q / f"{nm}.csv.gz"); break
MISS = {r["key"]: r["missing"] / r["asked"] for r in pd.read_csv(FA / "whole/jobs.csv").to_dict("records")}
full = FULL.get
def plan_of(run, i, common): return S / js(S / "orchestration/common_record" / run / f"{i}.json")["plan"] if common else S / "03_test_plan" / run / "plans" / f"{i}.md"
def make(a):
    kind, run, i = a; f = C / kind / (hashlib.md5(f"{run}__{i}".encode()).hexdigest() + ".pkl")
    if f.exists(): return 0
    base = S / "04_backtest" / run / ("common/backtests" if kind == "common" else "backtests") / i; pl = plan_of(run, i, kind == "common")
    if not pl.exists(): return 1
    t = pl.read_text(); crit = t[t.index("Criterion:"):] if "Criterion:" in t else ""; h = re.search(r"Horizon: *(\d+)", crit); mm = re.search(r"Main measure: (.*)", crit); own = (re.search(r"^data-instruments: (.*)$", t, re.M) or [0, ""])[1].split(", ")
    if not h or not mm: return 1
    coins = [c[:-3] for c in CO] if kind == "common" else [c for c in own if c not in ("ICP", "CVX", "QNT", "MANA")]; h, mm = int(h[1]), mm[1].lower(); r = js(S / "05_verification" / run / ("common/verdicts" if kind == "common" else "verdicts") / i / "result.json"); d = pd.read_csv(base / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "forecast"]); d = d[d.coin.isin([c + "USD" for c in coins])]; X = []
    for (c, w), g in d.groupby(["coin", "window"], sort=False):
        cl = g.close.to_numpy(float); j = np.arange(0, len(g) - h, h)
        if len(j): X.append(pd.DataFrame({"coin": c, "day": g.timestamp.str.slice(0, 10).to_numpy()[j], "end": g.timestamp.iloc[-1][:10], "f": g.forecast.to_numpy(float)[j], "r": cl[j + h] / cl[j] - 1}))
    if not X: return 1
    x = pd.concat(X, ignore_index=True); p = full(f"{run}__{i}") if kind == "common" else None; b = pd.read_csv(p, parse_dates=["day"]).rename(columns={"traded": "turn"}) if p else bt.book_days(base, coins); b["coin"] = b.coin.str.removesuffix("USD"); ec = b.coin.map({c: bt.engine_cost(c) for c in b.coin.unique()}); b["g"] = b.ret + b.turn * ec; y = b.day.dt.year.clip(2022, 2026); lk = COST.stack().to_dict(); b["n"] = b.g - b.turn * np.array([lk.get((c, q), .0012) for c, q in zip(b.coin, y)]); s = b.groupby("day")[["g", "n"]].mean()
    st = (r.get("main_measure") or {}).get("statistic"); words = (mm + " " + str(r.get("reading")) + str((r.get("main_measure") or {}).get("name")) + str(st)).lower()
    pd.to_pickle({"key": f"{run}__{i}", "x": x, "s": s, "kind": "slope" if ("slope" in mm or "regress" in mm) else "sized" if re.search(r"weight|forecast ?/ ?10|size", mm) else "average", "pooled": bool(re.search(r"cluster|same day|one day|by day|per day|a day|each day|of the day", words)), "answer": r.get("status"), "full": bool(p), "missing": MISS.get(f"{run}__{i}", 0) if kind == "common" and not p else 0, "h": h}, f); return 0
def cases():
    from concurrent.futures import ProcessPoolExecutor
    [(C / k).mkdir(parents=True, exist_ok=True) for k in ("common", "own")]; A = [("common", REG[k]["run"], REG[k]["id"]) for k in pd.read_csv(H / "rule.csv").key]; A += [("own", p.parts[-4], p.parts[-2]) for p in sorted((S / "04_backtest").glob("*/backtests/*/chart_bars.csv.gz")) if (S / "05_verification" / p.parts[-4] / "verdicts" / p.parts[-2] / "result.json").exists()]
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(make, A, chunksize=4))
    print(len(A), "asked;", sum(r), "left out (no plan, horizon or cases)")
def ts(x, upto=None):
    if upto: x = x[x.end <= upto]
    e = (x.r - x.groupby("coin").r.transform("mean")); k = (x.f.notna() & (x.f != 0) & e.notna()).to_numpy(); x, e = x[k], e[k].to_numpy()
    if x.day.nunique() < 30: return None
    f = x.f.to_numpy(float); w = np.abs(f); s = e * np.sign(f); day = x.day.to_numpy(); one = np.arange(len(x)); return {"sized": Q.tday(s, day, w)[1], "sized loose": Q.tday(s, one, w)[1], "average": Q.tday(s, day)[1], "average loose": Q.tday(s, one)[1], "slope": Q.slope(f, e, day), "slope loose": Q.slope(f, e, day, True)}
KT = ("sized", "average", "slope", "sized loose", "average loose", "slope loose", "own", "past Sharpe")
sh = lambda v: float(v.mean() / v.std() * 365 ** .5) if len(v) > 249 and v.std() > 0 else np.nan
def load(kind):
    g = pd.read_csv(H / "groups.csv").set_index("key").group; seen, R = set(), []
    for f in sorted((C / kind).glob("*.pkl")):
        o = pd.read_pickle(f); k = o["key"]
        if kind == "common":
            q = g.get(k)
            if q == q and q is not None and (q, o["h"]) in seen: continue
            seen.add((q, o["h"]))
        R.append((k, o))
    return R
def fam(k): i = k.split("__", 1)[1]; return i.split(".")[0].split("_")[0]
def reading(B, upto):
    R, S_ = [], {}
    for k, o in B:
        t = ts(o["x"], upto); s = o["s"]; past, aft = s[:upto], s[pd.Timestamp(upto) + pd.Timedelta("1D"):"2026-08-31"]
        if t is None or len(aft) < 250: continue
        t["own"] = t[o["kind"] + ("" if o["pooled"] else " loose")]; r = {"key": k, "family": fam(k), "answer": o["answer"], "asks": o["kind"], "pooled": o["pooled"], "holed": o["missing"] > .05, **t, "past Sharpe": sh(past.n), "later net": sh(aft.n), "later gross": sh(aft.g)}
        for y in (2022, 2025, 2026): v = aft.n[aft.index.year == y]; r[f"net {y}"] = float(v.mean() / v.std() * 365 ** .5) if len(v) > 100 and v.std() > 0 else np.nan
        r["group"] = "STRICT" if t["sized"] >= 2 else "OWN ONLY" if t["own"] >= 2 else "NEITHER"; R.append(r); S_[k] = aft.n
    return pd.DataFrame(R), pd.DataFrame(S_)
def table(d, X, seed=0):
    """the groups' average later Sharpe, differences and rank links, errors by family and by month"""
    rg = np.random.default_rng(seed); G = ("STRICT", "OWN ONLY", "NEITHER"); d = d[d["later net"].notna()].reset_index(drop=True); X = X[d.key]; m = (X.index.year * 12 + X.index.month).to_numpy(); u = np.unique(m); A = np.stack([np.stack([np.nansum(X[m == q].to_numpy(), 0), np.nansum(X[m == q].to_numpy() ** 2, 0), (~np.isnan(X[m == q].to_numpy())).sum(0)]) for q in u]); gi = {g: (d.group == g).to_numpy() for g in G}
    def stat(L, ix): L, h = L[ix], {g: gi[g][ix] for g in G}; a = {g: float(np.nanmean(L[h[g]])) if h[g].any() else np.nan for g in G}; return [a[G[0]], a[G[1]], a[G[2]], a[G[0]] - a[G[1]], a[G[0]] - a[G[2]], a[G[1]] - a[G[2]]]
    def link(L, ix): return [float(pd.Series(d[t].to_numpy()[ix]).corr(pd.Series(L[ix]), method="spearman")) for t in KT]
    al = np.arange(len(d)); L0 = d["later net"].to_numpy(); fs = [np.flatnonzero(d.family == f) for f in d.family.unique()]; F, M = [], []
    for _ in range(500):
        ix = np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]); F.append(stat(L0, ix) + link(L0, ix)); q = A[rg.integers(0, len(u), len(u))].sum(0); mu = q[0] / q[2]; sd = np.sqrt(np.maximum(q[1] / q[2] - mu ** 2, 1e-18)); L = mu / sd * 365 ** .5; M.append(stat(L, al) + link(L, al))
    e = np.maximum(np.nanstd(F, 0), np.nanstd(M, 0)); v = stat(L0, al) + link(L0, al); N = ["STRICT", "OWN ONLY", "NEITHER", "STRICT less OWN ONLY", "STRICT less NEITHER", "OWN ONLY less NEITHER"] + [f"link {t}" for t in KT]; o = {n: [round(float(a), 2), round(float(b), 2)] for n, a, b in zip(N, v, e)}
    for g in G: x = X.loc[:, gi[g]].mean(axis=1); o[f"{g}: books, families, holed"] = [int(gi[g].sum()), int(d.family[gi[g]].nunique()), int(d.holed[gi[g]].sum())]; o[f"{g}: held as one book, Sharpe; bps a day"] = [round(sh(x), 2) if gi[g].any() else None, round(1e4 * float(x.mean()), 2)]; o[f"{g}: before costs"] = round(float(d["later gross"][gi[g]].mean()), 2); o[f"{g}: 2022, 2025, 2026"] = [round(float(d[f"net {y}"][gi[g]].mean()), 2) for y in (2022, 2025, 2026)]
    return o
def read():
    O = {}; keep = []
    for kind in ("common", "own"):
        B = load(kind); O[kind] = {}
        for D in DATES:
            d, X = reading(B, D); O[kind][D] = table(d, X); keep.append(d.assign(sample=kind, date=D))
            if kind == "own": q = d[d["later net"].notna()]; O[kind][D]["later net Sharpe by its answer then"] = {a: [len(x), round(float(x["later net"].mean()), 2)] for a, x in q.groupby(q.answer == "confirmed")}
    pd.concat(keep).round(3).to_csv(L / "books.csv", index=False); c = O["common"]; a = c[DATES[0]]["STRICT less OWN ONLY"]; O["IT PICKS"] = bool(a[0] >= 2 * a[1] and sum(c[D]["STRICT less OWN ONLY"][0] > 0 for D in DATES[1:]) >= 2); O["SAYS SOMETHING"] = [t for t in KT if c[DATES[0]][f"link {t}"][0] >= 2 * c[DATES[0]][f"link {t}"][1] and all(c[D][f"link {t}"][0] > 0 for D in DATES[1:])]
    md = []
    for kind, nm in (("common", "Common records, one a book"), ("own", "Every plan's own record with a chart file")): md += [f"\n**{nm}** (later net Sharpe; error)", "| | " + " | ".join(f"end {D[:4]}" for D in DATES) + " |", "|" + "---|" * (len(DATES) + 1)] + [f"| {k} | " + " | ".join(str(O[kind][D].get(k)) for D in DATES) + " |" for k in O[kind][DATES[0]]]
    md += [f"\n- IT PICKS: {O['IT PICKS']}", f"- SAYS SOMETHING: {O['SAYS SOMETHING']}"]; (L / "later.json").write_text(json.dumps(O, default=str) + "\n"); (L / "later.md").write_text("\n".join(md) + "\n"); print("\n".join(md))
def names():
    R = []
    for v in ("v8", "v28"):
        for b in js(S / f"orchestration/combine/portfolios/{v}/portfolio.json")["books"]:
            f = C / "common" / (hashlib.md5(b["key"].encode()).hexdigest() + ".pkl")
            if not f.exists(): R.append({"in": v, "key": b["key"], "note": "no horizon or too few case days"}); continue
            o = pd.read_pickle(f); t, u = ts(o["x"]), ts(o["x"], DATES[0]); own = o["kind"] + ("" if o["pooled"] else " loose"); R.append({"in": v, "key": b["key"], "sized, all years": t["sized"], "sized, to 2021": u and u["sized"], "own kind": own, "own, all years": t[own], "answer": o["answer"], "Sharpe net, all years": sh(o["s"].n), "holed": round(o["missing"], 2)})
    d = pd.DataFrame(R).sort_values(["in", "sized, all years"]); d.round(3).to_csv(L / "names.csv", index=False); print(d.assign(key=d.key.str.slice(-75)).round(2).to_string())
if __name__ == "__main__": {"cases": cases, "read": read, "names": names}[sys.argv[1]]()
