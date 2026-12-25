"""The one reading of LONG.md.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/choice/judge_long.py [try]   -> later/choice/tables/judge_long.json
Why this can't leak: finished coin-days of the engine up to 2026-08-31 (asserted); the match reads only days before each quarter (match_long.py); chooses nothing."""
import gzip, hashlib, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H.parent / "held"), str(FA), str(FA.parent)]
import replay_days as rd, held as HE
trial = "try" in sys.argv; jr = rd.jr; ML = json.loads((H / "tables/match_long.json").read_text()); MA = json.loads((H / "tables/match.json").read_text()); W = json.loads(next(iter(rd.STEPS.glob("**/research_2016.json"))).read_text()); hd = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); R, miss, Z = [], [], pd.Timestamp("2026-08-31")
for old, per, lo, hi in (("/root/moving", "22", 18, 26), ("/root/more", "25", 27, 31)):
    bar = {j["k"]: j["bar"] for j in json.loads(Path(old, "jobs.json").read_text())}; C = Path("/root/choice"); last = {c: pd.Timestamp(v) for f in (C / per, C / (per + "L")) for c, v in json.loads((f / "last_day.json").read_text()).items()}
    for s in range(lo, hi + 1):
        t = W[s]["test"]
        for k, w in jr.weights(hd[str(s)], None, "erc", frozenset(range(1, s + 1)), alls).items():
            if bar[k] != "1d": continue
            n = hashlib.md5(k.encode()).hexdigest()[:12] + ".csv.gz"
            for f in (Path(old, "days", n), C / per / "days_match" / n, *([C / per / "days_rest" / n] if per == "22" else []), C / (per + "L") / "days_long" / n):
                if not f.exists(): miss.append((per, f.parent.name, k)); continue
                d = pd.read_csv(f, parse_dates=["day"]).fillna(0); d["coin"] = d.coin.astype(str).str.removesuffix("USD"); d = d[(d.window == f"w{s + 1}") & d.day.between(t["start"], t["end"])]; d = d[d.day <= d.coin.map(last).fillna(Z)]; R.append(pd.DataFrame({"sk": f"{s}|{k}", "day": d.day, "coin": d.coin, "ret": d.ret * w, "p": d.prev_pos * w, "t": d.turn * w}))
trial or __import__("subprocess").run([sys.executable, "-W", "ignore", str(H.parent / "two/complete.py"), "long"], check=True)  # stops here if a strategy is missing on a coin and window without a reason
x = pd.concat(R, ignore_index=True); assert not x.duplicated(["sk", "day", "coin"]).any() and x.day.max() <= Z; x["g"] = x.ret + x.t * x.coin.map({c: rd.bt.engine_cost(c) for c in x.coin.unique()}); x = x.groupby(["day", "coin"], as_index=False)[["g", "p", "t"]].sum(); x["q"] = x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); PL = {q: MA["table"][q] | ML["table"][q] for q in MA["match"]}
x["pl"] = [PL[q].get(c, [0, -1])[1] for q, c in zip(x.q, x.coin)]; x = x[x.pl >= 0]; F = HE.tables()[4]; F.columns = [c[:-4] for c in F]; f = F.stack().reindex(pd.MultiIndex.from_frame(x[["day", "coin"]])).to_numpy(); f = np.where(np.isnan(f), np.where(x.p > 0, .000237, 0), f)
x["net"] = x.g - x.p * f - x.t * [(9.5 if k < 12 else 15 if k < 25 else 20 if k < 60 else 25) * {2022: 1.6, 2023: 1.4}.get(d.year, 1.) * .82e-4 for k, d in zip(x.pl, x.day)]; cell = x.groupby(["q", "coin"])[["g", "net"]].sum(); idle = set()
def get(q, c):
    if (q, c) in cell.index: return cell.loc[(q, c)].to_numpy()
    idle.add((q, c)); return np.zeros(2)
A = []
for q in MA["match"]:
    D = (min(pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), Z) - pd.Timestamp(q)).days + 1
    for c in ML["12"][q]: A.append({"q": q, "coin": c, "days": D, **dict(zip(("o g", "o net"), get(q, c))), **{f"{n} {k}": v for n, m in (("first", MA["match"]), ("12", ML["12"]), ("24", ML["24"])) for k, v in zip(("g", "net"), np.mean([get(q, a) for a in m[q][c]], axis=0) if m[q][c] else (np.nan, np.nan))}})
A = pd.DataFrame(A); A["y"] = A.q.str[:4]; out = {}
def cell2(z, n, k, r=None):
    z = z[z[f"{n} {k}"].notna() & z["first g"].notna()] if n == "first on 12's" else z
    X = z.assign(v=z[f"o {k}"] - z[f"{n} {k}"]).pivot(index="q", columns="coin", values="v").fillna(0).to_numpy(); D = z.pivot(index="q", columns="coin", values="days").fillna(0).to_numpy(); g = np.random.default_rng(0); e = [365e3 * X[np.ix_(i, j)].sum() / D[np.ix_(i, j)].sum() for _ in range(1000) for i, j in [(g.integers(0, len(X), len(X)), g.integers(0, X.shape[1], X.shape[1]))]]; m = lambda c: 365e3 * z[c].sum() / z.days.sum()
    return {"ours": round(m(f"o {k}"), 1), "alike": round(m(f"{n} {k}"), 1), "LEFT": round(m(f"o {k}") - m(f"{n} {k}"), 1), "error": round(float(np.std(e)), 1), "coin-quarters": len(z), "coins": z.coin.nunique()}
PER = {"2022-24": A.y < "2025", "2025-26": A.y >= "2025", **{y: A.y == y for y in sorted(A.y.unique())}, "all": A.y > "0"}
for zn, zz in (("with ZEC", A.coin != ""), ("without ZEC", A.coin != "ZEC")):
    for k, kn in (("net", "net, one cost scale"), ("g", "prices alone")):
        for n, nn, need in (("12", "money over 12 months too", "12 g"), ("24", "the neighbour, 24 months", "24 g"), ("first", "the first match, on the same coin-quarters as 12", "12 g")): T = pd.DataFrame({p: cell2(A[zz & b & A[need].notna() & A[f"{n} g"].notna()], n, k) for p, b in PER.items()}).T; out[f"{kn}, {zn}: {nn}"] = json.loads(T.to_json(orient="index")); trial or print(f"\n{kn}, {zn}: {nn}\n{T.to_string()}")
al = {(q, a) for m in ("12", "24") for q in ML[m] for v in ML[m][q].values() for a in v}; out["counts"] = {"files missing": len(miss), "coin-quarters of ours": len(A), "without, 12 and 24": [int(A[f"{m} g"].isna().sum()) for m in ("12", "24")], "without in 12, coins": A[A["12 g"].isna()].coin.value_counts().to_dict(), "alike coin-quarters no strategy could trade": sorted(map(str, idle & al))}; print(out["counts"]); assert trial or not miss
if not trial: (H / "tables/judge_long.json").write_text(json.dumps(out, indent=1) + "\n")
