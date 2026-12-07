import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allret.append((c.shift(-1)/c - 1).dropna())
        mu = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "nxt": c.shift(-1)/c - 1,
                "mu": mu,
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "ret20": c/c.shift(20) - 1,
                "up20": (r > 0).astype(float).rolling(20).mean(),
                "vr": r.rolling(20).std() / r.shift(20).rolling(365, min_periods=100).std(),
                "f5": c.shift(-5)/c - 1, "f10": c.shift(-10)/c - 1, "f20": c.shift(-20)/c - 1,
                "i": np.arange(len(b)),
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.reg & D.nxt.notna()].copy()
    R["gain"] = R.pos * R.nxt
    R["mkt"] = R.pos * R.mu
    R["timing"] = R.gain - R.mkt
    R["day"] = R.ts.dt.floor("D")
    day = R.groupby("day").agg(book=("gain", "mean"), hold=("nxt", "mean"),
                               mkt=("mkt", "mean"), timing=("timing", "mean"), pos=("pos", "mean"))
    out["book decomposition (daily means, regime days)"] = pd.DataFrame({
        "mean": day.mean(), "t": day.mean() / (day.std() / np.sqrt(len(day))), "n": len(day)})
    R["year"] = R.ts.dt.year
    tot = R.gain.sum()
    out["by coin"] = R.groupby("coin").agg(days=("gain", "size"), sum_gain=("gain", "sum"),
        mean_pos=("pos", "mean"), mean_nxt=("nxt", "mean"), mkt=("mkt", "sum"), timing=("timing", "sum"))
    out["by window"] = R.groupby("win").agg(days=("gain", "size"), sum_gain=("gain", "sum"),
        mean_pos=("pos", "mean"), mean_nxt=("nxt", "mean"), timing=("timing", "sum"))
    out["by year"] = R.groupby("year").agg(days=("gain", "size"), sum_gain=("gain", "sum"),
        mean_pos=("pos", "mean"), mean_nxt=("nxt", "mean"), timing=("timing", "sum"))
    # concentration: top days
    g = R.groupby("day").gain.sum().sort_values(ascending=False)
    out["share of total gain from top 10 / 30 days"] = f"{g.head(10).sum()/tot:.2f} / {g.head(30).sum()/tot:.2f}; total {tot:.3f}"
    # grid tests of features vs forward returns in regime
    res = {}
    G = D[(D.i % 10 == 0) & D.reg].copy()
    for h in ["f5", "f10", "f20"]:
        for f in ["fc", "ret20", "up20", "vr"]:
            x = G[[f, h, "coin"]].dropna()
            x[h] = x[h] - x.groupby("coin")[h].transform("mean")
            if len(x) > 20:
                s = stats.linregress(x[f], x[h])
                res[(h, f)] = {"slope": s.slope, "t": s.slope / s.stderr, "n": len(x),
                               "corr": s.rvalue}
    out["grid (step 10) regressions, demeaned per coin"] = pd.DataFrame(res).T
    # mean forward return in regime by position quintile vs flat
    G2 = D[D.reg].copy()
    G2["held"] = G2.pos > 0.01
    out["regime days: held vs flat next-day / 10d return"] = G2.groupby("held").agg(
        n=("nxt", "size"), nxt=("nxt", "mean"), f10=("f10", "mean"), ret20=("ret20", "mean"),
        up20=("up20", "mean"), vr=("vr", "mean"))
    return out
