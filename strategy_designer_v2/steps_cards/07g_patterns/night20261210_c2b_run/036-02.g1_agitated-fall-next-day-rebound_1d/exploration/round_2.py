import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            f["z1"] = r1 / sd30
            f["z2"] = c.pct_change(2) / (sd30 * np.sqrt(2))
            f["z3"] = c.pct_change(3) / (sd30 * np.sqrt(3))
            f["z5"] = c.pct_change(5) / (sd30 * np.sqrt(5))
            rng = (b["high"] - b["low"]).astype(float)
            f["clv"] = ((c - b["low"]) / rng.replace(0, np.nan))
            f["upcnt3"] = (r1 > 0).astype(float).rolling(3).sum()
            for h in (1, 2, 3, 5):
                f[f"fw{h}"] = c.shift(-h) / c - 1
                f[f"g{h}"] = (f["pos"] % h == 0)
            f["wd"] = f["ts"].dt.weekday
            f["yr"] = f["ts"].dt.year
            f["alloc"] = b["postRebalance_current_allocation"].astype(float)
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3, 5):
        g = A[A[f"g{h}"]]
        A[f"d{h}"] = A["coin"].map(g.groupby("coin")[f"fw{h}"].mean())
        A[f"x{h}"] = A[f"fw{h}"] - A[f"d{h}"]
    R = A[A["reg"] == "falling agitated"].copy()
    R["day"] = R["ts"].dt.floor("D")
    out = {}

    def reg(g, ft, x):
        g = g.dropna(subset=[ft, x])
        d = g.groupby("day").agg(x=(x, "mean"), v=(ft, "mean"))
        if len(d) < 15: return None
        sl = stats.linregress(d["v"], d["x"])
        tm = d["x"].mean() / d["x"].std() * np.sqrt(len(d))
        return {"n_days": len(d), "slope": sl.slope, "t_slope": sl.slope / sl.stderr, "mean_x": d["x"].mean(), "t_mean": tm}

    res = []
    for ft in ["z1", "z2", "z3", "z5"]:
        for sgn, cond in [("down", R[ft] < 0), ("up", R[ft] > 0)]:
            for h in (1, 2, 3, 5):
                g = R[cond & R[f"g{h}"]]
                r = reg(g, ft, f"x{h}")
                if r: res.append({"feat": ft, "side": sgn, "h": h, **r})
    out["signed split slopes"] = pd.DataFrame(res).round(4)

    # z1 down: next-day excess by bins of size
    g = R[R["z1"] < 0].dropna(subset=["x1", "x3"]).copy()
    g["bin"] = pd.cut(g["z1"], [-99, -2, -1.25, -0.75, -0.35, 0])
    out["after down day: by size bin"] = g.groupby("bin", observed=True).agg(n=("x1", "count"), x1=("x1", "mean"), x3=("x3", "mean")).round(4)
    g = R[R["z1"] > 0].dropna(subset=["x1"]).copy()
    g["bin"] = pd.cut(g["z1"], [0, 0.35, 0.75, 1.25, 2, 99])
    out["after up day: by size bin"] = g.groupby("bin", observed=True).agg(n=("x1", "count"), x1=("x1", "mean")).round(4)

    # z1 slope by coin and by year (all signs) h=1
    yy = []
    for key in ["coin", "yr"]:
        for k, gg in R.groupby(key):
            r = reg(gg, "z1", "x1")
            if r: yy.append({"by": key, "k": str(k), **r})
    out["z1 slope h1 by coin/year"] = pd.DataFrame(yy).round(4)

    # weekday stability: Fri and Sat x1 by year
    g = R[R["wd"].isin([4, 5])]
    out["fri/sat x1 by year"] = g.pivot_table(index="yr", columns="wd", values="x1", aggfunc=["mean", "count"]).round(4)

    # book: daily, in regime -> largest gains/losses context
    out["book alloc mean by z1 sign"] = R.groupby(np.sign(R["z1"]))["alloc"].mean().round(3)
    return out
