def explore(data):
    import numpy as np, pandas as pd
    H = [24, 48]
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = (np.mean(rs), np.std(rs))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            v = b["volume"].astype(float)
            sv = v.rolling(24).sum()
            top2 = v.rolling(24).apply(lambda x: np.sort(x)[-2:].sum(), raw=True)
            share = (top2 / sv).values
            vrel = (sv / sv.rolling(720, min_periods=240).mean()).values
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(24, len(c) - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, share=share[i], vrel=vrel[i],
                                     r24=c[i]/c[i-24]-1, fwd=c[i+h]/c[i]-1,
                                     day=ts.iloc[i].floor("D"), year=ts.iloc[i].year,
                                     trend=b["regime_trend"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["share", "r24", "fwd"])
    df["dr"] = [drift[(a, h)][0] for a, h in zip(df.coin, df.h)]
    df["sd"] = [drift[(a, h)][1] for a, h in zip(df.coin, df.h)]
    df["cont"] = np.sign(df.r24) * (df.fwd - df.dr)
    df["absz"] = df.r24.abs() / (df.sd * np.sqrt(24 / df.h))

    def tcl(g):
        m = g["cont"].mean()
        d = g.groupby("day")["cont"].apply(lambda x: (x - m).sum())
        G = len(d)
        se = np.sqrt((d**2).sum() * G / (G - 1)) / len(g) if G > 1 else np.nan
        return pd.Series(dict(n=len(g), days=G, mean_cont_pct=100*m, t=m/se if se else np.nan))

    def reg(d):
        d = d.dropna(subset=["vrel"])
        sh = d.share - d.share.mean()
        X = np.column_stack([np.ones(len(d)), sh, d.absz, np.log(d.vrel)])
        y = (d.cont / d.sd).values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        # day-clustered se
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((4, 4))
        for _, idx in d.reset_index(drop=True).groupby("day").groups.items():
            s = (X[idx] * res[idx][:, None]).sum(0)
            meat += np.outer(s, s)
        se = np.sqrt(np.diag(XtXi @ meat @ XtXi))
        return pd.DataFrame(dict(beta=beta, t=beta/se), index=["const", "share", "absz", "logvrel"])

    out = {}
    for h in H:
        d = df[df.h == h].copy()
        d["dirn"] = np.where(d.r24 > 0, "up", "down")
        d["shq"] = pd.qcut(d.share, 5, labels=["q1", "q2", "q3", "q4", "q5"])
        out[f"h{h}_dir_x_share_quintile"] = d.groupby(["dirn", "shq"]).apply(tcl)
        out[f"h{h}_down_reg_cont"] = reg(d[d.dirn == "down"])
        out[f"h{h}_up_reg_cont"] = reg(d[d.dirn == "up"])
    d = df[df.h == 48].copy()
    d["dirn"] = np.where(d.r24 > 0, "up", "down")
    hi = d.share >= d.share.quantile(0.75)
    out["h48_down_topQ_by_year"] = d[hi & (d.dirn == "down")].groupby("year").apply(tcl)
    out["h48_down_topQ_by_trend"] = d[hi & (d.dirn == "down")].groupby("trend").apply(tcl)
    return out
