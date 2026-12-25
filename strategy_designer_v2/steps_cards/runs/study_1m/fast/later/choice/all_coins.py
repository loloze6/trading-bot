"""For the checker: the engine's days of every coin run, summed over the daily strategies with their weights.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/choice/all_coins.py [long]   -> later/choice/tables/all_coins.csv.gz, all_coins_quarters.csv.gz
all_coins: window, day, coin, gross (before costs and funding), traded, held (at the day's start, sold short below 0): shares of the coin's own money; days after a coin's last bar left out; a day without a row had nothing held and nothing traded.
all_coins_quarters: every coin-quarter used in RUN.md: groups, days run, gross, traded, net on the one cost scale, able (part of the strategies' weight that ran it), state (run / not run yet / left out by the engine: too young).
long: the same for the coins of LONG.md -> all_coins_long.csv.gz, all_coins_long_quarters.csv.gz; there "alike" is the 12-month match and "alike_24" the 24-month one, "new" the coin-quarters that were not in all_coins_quarters.
Why this can't leak: a copy of finished days up to 2026-08-31; nothing is chosen."""
import gzip, hashlib, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H.parent / "held"), str(FA), str(FA.parent)]
import replay_days as rd, held as HE
jr = rd.jr; MA = json.loads((H / "tables/match.json").read_text()); W = json.loads(next(iter(rd.STEPS.glob("**/research_2016.json"))).read_text()); hd = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); R, able, wait = [], {}, set()
LONG = "long" in sys.argv; X = "_long" if LONG else ""; ML = json.loads((H / "tables/match_long.json").read_text()); was = {(q, c) for q, m in MA["match"].items() for c in [*m, *(c for v in m.values() for c in v), *MA["rule 60"][q]]}
if LONG: MA = {"match": ML["12"], "rule 60": MA["rule 60"], "table": {q: MA["table"][q] | ML["table"][q] for q in ML["12"]}}
use = {q: sorted(set(ML["12"][q]) | {c for k in ("12", "24") for v in ML[k][q].values() for c in v}) for q in ML["12"]} if LONG else {q: sorted(set(m) | {c for v in m.values() for c in v} | set(MA["rule 60"][q])) for q, m in MA["match"].items()}; Z = pd.Timestamp("2026-08-31"); end = lambda q: min(pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), Z)
for old, per, lo, hi in (("/root/moving", "22", 18, 26), ("/root/more", "25", 27, 31)):
    bar = {j["k"]: j["bar"] for j in json.loads(Path(old, "jobs.json").read_text())}; C = Path("/root/choice") / per; last = {c: pd.Timestamp(v) for f in [C] + [Path("/root/choice", per + "L")] * LONG for c, v in json.loads((f / "last_day.json").read_text()).items()}
    for s in range(lo, hi + 1):
        t = W[s]["test"]; ws = {k: w for k, w in jr.weights(hd[str(s)], None, "erc", frozenset(range(1, s + 1)), alls).items() if bar[k] == "1d"}; tot = sum(ws.values())
        for k, w in ws.items():
            n = hashlib.md5(k.encode()).hexdigest()[:12] + ".csv.gz"
            for f in (Path(old, "days", n), C / "days_match" / n, C / "days_rest" / n, *[Path("/root/choice", per + "L", "days_long", n)] * LONG):
                if not f.exists():
                    if per == "22" and not LONG: wait.add(s)
                    continue
                d = pd.read_csv(f, parse_dates=["day"]).fillna(0); d["coin"] = d.coin.astype(str).str.removesuffix("USD"); d = d[(d.window == f"w{s + 1}") & d.day.between(t["start"], t["end"])]
                for c in d.coin.unique(): able[s, c] = able.get((s, c), 0) + w / tot
                d = d[d.day <= d.coin.map(last).fillna(Z)]; R.append(pd.DataFrame({"window": s + 1, "day": d.day, "coin": d.coin, "gross": w * (d.ret + d.turn * d.coin.map({c: rd.bt.engine_cost(c) for c in d.coin.unique()})), "traded": d.turn * w, "held": d.prev_pos * w}))
