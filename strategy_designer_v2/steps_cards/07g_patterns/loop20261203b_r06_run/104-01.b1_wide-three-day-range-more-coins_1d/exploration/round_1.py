import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 5
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            for i in range(0, n - H, H):
                rs.append(c[i + H] / c[i] - 1)
        allret[coin] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            hi, lo, cl, op = b["high"], b["low"], b["close"], b["open"]
            rng = hi - lo
            b["rr3"] = (hi.rolling(3).max() - lo.rolling(3).min()) / rng.rolling(20).mean()
            b["rr1"] = rng / rng.rolling(20).mean()
            b["clv3"] = (cl - lo.rolling(3).min()) / (hi.rolling(3).max() - lo.rolling(3).min())
            b["clv1"] = (cl - lo) / rng
            b["r1"] = cl.pct_change()
            b["r3"] = cl.pct_change(3)
            b["r10"] = cl.pct_change(10)
            b["r20"] = cl.pct_change(20)
            b["dhi20"] = cl / hi.rolling(20).max() - 1
            b["dlo20"] = cl / lo.rolling(20).min() - 1
            b["vr"] = rng.rolling(5).mean() / rng.rolling(20).mean()
            b["volu"] = b["volume"] / b["volume"].rolling(20).mean()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fwd"] = cl.shift(-H) / cl - 1
            b["fwd1"] = cl.shift(-1) / cl - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(n)
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["alloc"] = b["postRebalance_current_allocation"]
            b["gain"] = b["alloc"] * b["fwd1"]
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    df["mu"] = df["coin"].map(allret)
    df["ex"] = df["fwd"] - df["mu"]
    reg = df[df["inreg"]]
    out = {}
    out["regime bar counts by coin"] = reg.groupby("coin").size()
    feats = ["forecast", "rr3", "rr1", "clv3", "clv1", "r1", "r3", "r10", "r20", "dhi20", "dlo20", "vr", "volu"]
    summ = []
    for off in [0]:
        g = reg[(reg["pos"] - off) % H == 0].dropna(subset=["ex"])
        for f in feats:
            gg = g.dropna(subset=[f])
            if len(gg) < 50: continue
            q = pd.qcut(gg[f].rank(method="first"), 5, labels=False)
            m = gg.groupby(q)["ex"].mean()
            x = gg[f] - gg[f].mean()
            slope = (x * gg["ex"]).sum() / (x ** 2).sum()
            res = gg["ex"] - gg["ex"].mean() - slope * x
            s = (x * res).groupby(gg["day"]).sum()
            G = len(s)
            se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (x ** 2).sum()
            top, bot = gg[q == 4]["ex"], gg[q == 0]["ex"]
            summ.append({"feat": f, "n": len(gg), "days": G, "slope_t_cl": slope / se,
                         "spearman": stats.spearmanr(gg[f], gg["ex"])[0],
                         "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3], "q5": m.iloc[4],
                         "t_q5_q1": stats.ttest_ind(top, bot, equal_var=False)[0]})
    out["grid features vs 5d excess (in regime)"] = pd.DataFrame(summ).round(4)
    # robustness across offsets for spearman
    rob = {}
    for f in feats:
        vals = []
        for off in range(H):
            g = reg[(reg["pos"] - off) % H == 0].dropna(subset=["ex", f])
            vals.append(stats.spearmanr(g[f], g["ex"])[0])
        rob[f] = vals
    out["spearman by grid offset"] = pd.DataFrame(rob, index=[f"off{o}" for o in range(H)]).T.round(3)
    g = reg[reg["pos"] % H == 0].dropna(subset=["ex"])
    out["weekday 5d excess"] = g.groupby("wd")["ex"].agg(["mean", "count"]).round(4)
    out["year 5d excess"] = g.groupby("yr")["ex"].agg(["mean", "count"]).round(4)
    out["coin 5d excess"] = g.groupby("coin")["ex"].agg(["mean", "count"]).round(4)
    # 1-day: book gain by weekday in regime
    r1 = reg.dropna(subset=["fwd1"])
    out["in-regime next-day return by weekday"] = r1.groupby("wd")["fwd1"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(4)
    out["book gain per bar mean"] = float(r1["gain"].mean())
    out["mean alloc in regime"] = float(reg["alloc"].mean())
    return out
