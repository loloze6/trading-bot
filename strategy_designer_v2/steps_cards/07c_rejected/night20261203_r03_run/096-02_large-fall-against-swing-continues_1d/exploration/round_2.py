import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    H = [1, 2, 3, 5, 10, 15]
    for coin, wins in bars.items():
        nonover = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in H:
                idx = np.arange(0, n - h, h)
                nonover[h] += list(c[idx + h] / c[idx] - 1)
            r = pd.Series(c).pct_change()
            sd = r.shift(1).rolling(30, min_periods=20).std()
            z = r / sd
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            loc = (b["close"] - b["low"]) / rng
            wid = (b["high"] - b["low"]) / b["close"].shift(1) / sd
            r5 = pd.Series(c) / pd.Series(c).shift(5) - 1
            z5 = r5 / (sd * np.sqrt(5))
            for i in range(n):
                rec = {"coin": coin, "w": w, "pos": i, "day": str(b["timestamp"].iloc[i])[:10],
                       "z": z.iloc[i], "loc": loc.iloc[i], "wid": wid.iloc[i], "z5": z5.iloc[i],
                       "fc": b["forecast"].iloc[i],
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
    out = {}
    tab = {}
    groups = [("rc_up_z>=2_highclose", rc & (df.z >= 2) & (df["loc"] >= 0.75)),
              ("rc_up_z>=1.5", rc & (df.z >= 1.5)),
              ("rc_z<=-1.5", rc & (df.z <= -1.5)),
              ("rc_wide_lowclose_wid>=2", rc & (df.wid >= 2) & (df["loc"] <= 0.25)),
              ("rc_wide_anyclose_wid>=2.5", rc & (df.wid >= 2.5)),
              ("rc_z5<=-1.5", rc & (df.z5 <= -1.5)),
              ("rc_z5>=1.5", rc & (df.z5 >= 1.5)),
              ("rc_fc<0", rc & (df.fc < 0))]
    for name, m in groups:
        for h in [1, 3, 5, 10, 15]:
            tab[(name, h)] = stat(df[m], h)
    out["groups"] = pd.DataFrame(tab).T.round(3)
    s = df[rc].copy()
    s["zq"] = pd.qcut(s.z, 5, labels=False, duplicates="drop")
    out["rc_by_z_quintile_u_%"] = s.groupby("zq").agg(n=("z", "size"), zmean=("z", "mean"), u1=("u1", "mean"), u3=("u3", "mean"), u5=("u5", "mean"), u10=("u10", "mean")).assign(**{c: lambda x, c=c: x[c] * 100 for c in ["u1", "u3", "u5", "u10"]}).round(3)
    s["z5q"] = pd.qcut(s.z5, 5, labels=False, duplicates="drop")
    out["rc_by_z5_quintile_u_%"] = s.groupby("z5q").agg(n=("z", "size"), zmean=("z5", "mean"), u1=("u1", "mean"), u5=("u5", "mean"), u10=("u10", "mean")).assign(**{c: lambda x, c=c: x[c] * 100 for c in ["u1", "u5", "u10"]}).round(3)
    out["rc_corr_z_u"] = pd.Series({h: s[["z", f"u{h}"]].dropna().corr().iloc[0, 1] for h in H}).round(3)
    out["rc_corr_z5_u"] = pd.Series({h: s[["z5", f"u{h}"]].dropna().corr().iloc[0, 1] for h in H}).round(3)
    out["rc_days_by_coin"] = s.groupby("coin").size()
    return out
