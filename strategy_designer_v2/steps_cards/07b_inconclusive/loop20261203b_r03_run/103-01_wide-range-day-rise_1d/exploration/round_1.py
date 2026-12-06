import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            mr = rng.rolling(20, min_periods=20).mean()
            b["mult"] = rng / mr
            b["prev_close"] = b["close"].shift(1)
            b["up"] = (b["close"] > b["prev_close"]).astype(float)
            b.loc[b["prev_close"].isna(), "up"] = np.nan
            b["loc"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["ret1"] = b["close"].pct_change()
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin
            b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin", "win", "year", "pos", "mult", "up", "loc", "ret1", "f1", "f3", "f5", "f10", "inreg"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drifts over all windows on grids
    drift = {}
    for h in (1, 3, 5, 10):
        g = df[df["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    def ex(d, h):
        return d[f"f{h}"] - d["coin"].map(drift[h])
    reg = df[df["inreg"] & df["mult"].notna()].copy()
    out["regime bars by coin"] = reg.groupby("coin").size()
    # by horizon: correlation / slope of excess on mult, grid
    res = []
    for h in (1, 3, 5, 10):
        g = reg[(reg["pos"] % h == 0)].dropna(subset=[f"f{h}"]).copy()
        g["ex"] = ex(g, h)
        s = stats.linregress(g["mult"], g["ex"])
        q = pd.qcut(g["mult"], 3, labels=False)
        m = g.groupby(q)["ex"].mean()
        res.append({"h": h, "n": len(g), "slope": s.slope, "t": s.slope / s.stderr,
                    "ex_low3": m.iloc[0], "ex_mid3": m.iloc[1], "ex_high3": m.iloc[2], "mean_ex": g["ex"].mean()})
    out["by horizon"] = pd.DataFrame(res)
    g = reg[reg["pos"] % 5 == 0].dropna(subset=["f5"]).copy()
    g["ex"] = ex(g, 5)
    g["q"] = pd.qcut(g["mult"], 5, labels=False)
    out["h5 by mult quintile"] = g.groupby("q").agg(n=("ex", "size"), mult=("mult", "mean"), ex=("ex", "mean"), tot=("f5", "mean"))
    out["h5 by mult quintile x up"] = g.groupby(["q", "up"])["ex"].agg(["size", "mean"])
    g["locb"] = pd.cut(g["loc"], [-0.01, 0.33, 0.67, 1.01], labels=False)
    out["h5 wide(top2q) by close loc"] = g[g["q"] >= 3].groupby("locb")["ex"].agg(["size", "mean"])
    out["h5 by coin"] = g.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "ex": x["ex"].mean(),
        "slope": stats.linregress(x["mult"], x["ex"]).slope if len(x) > 5 else np.nan}))
    out["h5 by year"] = g.groupby("year").apply(lambda x: pd.Series({"n": len(x), "ex": x["ex"].mean(),
        "slope": stats.linregress(x["mult"], x["ex"]).slope if len(x) > 5 else np.nan}))
    # all-bars (overlapping-free) for more power: every bar, h5 dense by mult quintile, informative only
    d = reg.dropna(subset=["f5"]).copy(); d["ex"] = ex(d, 5)
    d["q"] = pd.qcut(d["mult"], 5, labels=False)
    out["all regime bars h5 by quintile (overlapping, info)"] = d.groupby("q")["ex"].agg(["size", "mean"])
    # regime vs outside: wide days outside regime
    o = df[~df["inreg"] & df["mult"].notna() & (df["pos"] % 5 == 0)].dropna(subset=["f5"]).copy()
    o["ex"] = ex(o, 5)
    s = stats.linregress(o["mult"], o["ex"])
    out["outside regime h5 slope,t,n"] = f"{s.slope:.4f}, {s.slope/s.stderr:.2f}, {len(o)}"
    # big down day in regime
    g["ret_q"] = pd.qcut(g["ret1"], 3, labels=False)
    out["h5 regime by day return tercile x wide"] = g.groupby(["ret_q", g["q"] >= 3])["ex"].agg(["size", "mean"])
    return out
