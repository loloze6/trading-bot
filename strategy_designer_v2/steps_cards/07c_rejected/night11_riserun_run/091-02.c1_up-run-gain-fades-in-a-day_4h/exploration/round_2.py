import pandas as pd, numpy as np

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            up = (r1 > 0)
            grp = (~up).cumsum()
            runlen = up.groupby(grp).cumsum().where(up, 0)
            base = pd.Series(np.where(up & (runlen == 1), c.shift(1), np.nan)).ffill()
            gain = (c / base - 1).where(up, 0)
            usual = r1.abs().rolling(180, min_periods=45).mean()
            gain_u = gain / usual
            trend = c / c.shift(360) - 1
            dvol = r1.rolling(180).std()
            agit = dvol.rolling(2190, min_periods=360).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            fc = b["forecast"].astype(float)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            h = 6
            fwd = c.shift(-h) / c - 1
            grid = (np.arange(len(c)) % h == 0)
            d = pd.DataFrame({"coin": coin, "w": w, "fwd": fwd, "grid": grid, "runlen": runlen,
                              "gain_u": gain_u, "gain": gain, "trend": trend, "agit": agit,
                              "fc": fc, "day": day, "yr": yr, "up": up})
            rows.append(d[d.grid & d.fwd.notna()])
    D = pd.concat(rows, ignore_index=True)
    D["drift"] = D.groupby("coin").fwd.transform("mean")
    D["ex"] = D.fwd - D.drift
    F = D[D.up & (D.trend < -0.10) & D.gain_u.notna()].copy()

    def clus_slope(s, x):
        X = np.column_stack([np.ones(len(x)), x.values])
        y = s.values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(F.loc[s.index, "day"].values).sum().values
        V = XtXi @ (g.T @ g) @ XtXi
        return pd.Series({"n": len(y), "slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1])})

    def tday(s):
        m = s.mean(); n = len(s)
        dev = (s - m).groupby(F.loc[s.index, "day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "mean_ex_%": 100 * m, "t": m / se})

    out = {}
    out["slopes_falling_h6"] = pd.DataFrame({
        "on_gain_u": clus_slope(F.ex, F.gain_u),
        "on_gain_raw": clus_slope(F.ex, F.gain),
        "on_runlen": clus_slope(F.ex, F.runlen.astype(float)),
        "on_absfc_where_fc<0": clus_slope(F.ex[F.fc < 0], -F.fc[F.fc < 0]),
    }).T
    out["share_fc_neg_and_corr"] = pd.Series({
        "share_fc<0": (F.fc < 0).mean(),
        "corr_absfc_gain_u": np.corrcoef(-F.fc[F.fc < 0], F.gain_u[F.fc < 0])[0, 1],
    })
    F["gq"] = pd.qcut(F.gain_u.rank(method="first"), 5, labels=False)
    F["half"] = np.where(F.w.str[1:].astype(int) <= 9, "w1-9", "w10-18")
    out["gq_by_half"] = F.groupby(["half", "gq"]).ex.apply(tday).unstack()
    F["ag"] = np.where(F.agit > 0.5, "agitated", np.where(F.agit.notna(), "calm", "na"))
    out["gq_by_agitation"] = F.groupby(["ag", "gq"]).ex.apply(tday).unstack()
    F["fq"] = np.where(F.fc < 0, pd.qcut((-F.fc).rank(method="first"), 5, labels=False).astype(str), "fc0")
    out["by_absfc_quint"] = F.groupby("fq").ex.apply(tday).unstack()
    F["tq"] = pd.cut(F.trend, [-1, -0.4, -0.25, -0.1])
    out["topgain_by_trend_depth"] = F[F.gq >= 3].groupby("tq").ex.apply(tday).unstack()
    out["topgain_by_year"] = F[F.gq == 4].groupby("yr").ex.apply(tday).unstack()
    return out
