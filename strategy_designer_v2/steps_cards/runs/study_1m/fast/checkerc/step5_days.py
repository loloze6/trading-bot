"""Check of finding 80 (plan: STEP5_DAYS_PLAN.md). Own code: nothing of twins_step5 is read here but rule.csv's key, h, answer, group.
  python step5_days.py RULE_CSV [COMPLETE_RECORDS_ROOT]   -> step5_days.csv
Coins: only coins.common_record_coins(), by name. Reads finished records after the fact; changes no decision."""
import sys, json, re, random, pathlib, math
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
S = pathlib.Path(__file__).resolve().parents[4]; sys.path.insert(0, str(S / "common"))
import coins
CO = [c + "USD" for c in coins.common_record_coins()]; DATA = S.parents[1] / "trading-bot/local_data"; LEN = {"1d": 24, "4h": 4, "1h": 1}
REG = {b["key"]: b for b in json.loads((S / "orchestration/ideas_similarities_check/register/books.json").read_text())}

def horizon(b):
    """The plan's horizon in bars, read in its text; its file is the one the record's run.md names."""
    d = S / "04_backtest" / b["run"] / "common/backtests" / b["id"]
    m = re.search(r"- Plan: `([^`]+)`", (d / "run.md").read_text()); p = S / m.group(1)[m.group(1).index("03_test_plan"):]
    m = re.search(r"Horizon:\s*(\d+)", p.read_text()); return int(m.group(1)) if m else None

def new_bets(f, band):
    """Start of a bet: the size on its side is at least `band` above its lowest point since the last start (0 when flat or turned)."""
    out, side0, low = [], 0, 0.0
    for i, x in enumerate((f / 10).tolist()):
        s = (x > 0) - (x < 0)
        if s != side0 or s == 0: low = 0.0
        side0 = s
        if s == 0: continue
        a = abs(x)
        if a - low >= band - 1e-9: out.append(i); low = a
        else: low = min(low, a)
    return out

def tt(x, w, day, lag=0, pool=True):
    """Weighted mean and its t; pool: errors summed by day, with Bartlett weights over `lag` days."""
    if len(x) < 3 or not w.sum() > 0: return np.nan, np.nan
    m = (x * w).sum() / w.sum(); e = w * (x - m)
    if pool:
        d = day - day.min(); g = np.bincount(d, e); v = (g * g).sum()
        for l in range(1, lag + 1): v += 2 * (1 - l / (lag + 1)) * (g[l:] * g[:-l]).sum()
    else: v = (e * e).sum()
    return m, m / (math.sqrt(v) / w.sum()) if v > 0 else np.nan

def load(folder, bar):
    d = pd.read_csv(folder / "chart_bars.csv.gz"); d = d[d.coin.isin(CO)].copy(); d["timestamp"] = pd.to_datetime(d.timestamp)
    out = []
    for c, g in d.groupby("coin"):
        if not (DATA / f"kraken_{c}_{bar}.csv").exists(): out.append(g.assign(true=np.nan)); continue
        q = pd.read_csv(DATA / f"kraken_{c}_{bar}.csv", usecols=["timestamp", "close"]); q["timestamp"] = pd.to_datetime(q.timestamp)
        true = g.timestamp.map(q.drop_duplicates("timestamp").set_index("timestamp").close); out.append(g.assign(true=true))
    return pd.concat(out)

