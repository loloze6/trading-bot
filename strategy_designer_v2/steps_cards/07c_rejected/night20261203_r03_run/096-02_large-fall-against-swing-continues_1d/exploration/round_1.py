import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    H = [1, 2, 3, 5, 10]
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
            for i in range(n):
                rec = {"coin": coin, "w": w, "pos": i, "day": str(b["timestamp"].iloc[i])[:10],
                       "z": z.iloc[i], "loc": loc.iloc[i],
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i]}
                for h in H:
                    rec[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
        drift[coin] = {h: np.mean(nonover[h]) for h in H}
    df = pd.DataFrame(rows)
    for h in H:
        df[f"u{h}"] = -(df[f"f{h}"] - df["coin"].map(lambda k: drift[k][h]))  # short direction
    def stat(sub, h):
        sub = sub.dropna(subset=[f"u{h}"]).copy()
        sub["cell"] = sub["pos"] // h
        sub = sub.sort_values("pos").groupby(["coin", "w", "cell"]).head(1)
        if len(sub) < 3:
            return pd.Series({"n": len(sub)})
        d = sub.groupby("day")[f"u{h}"].sum()
        m = sub[f"u{h}"].mean()
        se = np.sqrt((( d - d.size * 0 ) ** 0).sum()) if False else None
        # clustered se of mean
        dev = (sub[f"u{h}"] - m).groupby(sub["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(sub)
        return pd.Series({"n": len(sub), "days": d.size, "mean_short_unusual_%": 100 * m,
                          "t": m / se if se > 0 else np.nan, "hit_short": (sub[f"f{h}"] < 0).mean()})
    out = {}
    rc = (df.trend == "rising") & (df.agit == "calm")
    ra = (df.trend == "rising") & (df.agit == "agitated")
    sit = (df.z <= -2) & (df["loc"] <= 0.25)
    tab = {}
    for name, m in [("rc_shock", rc & sit), ("rc_all", rc), ("ra_shock", ra & sit),
                    ("all_shock", sit), ("rc_z-1to-2_lowclose", rc & (df.z <= -1) & (df.z > -2) & (df["loc"] <= 0.25)),
                    ("rc_z<=-2_anyloc", rc & (df.z <= -2)), ("rc_z<=-3", rc & (df.z <= -3)),
                    ("rc_z-2to-3_low", rc & sit & (df.z > -3)), ("rc_z>=+2_highclose", rc & (df.z >= 2) & (df["loc"] >= 0.75))]:
        for h in H:
            s = stat(df[m], h)
            tab[(name, h)] = s
    out["by_group_horizon"] = pd.DataFrame(tab).T.round(3)
    # by coin and window, rc shock, h=5 and h=1
    sub = df[rc & sit]
    out["rc_shock_by_coin"] = sub.groupby("coin").agg(n=("z", "size"), u1=("u1", "mean"), u3=("u3", "mean"), u5=("u5", "mean"), u10=("u10", "mean")).mul([1, 100, 100, 100, 100]).round(2)
    out["rc_shock_by_window"] = sub.groupby("w").agg(n=("z", "size"), u1=("u1", "mean"), u5=("u5", "mean")).round(4)
    out["rc_shock_by_year"] = sub.assign(y=sub.day.str[:4]).groupby("y").agg(n=("z", "size"), u1=("u1", "mean"), u5=("u5", "mean"), u10=("u10", "mean")).round(4)
    out["corr_z_u_rc_shock"] = pd.Series({h: sub[["z", f"u{h}"]].dropna().corr().iloc[0, 1] for h in H}).round(3)
    return out
