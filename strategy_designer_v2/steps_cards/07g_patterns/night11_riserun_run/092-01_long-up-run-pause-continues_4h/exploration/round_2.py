def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    def clus(u, day):
        d = pd.Series(u).groupby(np.asarray(day)).sum(); D = len(d)
        m = np.mean(u); se = np.sqrt((d**2).sum()*D/(D-1))/len(u)
        return m, m/se, D
    rows = []; zrows = []; hrs = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True); cl = df["close"].values; n = len(cl)
            ts = pd.to_datetime(df["timestamp"])
            up = np.r_[False, cl[1:] > cl[:-1]]; dn = np.r_[False, cl[1:] < cl[:-1]]
            run = np.zeros(n, int)
            for i in range(1, n): run[i] = run[i-1]+1 if up[i] else 0
            r1 = np.r_[np.nan, cl[1:]/cl[:-1]-1]
            vol = pd.Series(r1).rolling(180, min_periods=60).std().values
            tr60 = pd.Series(cl).pct_change(360).values
            for H in (6, 18, 36):
                seen = set(); seen2 = set()
                for i in range(1, n-H):
                    cell = i//H; fr = cl[i+H]/cl[i]-1
                    if dn[i] and run[i-1] >= 1 and cell not in seen:
                        seen.add(cell)
                        rows.append(dict(c=c, H=H, L=run[i-1], fr=fr, tr=tr60[i], day=str(ts[i].date())))
                    z = r1[i]/vol[i] if vol[i] == vol[i] and vol[i] > 0 else np.nan
                    if z == z and cell not in seen2:
                        seen2.add(cell)
                        zrows.append(dict(c=c, H=H, z=z, fr=fr, tr=tr60[i], day=str(ts[i].date()), year=ts[i].year))
            for i in range(0, n-1):
                hrs.append((c, ts[i].hour, ts[i].year, cl[i+1]/cl[i]-1, tr60[i]))
    R = pd.DataFrame(rows); Z = pd.DataFrame(zrows)
    for D_ in (R, Z):
        D_["fr_ex"] = D_["fr"] - D_.groupby(["c", "H"])["fr"].transform("mean")
        D_["tq"] = pd.cut(D_["tr"], [-9, -0.1, 0.1, 99], labels=["falling", "choppy", "rising"])
    res = []
    for H in (6, 18, 36):
        for tq in ["all", "falling", "choppy", "rising"]:
            X = R[R.H == H] if tq == "all" else R[(R.H == H) & (R.tq == tq)]
            Lc = X["L"].clip(upper=8).values.astype(float)
            x = Lc - Lc.mean(); b = (x*X["fr_ex"].values).sum()/(x**2).sum()
            e = X["fr_ex"].values - X["fr_ex"].mean() - b*x
            sc = pd.Series(x*e).groupby(X["day"].values).sum()
            tb = b/np.sqrt((sc**2).sum())*(x**2).sum()
            lo = X[X.L <= 2]["fr_ex"].mean(); hi = X[X.L >= 4]["fr_ex"].mean()
            m, t, D = clus(X[X.L >= 4]["fr_ex"].values, X[X.L >= 4]["day"].values)
            res.append(dict(H=H, trend=tq, n=len(X), slope_per_bar=b, t_slope=tb, mean_L12=lo, mean_L4p=hi, t_L4p=t, days_L4p=D))
    out["uprun end: slope of excess return on run length"] = pd.DataFrame(res)
    Z["zq"] = Z.groupby("H")["z"].transform(lambda s: pd.qcut(s, 10, labels=False))
    zr = []
    for (H, q), g in Z.groupby(["H", "zq"]):
        m, t, D = clus(g["fr_ex"].values, g["day"].values)
        zr.append(dict(H=H, zdec=q, n=len(g), mean_z=g["z"].mean(), mean_ex=m, t=t, days=D, total=g["fr"].mean()))
    out["after 4h bar scaled by vol, decile -> excess return"] = pd.DataFrame(zr)
    g = Z[(Z.H == 6) & (Z.zq == 0)]
    out["lowest z decile, H=6, by trend"] = g.groupby("tq").apply(lambda s: pd.Series(dict(zip(["mean", "t", "days"], clus(s["fr_ex"].values, s["day"].values)))))
    out["lowest z decile, H=6, by year"] = g.groupby("year").apply(lambda s: pd.Series(dict(zip(["mean", "t", "days"], clus(s["fr_ex"].values, s["day"].values)))))
    Hh = pd.DataFrame(hrs, columns=["c", "hour", "year", "r", "tr"])
    Hh["is16"] = Hh.hour == 16
    out["16h bar minus other bars, by year"] = Hh.groupby("year").apply(lambda s: pd.Series(dict(diff=s[s.is16].r.mean()-s[~s.is16].r.mean(), n16=s.is16.sum())))
    return out