def measure(folder, bar, h):
    d = load(folder, bar); miss = int(d.true.isna().sum()); far = float(((d.true / d.close - 1).abs() > .01)[d.coin != "PEPEUSD"].mean())
    d["true"] = d.true.fillna(d.close); double = int(d.duplicated(["coin", "timestamp"]).sum())
    cf = next(p for p in (folder / "config.json", S / "04_backtest" / folder.parents[2].name / "backtests" / folder.name / "config.json") if p.exists())
    b = json.loads(cf.read_text())["strategies"].get("min_allocation_change"); band = .2 if b is None else float(b)
    H = h * LEN[bar] / 24; lag = (h - 1) if bar == "1d" else math.ceil(H); off = sorted({int(k * h / min(h, 10)) for k in range(min(h, 10))})
    rows, daily, act, coh = [], [], [], []
    for c, gc in d.groupby("coin"):
        W = []
        for w, g in gc.groupby("window"):
            g = g.sort_values("timestamp"); p, r, f = g.true.to_numpy(float), g.close.to_numpy(float), g.forecast.fillna(0).to_numpy(float)
            mv = np.full(len(p), np.nan); mr = mv.copy()
            if len(p) > h: mv[:-h] = p[h:] / p[:-h] - 1; mr[:-h] = r[h:] / r[:-h] - 1
            W.append((w, g.timestamp.dt.floor("D").to_numpy().astype("datetime64[D]").astype(int), p, f, g.position.fillna(0).to_numpy(float), mv, mr))
        allm = np.concatenate([x[5] for x in W]); dr = np.nanmean(allm); drr = np.nanmean(np.concatenate([x[6] for x in W])); one = np.concatenate([np.diff(x[2]) / x[2][:-1] for x in W]).mean()
        tot, n = np.nansum(allm), np.isfinite(allm).sum()
        for w, day, p, f, pos, mv, mr in W:
            fb = np.zeros(len(p)); k = np.isfinite(mv).sum(); other = (tot - np.nansum(mv)) / (n - k) if n > k else dr; free = -1; seen = [set() for _ in off]
            for i in new_bets(f, band):
                if i + h >= len(p): continue
                first = i >= free
                if first: free = i + h; fb[i] = f[i]
                gr = []
                for a, o in enumerate(off):
                    cell = (i - o) // h; gr.append(cell not in seen[a]); seen[a].add(cell)
                s = np.sign(f[i]); rows.append((c, day[i], s, abs(f[i]), abs(pos[i]) if pos[i] * s > 0 else 0., mv[i], mr[i], dr, drr, other, first, *gr))
            a = np.flatnonzero((f != 0) & np.isfinite(mv)); act.append(pd.DataFrame({"i": a, "day": day[a], "s": np.sign(f[a]), "w": np.abs(f[a]), "m": mv[a], "dr": dr}))
            if len(p) > h:   # no overlap: each bar's gain of all the bets still open (opened at the last h closes), whole moves only
                one_bar = np.diff(p) / p[:-1] - one; fa = np.where(np.isfinite(mv), f, 0.); roll = lambda z: (lambda C: C[1:] - np.concatenate([np.zeros(h), C[1:-h]]))(np.concatenate([[0.], np.cumsum(z)]))
                coh.append(pd.DataFrame({"day": day[1:], "bars": roll(fa)[:-1] * one_bar, "bets": roll(fb)[:-1] * one_bar}))
            if len(p) > 1: daily.append(pd.DataFrame({"day": day[:-1], "x": pos[:-1] * (np.diff(p) / p[:-1] - one)}))
    R = pd.DataFrame(rows, columns=["coin", "day", "s", "w", "pos", "m", "mr", "dr", "drr", "other", "first"] + [f"g{o}" for o in off]); D = pd.concat(daily).groupby("day").x.sum()
    F = R[R["first"]]
    def t(X, m="m", dr="dr", w="w", **k):
        x = X.s * (X[m] - (X[dr] if dr else 0)); return tt(x.to_numpy(float), (X[w] if w else X.s.abs()).to_numpy(float), X.day.to_numpy(), **k)
    grid = [t(R[R[f"g{o}"]])[1] for o in off]; M = t(F)
    A = pd.concat(act); bars = [t(A[A.i % h == o])[1] for o in off]
    K = pd.concat(coh).groupby("day")[["bars", "bets"]].sum(); K = K.mean() / K.std() * math.sqrt(len(K))
    return dict(open_bars=K.bars, open_bets=K.bets, bars_grid0=bars[0], bars_mid=np.median(bars), bars_low=min(bars), bars_high=max(bars), bars_all=t(A, lag=lag)[1], bars_cases0=int((A.i % h == 0).sum()), bets=len(R), cases=len(F), days=F.day.nunique(), cases_grid0=int(R["g0"].sum()), move=M[0], MAIN=M[1], alone=t(F, pool=False)[1], grid0=grid[0], grid_mid=np.median(grid), grid_low=min(grid), grid_high=max(grid),
                near_days=t(F, lag=lag)[1], every_bet=t(R, lag=lag)[1], equal=t(F, w=None)[1], position=t(F, w="pos")[1], no_drift=t(F, dr=None)[1], other_windows=t(F, dr="other")[1], rounded=t(F, m="mr", dr="drr")[1], no_pepe=t(F[F.coin != "PEPEUSD"])[1],
                held_daily=D.mean() / D.std() * math.sqrt(len(D)), long_share=(F.s > 0).mean(), missing_price=miss, far_price=far, double=double)

def job(a):
    k, folder, bar, h, who, tag = a
    try: return dict(key=k, bar=bar, h=h, who=who, record=tag, **measure(pathlib.Path(folder), bar, h))
    except Exception as e: return dict(key=k, bar=bar, h=h, who=who, record=tag, error=repr(e))

if __name__ == "__main__":
    q = pd.read_csv(sys.argv[1], usecols=["key", "h", "plan's answer, common", "group"]).sort_values("key"); q["g"] = q.group.astype(str).where(q.group.notna(), q.key)
    pop = sorted(q[q["plan's answer, common"] == "confirmed"].drop_duplicates("g").key); draw = set(random.Random(20261225).sample(pop, 40))
    P = {v: {b["key"] for b in json.loads((S / f"orchestration/combine/portfolios/{v}/portfolio.json").read_text())["books"]} for v in ("v8", "v28")}; hs = q.set_index("key").h; J = []
    for k in sorted(set(pop) | P["v8"] | P["v28"]):
        b = REG[k]; h = horizon(b); who = " ".join((["draw"] if k in draw else ["rest"] if k in pop else []) + [v for v in P if k in P[v]])
        if h is None or (k in hs.index and hs[k] != h): print("horizon", k, h, hs.get(k))
        if h is None: continue
        rel = pathlib.Path("04_backtest") / b["run"] / "common/backtests" / b["id"]; J.append((k, str(S / rel), b["bar"], h, who, "committed"))
    if len(sys.argv) > 2:
        have = {f"{p.parents[2].name}__{p.name}": p for p in pathlib.Path(sys.argv[2]).glob("04_backtest/*/common/backtests/*") if (p / "chart_bars.csv.gz").exists()}
        for k, p in sorted(have.items()):
            if k in REG:
                h = horizon(REG[k]); J += [(k, str(S / "04_backtest" / REG[k]["run"] / "common/backtests" / REG[k]["id"]), REG[k]["bar"], h, "pair", "committed"), (k, str(p), REG[k]["bar"], h, "pair", "complete")]
    print("books", len(pop), "jobs", len(J))
    with ProcessPoolExecutor(3) as ex: pd.DataFrame(list(ex.map(job, J))).to_csv(pathlib.Path(__file__).with_name("step5_days.csv"), index=False, float_format="%.5g")
