"""Stage 1 of LATER_PLAN.md: each book's days and its measures before 2022, own code.   VENV_PYTHON later_build.py   -> /root/chk/cache/*.pkl, no figure printed but the proofs' gaps.
Coins by name (coins.common_record_coins()). Finished records read after the fact; measures use only windows ended by 2021-12-31, cut before the drift is computed."""
import sys, json, re, pathlib, math, hashlib, csv
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
S = pathlib.Path(__file__).resolve().parents[4]; sys.path[:0] = [str(S / "common"), str(pathlib.Path(__file__).parent)]
import coins; from step5_days import new_bets
CO = [c + "USD" for c in coins.common_record_coins()]; DATA = S.parents[1] / "trading-bot/local_data"; K = pathlib.Path("/root/chk"); LEAN = pathlib.Path("/root/whole/lean/strategy_designer_v2/steps_cards"); END = "2021-12-31"
(K / "cache").mkdir(exist_ok=True); EM = json.loads((S.parents[1] / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]
full = {}
for d in sorted((K / "whole/days").iterdir()):
    f = K / f"whole/{d.name}.csv"
    if not f.exists(): continue
    for r in pd.read_csv(f).to_dict("records"):
        if not isinstance(r.get("key"), str): continue
        for n in [r["key"], r["key"][:200], str(r.get("name")), f"{int(r['n']):02d}" if "n" in r and r["n"] == r["n"] else "-"]:
            if (d / f"{n}.csv.gz").exists(): full[r["key"]] = str(d / f"{n}.csv.gz"); break
def kind(pl):
    m = re.search(r"Main measure: (.*)", pl[pl.index("Criterion:"):]); m = m[1].lower() if m else ""
    return "slope" if "slope" in m or "regress" in m else "sized" if re.search(r"weight|forecast ?/ ?10|size", m) else "average"
def bookdays(d):
    d = d.sort_values(["coin", "window", "timestamp"]).copy(); d["position"] = d.position.fillna(0.); o = []
    for (c, w), g in d.groupby(["coin", "window"]):
        p, v, q = g.close.to_numpy(float), g.value.to_numpy(float), g.position.to_numpy(float); t = np.abs(q).copy(); t[1:] = np.abs(q[1:] - q[:-1] * (p[1:] / p[:-1]) / (v[1:] / v[:-1]))
        x = pd.DataFrame({"day": g.timestamp.dt.floor("D").to_numpy(), "v": v, "q": q, "t": t}).groupby("day").agg(v=("v", "last"), q=("q", "last"), t=("t", "sum")); o.append(pd.DataFrame({"day": x.index[1:], "coin": c, "ret": x.v.to_numpy()[1:] / x.v.to_numpy()[:-1] - 1, "prev_pos": x.q.to_numpy()[:-1], "turn": x.t.to_numpy()[1:]}))
    return pd.concat(o).drop_duplicates(["day", "coin"])
def nogrid(d, bar, h, band):
    G = []
    for (c, w), g in d.groupby(["coin", "window"]):
        g = g.sort_values("timestamp")
        if str(g.timestamp.iloc[-1])[:10] <= END and len(g) > 1: G.append((c, g.timestamp.dt.floor("D").to_numpy(), g.true.to_numpy(float), g.forecast.fillna(0).to_numpy(float)))
    if not G: return None
    dr = {c: np.concatenate([np.diff(p) / p[:-1] for a, _, p, _ in G if a == c]).mean() for c in {x[0] for x in G}}; D = {}
    act = np.concatenate([f[:max(len(f) - h, 0)][f[:max(len(f) - h, 0)] != 0] for *_, f in G]); mean = act.mean() if len(act) else 0
    for c, day, p, f in G:
        n = len(p)
        if n <= h: continue
        e = np.diff(p) / p[:-1] - dr[c]; H = {k: np.zeros(n) for k in "AB"} | {"avg": np.zeros(n), "slp": np.zeros(n)}; free = -1; new = set(new_bets(f, band))
        for i in range(n - h):       # bet decided at bar i's close: open over bars i+1..i+h
            if f[i] == 0: continue
            H["A"][i + 1:i + h + 1] += f[i]; H["avg"][i + 1:i + h + 1] += np.sign(f[i]); H["slp"][i + 1:i + h + 1] += f[i] - mean
            if i in new and i >= free: free = i + h; H["B"][i + 1:i + h + 1] += f[i]
        for k in H: D.setdefault(k, []).append(pd.Series(H[k][1:] * e, index=day[1:]))
    return pd.DataFrame({k: pd.concat(v).groupby(level=0).sum() for k, v in D.items()}) if D else None
def job(a):
    who, k, folder, bar, h, plan, out = a
    if pathlib.Path(out).exists(): return None
    try:
        folder = pathlib.Path(folder); d = pd.read_csv(folder / "chart_bars.csv.gz", low_memory=False); d = d[d.coin.isin(CO)].copy(); d["timestamp"] = pd.to_datetime(d.timestamp); d["true"] = np.nan
        for c in d.coin.unique():
            f = DATA / f"kraken_{c}_{bar}.csv"
            if f.exists(): q = pd.read_csv(f, usecols=["timestamp", "close"]); q["timestamp"] = pd.to_datetime(q.timestamp); m = d.coin == c; d.loc[m, "true"] = d.timestamp[m].map(q.drop_duplicates("timestamp").set_index("timestamp").close)
        d["true"] = d.true.fillna(d.close); cf = folder / "config.json"; b = json.loads(cf.read_text())["strategies"].get("min_allocation_change") if cf.exists() else None
        N = nogrid(d, bar, h, .2 if b is None else float(b)); X = []
        for (c, w), g in d.groupby(["coin", "window"]):
            g = g.sort_values("timestamp"); p = g.true.to_numpy(float); i = np.arange(0, len(p) - h, h)
            if str(g.timestamp.iloc[-1])[:10] <= END and len(i): X.append(pd.DataFrame({"coin": c, "day": g.timestamp.dt.strftime("%Y-%m-%d").to_numpy()[i], "f": g.forecast.to_numpy(float)[i], "r": p[i + h] / p[i] - 1}))
        d2 = d if who == "recorded" else d.assign(close=np.where(d.coin.isin(["PEPEUSD", "SHIBUSD"]), d.true, d.close))
        own = bookdays(d2); fd = None
        if who == "recorded" and k in full: fd = pd.read_csv(full[k], parse_dates=["day"]).rename(columns={"traded": "turn"})
        pd.to_pickle(dict(key=k, bar=bar, h=h, kind=kind(pathlib.Path(plan).read_text()), nogrid=N, cases=pd.concat(X) if X else None, own=own, full=fd), out); return None
    except Exception as e: return k, repr(e)[:300]
def hz(t): return int(re.search(r"Horizon: *(\d+)", t[t.index("Criterion:"):] if "Criterion:" in t else t)[1])
if __name__ == "__main__":
    REG = {b["key"]: b for b in json.loads((S / "orchestration/ideas_similarities_check/register/books.json").read_text())}; J = []
    for r in pd.read_csv(K / "rule.csv").to_dict("records"):
        b = REG[r["key"]]; J.append(("recorded", r["key"], str(S / "04_backtest" / b["run"] / "common/backtests" / b["id"]), b["bar"], int(r["h"]), str(S / json.loads((S / "orchestration/common_record" / b["run"] / f"{b['id']}.json").read_text())["plan"]), str(K / "cache" / ("r_" + hashlib.md5(r["key"].encode()).hexdigest() + ".pkl"))))
    for r in csv.DictReader((K / "later/draw.csv").open()):
        if r["machine"] != "checkerc": continue
        p = LEAN / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md"; J.append(("drawn", r["n"], str(LEAN / "04_backtest" / r["run"] / "common/backtests" / r["id"]), r["bar"], hz(p.read_text()), str(p), str(K / "cache" / f"d_{int(r['n']):03d}.pkl")))
    J.sort(key=lambda j: j[3] == "1d"); print(len(J), "jobs; whole days for", sum(j[1] in full for j in J), "recorded")
    with ProcessPoolExecutor(4) as ex: print("failed", [x for x in ex.map(job, J) if x])