x = pd.concat(R, ignore_index=True).groupby(["window", "day", "coin"], as_index=False).sum(); assert x.day.max() <= Z; x["q"] = x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); x = x[[c in set_ for c, set_ in zip(x.coin, x.q.map({q: set(v) for q, v in use.items()}))]]; assert not set(x.coin) & {"ICP", "CVX", "QNT", "MANA"}
F = HE.tables()[4]; F.columns = [c[:-4] for c in F]; f = F.stack().reindex(pd.MultiIndex.from_frame(x[["day", "coin"]])).to_numpy(); fund = x.held * np.where(np.isnan(f), np.where(x.held > 0, .000237, 0), f); pl = [MA["table"][q][c][1] for q, c in zip(x.q, x.coin)]; cost = x.traded * [(9.5 if k < 12 else 15 if k < 25 else 20 if k < 60 else 25) * {2022: 1.6, 2023: 1.4}.get(d.year, 1.) * .82e-4 for k, d in zip(pl, x.day)]; x["net"] = x.gross - fund - cost
g = x.groupby(["q", "coin"]).agg(days_run=("day", "size"), gross=("gross", "sum"), traded=("traded", "sum"), net=("net", "sum")); rows = []
for q, cs in use.items():
    m = MA["match"][q]; ss = [s for s in range(18, 32) if W[s]["test"]["start"] <= str(end(q).date()) and W[s]["test"]["end"] >= q]
    for c in cs:
        a = np.mean([able.get((s, c), 0) for s in ss]); v = g.loc[(q, c)].to_dict() if (q, c) in g.index else dict(days_run=0, gross=np.nan, traded=np.nan, net=np.nan); only = not LONG and c not in m and c not in {b for z in m.values() for b in z}; mon, place, age = MA["table"][q][c]
        rows.append({"q": q, "coin": c, "ours": c in m, "alike": c in {b for z in m.values() for b in z}, "by_rule": c in MA["rule 60"][q], **({"alike_24": c in {b for z in ML["24"][q].values() for b in z}, "new": (q, c) not in was} if LONG else {}), "days_of_quarter": (end(q) - pd.Timestamp(q)).days + 1, **v, "able": round(a, 3), "money_musd": mon, "place": place, "age_days": age, "state": "run" if a > 0 and not (only and wait and q < "2025") else "not finished" if only and wait and q < "2025" else "left out by the engine"})
Q = pd.DataFrame(rows); Q["days_run"] = Q.days_run.astype(int); Q.to_csv(H / f"tables/all_coins{X}_quarters.csv.gz", index=False, float_format="%.6g"); y = x[(x.gross != 0) | (x.traded != 0) | (x.held != 0)]; y.drop(columns=["q", "net"]).assign(day=y.day.dt.strftime("%Y-%m-%d")).to_csv(H / f"tables/all_coins{X}.csv.gz", index=False, float_format="%.5g"); print(len(x), "coin-days,", len(y), "with something held or traded;", x.coin.nunique(), "coins"); print(Q.groupby([Q.q < "2025", "state"]).size())
for (q), z in Q[Q.state != "run"].groupby("q"): print(q, {s: list(v.coin) for s, v in z.groupby("state")})
if LONG: print("new:", int(Q.new.sum()), "coin-quarters,", Q[Q.new].coin.nunique(), "coins"); sys.exit()
A = pd.read_csv(H / "tables/ours_and_alike.csv.gz"); u = Q.set_index(["q", "coin"]); print("against judge's rows of ours, largest difference: gross", float((A["o g"].to_numpy() - np.array([u.at[(a, b), "gross"] for a, b in zip(A.q, A.coin)])).__abs__().max()), "net", float(np.abs(A["o net"].to_numpy() - np.array([u.at[(a, b), "net"] for a, b in zip(A.q, A.coin)])).max()))
