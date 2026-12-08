import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            lr = np.r_[np.nan, np.diff(np.log(c))]
            ts = pd.to_datetime(b["timestamp"])
            for t in range(28, n):
                seg = lr[t-27:t+1]
                net = np.nansum(seg)
                s = np.sort(seg)
                top3 = s[-3:][s[-3:] > 0].sum()
                bot3 = s[:3][s[:3] < 0].sum()
                rec = {"coin": coin, "win": w, "wn": int(w[1:]), "pos": t, "day": ts.iloc[t].floor("D"),
                       "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                       "ret28": np.exp(net) - 1,
                       "upshare": min(top3 / net, 1.0) if net > 0 else np.nan,
                       "dnshare": min(bot3 / net, 1.0) if net < 0 else np.nan}
                for h in (5, 14, 28):
                    rec[f"f{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                    rec[f"g{h}"] = (t % h == 0)
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in (5, 14, 28):
        d = df[df[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        df[f"u{h}"] = df[f"f{h}"] - df["coin"].map(d)
    def tday(sub, col):
        x = sub[[col, "day"]].dropna()
        if len(x) < 5: return pd.Series({"n": len(x), "days": np.nan, "mean": np.nan, "t": np.nan})
        m = x[col].mean()
        dv = (x[col] - m).groupby(x["day"]).sum()
        nd = len(dv)
        se = np.sqrt((dv**2).sum() * nd/(nd-1)) / len(x)
        return pd.Series({"n": len(x), "days": nd, "mean": m, "t": m/se})
    out = {}
    up = df[(df["ret28"] > 0)]
    dn = df[(df["ret28"] < 0)]
    rows2 = {}
    for h in (5, 14, 28):
        for ag in ("calm", "agitated", "unknown"):
            rows2[f"up_h{h}_{ag}"] = tday(up[up[f"g{h}"] & (up["agit"] == ag)], f"u{h}")
            rows2[f"dn_h{h}_{ag}"] = tday(dn[dn[f"g{h}"] & (dn["agit"] == ag)], f"u{h}")
    out["after rise/fall by agitation, per-day t"] = pd.DataFrame(rows2).T
    # in calm, graded by upshare and by ret28
    r = {}
    for ag in ("calm", "agitated"):
        g = up[up["g14"] & (up["agit"] == ag)].copy()
        g["t3"] = pd.qcut(g["upshare"].rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
        g["r3"] = pd.qcut(g["ret28"].rank(method="first"), 3, labels=["small", "midr", "large"])
        for q in ["smooth", "mid", "jumpy"]:
            r[f"{ag}_share_{q}"] = tday(g[g["t3"] == q], "u14")
        for q in ["small", "midr", "large"]:
            r[f"{ag}_rise_{q}"] = tday(g[g["r3"] == q], "u14")
        r[f"{ag}_spearman_ret28_u14"] = pd.Series({"n": len(g), "days": np.nan, "mean": stats.spearmanr(g["ret28"], g["u14"], nan_policy="omit")[0], "t": np.nan})
        r[f"{ag}_spearman_share_u14"] = pd.Series({"n": len(g), "days": np.nan, "mean": stats.spearmanr(g["upshare"], g["u14"], nan_policy="omit")[0], "t": np.nan})
    out["after rise h14 graded inside agitation"] = pd.DataFrame(r).T
    # calm after rise: by window halves and by coin, trend
    g = up[up["g14"] & (up["agit"] == "calm")].copy()
    g["half"] = np.where(g["wn"] <= 9, "w1-w9", "w10-w18")
    out["calm after rise h14 by window half"] = g.groupby("half").apply(lambda s: tday(s, "u14"))
    out["calm after rise h14 by trend"] = g.groupby("trend").apply(lambda s: tday(s, "u14"))
    out["calm after rise h14 by coin"] = g.groupby("coin").apply(lambda s: tday(s, "u14"))
    # all 28-day returns, calm: signed continuation (both sides) h14
    a = df[df["g14"] & (df["agit"] == "calm")].copy()
    a["cont"] = np.sign(a["ret28"]) * a["u14"]
    a["r5"] = pd.qcut(a["ret28"].rank(method="first"), 5, labels=["q1", "q2", "q3", "q4", "q5"])
    out["calm h14 unusual move by ret28 quintile"] = a.groupby("r5").apply(lambda s: tday(s, "u14"))
    a2 = df[df["g14"] & (df["agit"] == "agitated")].copy()
    a2["r5"] = pd.qcut(a2["ret28"].rank(method="first"), 5, labels=["q1", "q2", "q3", "q4", "q5"])
    out["agitated h14 unusual move by ret28 quintile"] = a2.groupby("r5").apply(lambda s: tday(s, "u14"))
    # jumpy falls h5 by agitation
    d5 = dn[dn["g5"]].copy()
    d5["t3"] = pd.qcut(d5["dnshare"].rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
    out["after fall h5 share tercile x agit"] = d5.groupby(["agit", "t3"]).apply(lambda s: tday(s, "u5"))
    return out
