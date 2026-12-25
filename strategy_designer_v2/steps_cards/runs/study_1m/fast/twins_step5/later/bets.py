"""The t WITHOUT A GRID (checker C, checkerc/STEP5_DAYS.md: a grid of one start reads 51 of 6,189 bets of an hourly book). Each day, the gain beyond the coin's drift of all the bets still open, all coins together: ONE FIGURE A DAY, so nothing is dropped and no day is counted twice; t = mean / spread x root of the days.
    VENV_PYTHON later/bets.py drawn MACHINE      (after make.py, on the chart files kept in WHOLE_COPY)  -> made/<n>.bets.csv.gz, NO ANSWER printed
    VENV_PYTHON later/bets.py after MACHINE      -> made/<n>.after.csv.gz: the same four forms on the windows AFTER 2021 only (windows are of 4 months, one ends on 2021-12-31), with their own drift: an answer, opened at the reading only
    SAMPLE=2 before either: draw2.csv and made2/ (the first ideas)
    VENV_PYTHON later/bets.py recorded           -> /root/later_cases/bets/<common|own>/<md5>.pkl
    VENV_PYTHON later/bets.py proof              against checker C's step5_days.csv, all years
A bet opened at a bar's close is open for the plan's horizon of h bars; a bet that the window ends before is left out. Forms, fixed before: A = every bar with a forecast, sized by it. B = new bets only, sized: a start is a size at least `min_allocation_change` (0.2 if none) above its lowest point since the last start; the next start is taken once the last is closed. AVERAGE (every bar, all bets of one size) and SLOPE (every bar, forecast less its mean over the bars with one) in the same no-grid form.
Drift = the coin's average one-bar move over the windows used. Close from the price file (topic 87), else the chart file's. Coins: common_record_coins(), by name.
Why this can't leak: `upto` cuts the windows before the drift, the means and the bets are computed."""
import csv, hashlib, json, os, re, sys; from pathlib import Path
import numpy as np, pandas as pd
L = Path(__file__).resolve().parent; S = L.parents[4]; sys.path.insert(0, str(S / "common")); import coins
DATA = S.parents[1] / "trading-bot/local_data"; CO = [c + "USD" for c in coins.common_record_coins()]; END = "2021-12-31"; FORMS = ("A", "B", "avg", "slp"); W = json.loads((S / "04_backtest/windows/research_2016.json").read_text())
def new_bets(f, band):
    out, side0, low = [], 0, 0.
    for i, x in enumerate((f / 10).tolist()):
        s = (x > 0) - (x < 0)
        if s != side0 or s == 0: low = 0.
        side0 = s
        if s:
            a = abs(x)
            if a - low >= band - 1e-9: out.append(i); low = a
            else: low = min(low, a)
    return out
PX = {}
def price(c, bar):
    if (c, bar) not in PX:
        p = DATA / f"kraken_{c}_{bar}.csv"; PX[c, bar] = None
        if p.exists(): q = pd.read_csv(p, usecols=["timestamp", "close"]); PX[c, bar] = q.assign(timestamp=pd.to_datetime(q.timestamp)).drop_duplicates("timestamp").set_index("timestamp").close
    return PX[c, bar]
def daily(folder, bar, h, upto=(None,), names=CO, since=None):
    """{date: the day's figures in the four forms, windows ended by it}"""
    d = pd.read_csv(folder / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "forecast"], low_memory=False); d = d[d.coin.isin(names)]; d["timestamp"] = pd.to_datetime(d.timestamp); cf = folder / "config.json"; b = json.loads(cf.read_text())["strategies"].get("min_allocation_change") if cf.exists() else None; band = .2 if b is None else float(b); G = []
    for (c, w), g in d.sort_values("timestamp", kind="stable").groupby(["coin", "window"]):
        q = price(c, bar); p = g.close.to_numpy(float)
        if q is not None: t = g.timestamp.map(q).to_numpy(float); p = np.where(np.isnan(t), p, t)
        if len(p) < 2: continue
        f = g.forecast.fillna(0).to_numpy(float); fa = f.copy(); fa[len(p) - h if len(p) > h else 0:] = 0; fb = np.zeros(len(p)); free = -1
        for i in new_bets(f, band):
            if i + h < len(p) and i >= free: free = i + h; fb[i] = f[i]
        G.append((c, g.timestamp.iloc[-1].strftime("%Y-%m-%d"), g.timestamp.dt.floor("D").to_numpy()[1:], np.diff(p) / p[:-1], fa, fb))
    if since: G = [x for x in G if x[1] > since]
    O = {}
    for u in upto:
        X = [x for x in G if u is None or x[1] <= u]
        if not X: O[u] = None; continue
        cs = {c: np.concatenate([x[3] for x in X if x[0] == c]).mean() for c in {x[0] for x in X}}; al = np.concatenate([x[4][x[4] != 0] for x in X]); fm = al.mean() if len(al) else 0.; P = []
        for c, _, day, r, fa, fb in X:
            if len(fa) <= h: continue
            e = r - cs[c]
            def op(z): C = np.concatenate([[0.], np.cumsum(z)]); return (C[1:] - np.concatenate([np.zeros(h), C[1:-h]]))[:-1] * e
            P.append(pd.DataFrame({"day": day, "A": op(fa), "B": op(fb), "avg": op(np.sign(fa)), "slp": op(np.where(fa != 0, fa - fm, 0.))}))
        O[u] = pd.concat(P).groupby("day")[list(FORMS)].sum() if P else None
    return O
