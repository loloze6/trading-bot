def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 18
    bars = data["bars"]
    # coin drift / usual move on non-overlapping grid
    drift = {}; usual = {}
    for c in bars:
        rs = []
        for w, df in bars[c].items():
            cl = df["close"].values
            for i in range(0, len(cl) - H, H):
                rs.append(cl[i + H] / cl[i] - 1)
        drift[c] = np.mean(rs); usual[c] = np.std(rs, ddof=1)
    cases = []; bar1 = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            cl = df["close"].values; n = len(cl)
            ts = pd.to_datetime(df["timestamp"])
            up = np.r_[False, cl[1:] > cl[:-1]]
            dn = np.r_[False, cl[1:] < cl[:-1]]
            run = np.zeros(n, int); drun = np.zeros(n, int)
            for i in range(1, n):
                run[i] = run[i - 1] + 1 if up[i] else 0
                drun[i] = drun[i - 1] + 1 if dn[i] else 0
            r1 = np.r_[np.nan, cl[1:] / cl[:-1] - 1]
            vol = pd.Series(r1).rolling(180, min_periods=60).std().values
            volrank = pd.Series(vol).rolling(720, min_periods=180).rank(pct=True).values
            tr60 = pd.Series(cl).pct_change(360).values
            seen_up = set(); seen_dn = set()
            for i in range(1, n - H):
                cell = i // H
                kind = None
                if dn[i] and run[i - 1] >= 1 and cell not in seen_up:
                    seen_up.add(cell); kind = "uprun_end"; L = run[i - 1]
                    gain = cl[i - 1] / cl[i - 1 - L] - 1
                elif up[i] and drun[i - 1] >= 1 and cell not in seen_dn:
                    seen_dn.add(cell); kind = "dnrun_end"; L = drun[i - 1]
                    gain = cl[i - 1] / cl[i - 1 - L] - 1
                if kind:
                    fr = cl[i + H] / cl[i] - 1
                    cases.append(dict(coin=c, w=w, kind=kind, L=L, gain=gain,
                        lastbar=r1[i], u=fr - drift[c], s=(fr - drift[c]) / usual[c],
                        day=str(ts[i].date()) + c[:0], hour=ts[i].hour, wd=ts[i].weekday(),
                        year=ts[i].year, volrank=volrank[i], tr60=tr60[i],
                        alloc=df["postRebalance_current_allocation"].iloc[i]))
            g = np.arange(0, n - 1)
            bar1.append(pd.DataFrame(dict(coin=c, r=cl[1:] / cl[:-1] - 1, hour=ts[:-1].dt.hour.values,
                                          wd=ts[:-1].dt.weekday.values, prev=r1[:-1], volrank=volrank[:-1])))
    C = pd.DataFrame(cases)
    def summ(g):
        d = g.groupby("day")["u"].sum()
        D = len(d); m = g["u"].mean()
        se = np.sqrt((d ** 2).sum() * D / (D - 1)) / len(g) if D > 1 else np.nan
        return pd.Series(dict(n=len(g), days=D, mean_u=m, t_day=m / se if se else np.nan, strength=g["s"].mean()))
    out = {}
    for k in ["uprun_end", "dnrun_end"]:
        X = C[C.kind == k].copy()
        X["Lb"] = X["L"].clip(upper=7)
        out[k + " by run length"] = X.groupby("Lb").apply(summ)
        X["gq"] = X.groupby("Lb")["gain"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False) if len(s) > 10 else 0)
        out[k + " by L x gain tercile within L (mean_u)"] = X.pivot_table(index="Lb", columns="gq", values="u", aggfunc="mean")
        X["vq"] = pd.qcut(X["volrank"], 3, labels=False)
        out[k + " by vol tercile"] = X.dropna(subset=["vq"]).groupby("vq").apply(summ)
        X["tq"] = pd.cut(X["tr60"], [-9, -0.1, 0.1, 99], labels=["falling", "choppy", "rising"])
        out[k + " by trend60"] = X.dropna(subset=["tq"]).groupby("tq").apply(summ)
        out[k + " by year"] = X.groupby("year").apply(summ)
        X["lq"] = pd.qcut(X["lastbar"], 5, labels=False)
        out[k + " by size of breaking bar quintile"] = X.groupby("lq").apply(summ)
    B = pd.concat(bar1).dropna()
    out["1bar by hour"] = B.groupby("hour")["r"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    out["1bar by weekday"] = B.groupby("wd")["r"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    B["pq"] = pd.qcut(B["prev"], 10, labels=False)
    out["1bar next by prev decile"] = B.groupby("pq")["r"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    return out
