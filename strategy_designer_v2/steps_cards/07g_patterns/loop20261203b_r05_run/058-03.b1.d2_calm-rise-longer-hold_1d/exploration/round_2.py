def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            for s_, l_ in [(5,30),(10,40),(10,60),(20,60)]:
                b[f"vr{s_}_{l_}"] = lr.rolling(s_).std() / lr.rolling(l_).std()
            b["hi30"] = c / c.rolling(30, min_periods=20).max() - 1
            b["d20"] = c / c.rolling(20).mean() - 1
            for h in (5, 10, 15):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wnum"] = int(w[1:])
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["date"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["n1"] = c.shift(-1) / c - 1
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    for h in (5, 10, 15):
        drift = df[df["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift)
    def clus_slope_t(s, feat, y):
        x = (s[feat] - s[feat].mean()) / s[feat].std()
        yv = s[y]
        X = np.column_stack([np.ones(len(s)), x.values])
        beta = np.linalg.lstsq(X, yv.values, rcond=None)[0]
        e = yv.values - X @ beta
        sc = pd.DataFrame(X * e[:, None]).groupby(s["date"].values).sum().values
        G = len(sc)
        XtXi = np.linalg.inv(X.T @ X)
        V = XtXi @ (sc.T @ sc) @ XtXi * G / (G - 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), G
    res = {}
    feats = ["vr5_30", "vr10_40", "vr10_60", "vr20_60", "hi30", "d20"]
    tab = []
    for h in (5, 10, 15):
        for off in range(0, h, max(1, h // 3)):
            g = df[((df["pos"] - off) % h == 0) & df["rc"] & df[f"x{h}"].notna()]
            for f in feats:
                s = g[[f, f"x{h}", "date"]].dropna()
                if len(s) < 25: continue
                b_, t_, G = clus_slope_t(s, f, f"x{h}")
                tab.append([h, off, f, len(s), G, round(b_, 4), round(t_, 2)])
    res["slope_by_h_offset"] = pd.DataFrame(tab, columns=["h","off","feat","n","dates","slope_per_sd","t_clus"]).pivot_table(index=["feat","h"], columns="off", values="t_clus").round(2)
    # vr10_40 at h10 grid offset 0: by coin and early/late windows
    g = df[(df["pos"] % 10 == 0) & df["rc"] & df["x10"].notna()].dropna(subset=["vr10_40"])
    g = g.assign(half=np.where(g["wnum"] <= 12, "w<=12", "w>12"))
    out = []
    for key, s in list(g.groupby("coin")) + list(g.groupby("half")):
        if len(s) < 8: continue
        out.append([key, len(s), round(stats.spearmanr(s["vr10_40"], s["x10"]).correlation, 3)])
    res["vr10_40_h10_spearman_by_coin_half"] = pd.DataFrame(out, columns=["grp","n","spearman"])
    q = pd.qcut(g["vr10_40"].rank(method="first"), 3, labels=False)
    res["vr10_40_h10_terciles"] = g.groupby(q).agg(n=("x10","count"), vr=("vr10_40","mean"), x10=("x10","mean"), f10=("f10","mean")).round(4)
    # correlation of vr with hi30 / d20 in rc
    r = df[df["rc"]][["vr10_40","hi30","d20"]].dropna()
    res["feat_corr_rc"] = r.corr(method="spearman").round(3)
    # weekday next-day, rc vs not rc
    d = df[df["n1"].notna()]
    res["next1_wd_rc"] = d[d["rc"]].groupby("wd")["n1"].agg(["count","mean"]).round(4)
    res["next1_wd_notrc"] = d[~d["rc"]].groupby("wd")["n1"].agg(["count","mean"]).round(4)
    return res
