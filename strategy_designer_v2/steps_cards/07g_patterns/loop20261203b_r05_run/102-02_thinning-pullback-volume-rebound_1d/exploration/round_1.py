import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean 5-day return on grid over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        mu = np.mean(allr) if allr else np.nan
        sd = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"].replace(0, np.nan); hi = b["high"]; lo = b["low"]; o = b["open"]
            lr = np.log(c).diff()
            f = pd.DataFrame({
                "fwd": c.shift(-H) / c - 1,
                "dd10": c / c.rolling(10).max() - 1,
                "dd20": c / c.rolling(20).max() - 1,
                "r1": c.pct_change(1),
                "r3": c.pct_change(3),
                "r5": c.pct_change(5),
                "r20": c.pct_change(20),
                "r60": c.pct_change(60),
                "vol20": lr.rolling(20).std(),
                "vrel5": v.rolling(5).mean() / v.rolling(30).mean(),
                "vrel1": v / v.rolling(20).mean(),
                "range_rel": ((hi - lo) / c) / ((hi - lo) / c).rolling(20).mean(),
                "clv": ((c - lo) / (hi - lo)).where(hi > lo),
                "ma20dist": c / c.rolling(20).mean() - 1,
                "ma50dist": c / c.rolling(50).mean() - 1,
                "upshare10": (lr > 0).astype(float).rolling(10).mean(),
                "fc": b["forecast"],
                "fade": b.get("debug_info.components.vol_fade.post_pipeline_value"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
            })
            # pullback volume vs advance volume
            pos_hi = []
            vv = v.values; cc = c.values
            ratio = np.full(len(c), np.nan)
            for t in range(len(c)):
                if t < 20: continue
                win = cc[t-9:t+1]
                k = t - 9 + int(np.argmax(win))
                if k == t: ratio[t] = np.nan; continue
                pb = np.nanmean(vv[k+1:t+1])
                adv = np.nanmean(vv[max(0,k-9):k+1])
                ratio[t] = pb / adv if adv > 0 else np.nan
            f["pbvol_ratio"] = ratio
            f["vrs"] = f["fwd"] / f["r20"].abs()  # dummy not used
            f = f.iloc[np.arange(0, len(f), H)]
            f = f[f["rc"] & f["fwd"].notna()]
            f["ex"] = f["fwd"] - mu
            f["exz"] = f["ex"] / sd
            f["coin"] = coin; f["win"] = w
            rows.append(f)
    df = pd.concat(rows)
    out = {"n_rc_grid": len(df), "n_days": df["day"].nunique(),
           "mean_ex_all": df["ex"].mean(), "t_ex_all": df["ex"].mean() / (df["ex"].std() / np.sqrt(len(df)))}
    feats = ["dd10","dd20","r1","r3","r5","r20","r60","vol20","vrel5","vrel1","range_rel","clv","ma20dist","ma50dist","upshare10","pbvol_ratio","fade"]
    res = []
    for ft in feats:
        d = df[[ft, "ex", "day"]].dropna()
        if len(d) < 50: continue
        x = d[ft].rank(pct=True) - 0.5
        # day-clustered slope t
        X = np.column_stack([np.ones(len(d)), x.values]); y = d["ex"].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        V = XtXi @ (g.T @ g) @ XtXi
        G = g.shape[0]; V *= G/(G-1)
        q = pd.qcut(d[ft], 5, labels=False, duplicates="drop")
        m = d.groupby(q)["ex"].mean()
        res.append({"feat": ft, "n": len(d), "slope_t": beta[1]/np.sqrt(V[1,1]),
                    "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3], "q5": m.iloc[-1]})
    out["feature_quintiles"] = pd.DataFrame(res).set_index("feat").round(4)
    out["by_weekday"] = df.groupby("wd")["ex"].agg(["count","mean"]).round(4)
    out["by_coin"] = df.groupby("coin")["ex"].agg(["count","mean"]).round(4)
    out["by_window"] = df.groupby("win")["ex"].agg(["count","mean"]).round(4)
    pb = df[df["dd10"] < 0]
    out["pullback_vs_not"] = pd.DataFrame({"pb": pb["ex"].agg(["count","mean"]), "athigh": df[df["dd10"] >= 0]["ex"].agg(["count","mean"])}).round(4)
    return out
