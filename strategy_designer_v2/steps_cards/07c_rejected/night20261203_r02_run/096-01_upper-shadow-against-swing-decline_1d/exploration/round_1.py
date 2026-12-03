import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    H = [1, 3, 5, 10]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rs) if rs else np.nan, np.std(rs) if rs else np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, hi, lo, c = b["open"], b["high"], b["low"], b["close"]
            rng = (hi - lo).rolling(30, min_periods=20).mean()
            us = (hi - np.maximum(o, c)) / rng
            ls = (np.minimum(o, c) - lo) / rng
            body = (c - o) / rng
            clpos = (c - lo) / (hi - lo).replace(0, np.nan)
            r5 = c / c.shift(5) - 1
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for i in range(n):
                if not cc.iloc[i] or np.isnan(us.iloc[i]):
                    continue
                d = {"coin": coin, "win": w, "i": i, "us": us.iloc[i], "ls": ls.iloc[i], "body": body.iloc[i],
                     "clpos": clpos.iloc[i], "r5": r5.iloc[i], "year": ts.iloc[i].year,
                     "above_ma": np.nan}
                for h in H:
                    if i + h < n:
                        d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)][0]
                    else:
                        d[f"f{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n_choppycalm_days_by_coin"] = df.groupby("coin").size()
    # correlation of shadow with forward unusual return per horizon (grid per h)
    res = []
    for h in H:
        g = df[(df["i"] % h == 0)].dropna(subset=[f"f{h}"])
        q = pd.qcut(g["us"].rank(method="first"), 4, labels=False)
        m = g.groupby(q)[f"f{h}"].agg(["mean", "count"])
        rho, p = stats.spearmanr(g["us"], g[f"f{h}"])
        top = g[q == 3][f"f{h}"]; bot = g[q == 0][f"f{h}"]
        t = stats.ttest_ind(top, bot, equal_var=False)[0]
        res.append({"h": h, "n": len(g), "q1": m["mean"].iloc[0], "q2": m["mean"].iloc[1], "q3": m["mean"].iloc[2],
                    "q4": m["mean"].iloc[3], "rho": rho, "t_q4_minus_q1": t,
                    "allmean": g[f"f{h}"].mean(), "t_all": g[f"f{h}"].mean() / (g[f"f{h}"].std() / np.sqrt(len(g)))})
    out["shadow_quartiles_by_h(unusual,long-signed)"] = pd.DataFrame(res)
    # other features at h=3 and h=5
    feat = []
    for h in [3, 5]:
        g = df[(df["i"] % h == 0)].dropna(subset=[f"f{h}", "ls", "body", "clpos", "r5"])
        for f in ["ls", "body", "clpos", "r5"]:
            rho, p = stats.spearmanr(g[f], g[f"f{h}"])
            q = pd.qcut(g[f].rank(method="first"), 4, labels=False)
            m = g.groupby(q)[f"f{h}"].mean()
            feat.append({"h": h, "feat": f, "rho": rho, "p": p, "q1": m.iloc[0], "q4": m.iloc[3], "n": len(g)})
    out["other_features"] = pd.DataFrame(feat)
    # by coin and year at h=3, top-half shadow
    g = df[(df["i"] % 3 == 0)].dropna(subset=["f3"])
    g = g.assign(top=g["us"] > g["us"].median())
    out["h3_by_coin_tophalf_vs_bottom"] = g.groupby(["coin", "top"])["f3"].agg(["mean", "count"]).unstack()
    out["h3_by_year_tophalf_vs_bottom"] = g.groupby(["year", "top"])["f3"].agg(["mean", "count"]).unstack()
    # interaction shadow x close position (red vs green day)
    g = g.assign(red=g["body"] < 0)
    out["h3_shadow_x_red"] = g.groupby(["red", "top"])["f3"].agg(["mean", "count", "std"]).reset_index()
    g5 = df[(df["i"] % 5 == 0)].dropna(subset=["f5", "r5"])
    g5 = g5.assign(top=g5["us"] > g5["us"].median(), up5=g5["r5"] > 0)
    out["h5_shadow_x_prior5d"] = g5.groupby(["up5", "top"])["f5"].agg(["mean", "count", "std"]).reset_index()
    return out
