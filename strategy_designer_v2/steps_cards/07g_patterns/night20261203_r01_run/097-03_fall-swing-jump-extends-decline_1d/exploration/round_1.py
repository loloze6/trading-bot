import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 10
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd20 = r.rolling(20).std()
            f = pd.DataFrame({
                "r3z": (c / c.shift(3) - 1) / (sd20 * np.sqrt(3)),
                "r1z": r / sd20,
                "r10z": (c / c.shift(10) - 1) / (sd20 * np.sqrt(10)),
                "swing5_20": r.rolling(5).std() / sd20 - 1,
                "dd20high": c / c.rolling(20).max() - 1,
                "stretch50": c / c.rolling(50).mean() - 1,
                "vol_ratio": b["volume"] / b["volume"].rolling(20).mean(),
                "closeloc": (c - b["low"]) / (b["high"] - b["low"]),
                "range_z": ((b["high"] - b["low"]) / c) / sd20,
                "up_days10": (r > 0).rolling(10).sum(),
            })
            fwd = c.shift(-H) / c - 1
            f["xs_short"] = -(fwd - drift[coin])
            f["tot_short"] = -fwd
            f["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["coin"] = coin; f["w"] = w
            g = f.iloc[np.arange(0, len(f), H)]
            rows.append(g)
    G = pd.concat(rows)
    G = G[G["xs_short"].notna()]
    RA = G[G["ra"]]
    out = {}
    out["n_all_grid / n_ra_grid"] = f"{len(G)} / {len(RA)}; RA mean xs_short {RA.xs_short.mean():.4f} t {stats.ttest_1samp(RA.xs_short,0).statistic:.2f}"
    feats = ["r3z","r1z","r10z","swing5_20","dd20high","stretch50","vol_ratio","closeloc","range_z","up_days10"]
    res = []
    for ft in feats:
        d = RA[[ft,"xs_short"]].dropna()
        if len(d) < 20: continue
        rho, p = stats.spearmanr(d[ft], d["xs_short"])
        q = pd.qcut(d[ft].rank(method="first"), 5, labels=False)
        m = d.groupby(q)["xs_short"].mean()
        hi = d[q==4]["xs_short"]; lo = d[q==0]["xs_short"]
        tt = stats.ttest_ind(hi, lo, equal_var=False).statistic
        res.append([ft, len(d), round(rho,3), round(p,3)] + list(m.round(4)) + [round(tt,2)])
    out["RA features vs short excess 10d (quintiles Q1..Q5, t Q5-Q1)"] = pd.DataFrame(res, columns=["feat","n","rho","p","Q1","Q2","Q3","Q4","Q5","tQ5mQ1"])
    out["RA by coin"] = RA.groupby("coin")["xs_short"].agg(["count","mean"]).round(4)
    out["RA by year"] = RA.groupby("year")["xs_short"].agg(["count","mean"]).round(4)
    out["RA by weekday"] = RA.groupby("wd")["xs_short"].agg(["count","mean"]).round(4)
    # book daily
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"]=coin; d["w"]=w; dd.append(d)
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book daily by weekday"] = D.groupby("wd")["book_return"].agg(["count","mean"]).round(5)
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t)
    if T:
        T = pd.concat(T)
        T["dur_d"] = T["duration_minutes"]/1440
        out["trades"] = T.groupby(pd.cut(T["dur_d"],[0,3,10,20,1000]))["net_profit_loss_percent"].agg(["count","mean"]).round(3)
        out["trades by entry_forecast tercile"] = T.groupby(pd.qcut(T["entry_forecast"].rank(method="first"),3,labels=False))["net_profit_loss_percent"].agg(["count","mean"]).round(3)
    return out