def tt(K): return {f: float(K[f].mean() / K[f].std() * len(K) ** .5) if K is not None and K[f].std() > 0 and (K[f] != 0).sum() >= 30 else np.nan for f in FORMS}
def horizon(t): return int(re.search(r"Horizon: *(\d+)", t[t.index("Criterion:"):] if "Criterion:" in t else t)[1])
NTH = os.environ.get("SAMPLE", "")
def after(machine): drawn(machine, "after")
def drawn(machine, what="bets"):
    C = Path(os.environ.get("WHOLE_COPY", "/root/whole_copy2")) / "strategy_designer_v2/steps_cards"; n = 0
    for r in csv.DictReader((L / f"draw{NTH}.csv").open()):
        o = L / f"made{NTH}/{int(r['n']):03d}.{what}.csv.gz"; rec = C / "04_backtest" / r["run"] / "common/backtests" / r["id"]
        if r["machine"] != machine or o.exists() or not (L / f"made{NTH}/{int(r['n']):03d}.json").exists(): continue
        h = horizon((C / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md").read_text()); K = daily(rec, r["bar"], h, (END,))[END] if what == "bets" else daily(rec, r["bar"], h, (None,), since=END)[None]; (K if K is not None else pd.DataFrame(columns=FORMS)).to_csv(o, float_format="%.6g", compression={"method": "gzip", "mtime": 0}); n += 1
    print(n, "written")
DATES = (None, "2021-12-31", "2022-12-31", "2023-12-31", "2024-12-31")
def job(a):
    kind, run, i, h, names, o = a; k = f"{run}__{i}"
    try: K = daily(S / "04_backtest" / run / ("common/backtests" if kind == "common" else "backtests") / i, i.rsplit("_", 1)[1], h, DATES, names); pd.to_pickle({"key": k, "t": {u: tt(v) for u, v in K.items()}}, o); return None
    except Exception as e: return k, repr(e)[:200]
def recorded():
    from concurrent.futures import ProcessPoolExecutor
    J = []
    for kind in ("common", "own"):
        (q := Path("/root/later_cases/bets") / kind).mkdir(parents=True, exist_ok=True)
        for f in sorted((Path("/root/later_cases") / kind).glob("*.pkl")):
            if (q / f.name).exists(): continue
            o = pd.read_pickle(f); run, i = o["key"].split("__", 1); J.append((kind, run, i, o["h"], sorted({c for c in o["x"].coin.unique()} & set(CO)) if kind == "own" else CO, q / f.name))
    with ProcessPoolExecutor(3) as ex: r = [x for x in ex.map(job, J) if x]
    print(len(J), "asked; failed", r)
def proof():
    q = pd.read_csv(L.parents[1] / "checkerc/step5_days.csv"); q = q[q.record == "committed"].sample(25, random_state=0); R = []
    for r in q.to_dict("records"): run, i = r["key"].split("__", 1); t = tt(daily(S / "04_backtest" / run / "common/backtests" / i, r["bar"], int(r["h"]))[None]); R.append([r["key"][-40:], t["A"], r["open_bars"], t["B"], r["open_bets"]])
    d = pd.DataFrame(R, columns=["key", "A", "his A", "B", "his B"]); print(d.round(2).to_string(), "\nlargest gap", (d.A - d["his A"]).abs().max(), (d.B - d["his B"]).abs().max())
if __name__ == "__main__": {"drawn": drawn, "recorded": recorded, "proof": proof, "after": after}[sys.argv[1]](*sys.argv[2:])
