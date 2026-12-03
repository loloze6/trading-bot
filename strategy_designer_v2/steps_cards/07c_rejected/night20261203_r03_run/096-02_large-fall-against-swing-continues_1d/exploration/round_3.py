import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    H = [1, 3, 5, 10, 15, 20]
    for coin, wins in bars.items():
        nonover = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in H:
                idx = np.arange(0, n - h, h)
                nonover[h] += list(c[idx + h] / c[idx] - 1)
            cs = pd.Series(c)
            r = cs.pct_change()
            sd = r.shift(1).rolling(30, min_periods=20).std()
            z = r / sd
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            loc = (b["close"] - b["low"]) / rng
            z5 = (cs / cs.shift(5) - 1) / (sd * np.sqrt(5))
            z10 = (cs / cs.shift(10) - 1) / (sd * np.sqrt(10))
            for i in range(n):
                rec = {"coin": coin, "w": w, "pos": i, "day": str(b["timestamp"].iloc[i])[:10],
                       "z": z.iloc[i], "loc": loc.iloc[i], "z5": z5.iloc[i], "z10": z10.iloc[i],
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i]}
                for h in H:
                    rec[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
        drift[coin] = {h: np.mean(nonover[h]) for h in H}
    df = pd.DataFrame(rows)
    for h in H:
        df[f"u{h}"] = -(df[f"f{h}"] - df["coin"].map(lambda k: drift[k][h]))
    def stat(sub, h):
        sub = sub.dropna(subset=[f"u{h}"]).copy()
        sub["cell"] = sub["pos"] // h
        sub = sub.sort_values("pos").groupby(["coin", "w", "cell"]).head(1)
        if len(sub) < 3:
            return pd.Series({"n": len(sub)})
        m = sub[f"u{h}"].mean()
        dev = (sub[f"u{h}"] - m).groupby(sub["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(sub)
        return pd.Series({"n": len(sub), "days": dev.size, "mean_short_unusual_%": 100 * m,
                          "t": m / se if se > 0 else np.nan})
    rc = (df.trend == "rising") & (df.agit == "calm")
    ra = (df.trend == "rising") & (df.agit == "agitated")
    tab = {}
    groups = [("rc_z5<=-1", rc & (df.z5 <= -1)),
              ("rc_z10<=-1", rc & (df.z10 <= -1)),
              ("rc_z10<=-1.5", rc & (df.z10 <= -1.5)),
              ("ra_z5<=-1", ra & (df.z5 <= -1)),
              ("ra_z10<=-1", ra & (df.z10 <= -1)),
              ("rc_z<=-1.5", rc & (df.z <= -1.5)),
              ("ra_z<=-1.5", ra & (df.z <= -1.5))]
    for name, m in groups:
        for h in [3, 10, 15, 20]:
            tab[(name, h)] = stat(df[m], h)
    out = {"groups": pd.DataFrame(tab).T.round(3)}
    s = df[rc & (df.z10 < 0)].copy()
    out["rc_neg_z10_corr_u"] = pd.Series({h: s[["z10", f"u{h}"]].dropna().corr().iloc[0, 1] for h in H}).round(3)
    s2 = df[rc & (df.z5 < 0)].copy()
    out["rc_neg_z5_corr_u"] = pd.Series({h: s2[["z5", f"u{h}"]].dropna().corr().iloc[0, 1] for h in H}).round(3)
    g = df[rc & (df.z10 <= -1)].copy()
    out["rc_z10<=-1_by_coin_u15_%"] = g.groupby("coin").agg(n=("z", "size"), u3=("u3", "mean"), u15=("u15", "mean")).assign(u3=lambda x: x.u3 * 100, u15=lambda x: x.u15 * 100).round(2)
    out["rc_z10<=-1_by_year_u15_%"] = g.assign(y=g.day.str[:4]).groupby("y").agg(n=("z", "size"), u15=("u15", "mean")).assign(u15=lambda x: x.u15 * 100).round(2)
    return out
