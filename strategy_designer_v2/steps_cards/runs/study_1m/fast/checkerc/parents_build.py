"""PARENTS_PLAN.md, stage 1: A by day for every parent and child, to 2021 and after, own code where a chart file exists.   VENV_PYTHON parents_build.py   -> /root/chk/parents.pkl, no figure
A parent is read as its verdict saw it: its plan's own coins, windows that ended after 2021 and by 2025-12-31 (made3/*.own; the same cut on the chart files). Four parents that are drawn books themselves: 25 coins, to Aug 2026. Prints only counts
Why this can't leak: finished records read after the fact, by named coins; "to 2021" = windows ended by 2021-12-31, cut before the drift."""
import csv, re, json, pathlib, subprocess, collections, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
import later_build as B, later_check as C
S, D = B.S, pathlib.Path("/root/chk/d3"); T = "2021-12-31"
def job(a):
    i, f, plan, isp = a; f = pathlib.Path(f); bar = i.rsplit("_", 1)[1]; tx = pathlib.Path(plan).read_text(); h = B.hz(tx); own = [x.strip() + "USD" for x in re.search(r"^data-instruments: (.*)$", tx, re.M)[1].split(",")]; d = pd.read_csv(f / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "forecast"], low_memory=False); last0 = str(d.timestamp.max())[:10]; d = d[d.coin.isin([c for c in B.CO if c in own] if isp else B.CO)].copy(); d["timestamp"] = pd.to_datetime(d.timestamp); d["true"] = np.nan
    for c in d.coin.unique():
        p = B.DATA / f"kraken_{c}_{bar}.csv"
        if p.exists(): q = pd.read_csv(p, usecols=["timestamp", "close"]); q["timestamp"] = pd.to_datetime(q.timestamp); m = d.coin == c; d.loc[m, "true"] = d.timestamp[m].map(q.drop_duplicates("timestamp").set_index("timestamp").close)
    d["true"] = d.true.fillna(d.close); cf = f / "config.json"; b = json.loads(cf.read_text())["strategies"].get("min_allocation_change") if cf.exists() else None; b = .2 if b is None else float(b); last = d.groupby(["coin", "window"]).timestamp.transform("max").dt.strftime("%Y-%m-%d"); o = {}
    for k, e in (("to", last <= T), ("after", (last > T) & (last <= ("2025-12-31" if isp else "2099")))):
        B.END = "2099"; N = B.nogrid(d[e], bar, h, b) if e.any() else None; o[k] = N.A if N is not None else None
    return i, f"{d.coin.nunique()} coins to {last0}", o
def main():
    g = pd.read_csv(D / "grown_roots.csv"); F = collections.defaultdict(list); M = {}; out, where, J = {}, {}, []
    for t, m in (("draw3.csv", D / "made3"), ("draw2.csv", pathlib.Path("/root/chk/d2/made2")), ("draw.csv", pathlib.Path("/root/chk/d2/made"))):
        for r in csv.DictReader(((D if t == "draw3.csv" else m.parent) / t).open()): M.setdefault(r["id"], (m, f"{int(r['n']):03d}"))
    for f in subprocess.run(["git", "ls-files", "04_backtest"], cwd=S, capture_output=True, text=True).stdout.split("\n"):
        if f.endswith("chart_bars.csv.gz") and "/unseen_coins/" not in f: F[f.split("/")[-2]].append(f)
    rd = lambda p: pd.read_csv(p, index_col=0, parse_dates=[0]).A if p.exists() else None
    for i in sorted(set(g.id) | set(g.parent)):
        if i in M and (q := M[i][0] / f"{M[i][1]}.own.csv.gz").exists(): out[i] = {"to": None, "after": rd(q)}; where[i] = "made3"
        elif i in M and (M[i][0] / f"{M[i][1]}.after.csv.gz").exists(): m, n = M[i]; out[i] = {"to": rd(m / f"{n}.bets.csv.gz"), "after": rd(m / f"{n}.after.csv.gz")}; where[i] = m.name
        elif F[i]:
            f = sorted(F[i], key=lambda f: ("/common/" not in f, "replay_" in f, f))[0]; pl = S / "03_test_plan" / f.split("/")[1] / "plans" / f"{i}.md"; pl = pl if pl.exists() else sorted(S.glob(f"03_test_plan/*/plans/{i}.md"), key=lambda q: "replay_" in str(q))[0]; J.append((i, str((S / f).parent), str(pl), i in set(g.parent))); where[i] = "common" if "/common/" in f else "own"
        else: where[i] = "missing"
    with ProcessPoolExecutor(4) as ex:
        for i, n, o in ex.map(job, J): out[i] = o; where[i] += " " + n
    pd.to_pickle((g, out, where), "/root/chk/parents.pkl"); print(collections.Counter(where[p].split()[0] for p in g.parent), "missing", [i for i in where if where[i] == "missing"][:20]); print("chart files", collections.Counter(w for w in where.values() if " " in w))
if __name__ == "__main__": main()
