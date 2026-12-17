def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            lo = df["low"].values; c = df["close"].values; n = len(c)
            sw = np.zeros(n, bool)
            for i in range(2, n - 2):
                if lo[i] <= lo[i-2:i+3].min():
                    sw[i] = True
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").astype("int64").values
            for t in range(90, n):
                if not (c[t] < c[t-5]):
                    continue
                js = np.where(sw[t-90:t-1])[0] + t - 90
                js = js[js <= t - 2]
                if len(js) == 0:
                    continue
                d = np.abs(lo[js] / c[t] - 1)
                touches = int((d <= 0.02).sum())
                if touches < 1:
                    continue
                lvl = lo[js][d <= 0.02].min()
                r = {"coin": coin, "w": w, "t": t, "touches": touches,
                     "drop5": c[t] / c[t-5] - 1, "trend": df["regime_trend"].iloc[t],
                     "agit": df["regime_agitation"].iloc[t], "year": yr[t], "day": day[t],
                     "fc": df["forecast"].iloc[t]}
                for h in H:
                    if t + h < n:
                        r[f"r{h}"] = c[t+h] / c[t] - 1
                        r[f"u{h}"] = r[f"r{h}"] - drift[(coin, h)]
                        r[f"cell{h}"] = t // h
                # break: close below level*0.98 within next 5 bars
                if t + 5 < n:
                    r["broke5"] = float((c[t+1:t+6] < lvl * 0.98).any())
                rows.append(r)
    D = pd.DataFrame(rows)

    def stat(sub, h):
        s = sub.dropna(subset=[f"u{h}"])
        s = s.sort_values("t").groupby(["coin", "w", f"cell{h}"]).head(1)
        if len(s) < 5:
            return pd.Series({"n": len(s)})
        m = s[f"u{h}"].mean()
        g = (s[f"u{h}"] - m).groupby(s["day"]).sum()
        G = len(g)
        se = np.sqrt(G / (G - 1) * (g ** 2).sum()) / len(s) if G > 1 else np.nan
        return pd.Series({"n": len(s), "days": G, "mean_unusual_long": m, "t": m / se,
                          "mean_total": s[f"r{h}"].mean(),
                          "share_up": (s[f"r{h}"] > 0).mean()})

    out = {}
    base = D[(D.touches >= 3)]
    out["falling_touch3_by_h"] = pd.DataFrame({h: stat(base[base.trend == "falling"], h) for h in H}).T
    out["all_regimes_touch3_by_h"] = pd.DataFrame({h: stat(base, h) for h in H}).T
    out["by_trend_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in base.groupby("trend")}).T
    out["by_trend_agit_h5"] = pd.DataFrame({f"{a}_{b}": stat(g, 5) for (a, b), g in base.groupby(["trend", "agit"])}).T
    D["tb"] = pd.cut(D.touches, [0, 1, 2, 3, 4, 100], labels=["1", "2", "3", "4", "5+"])
    F = D[D.trend == "falling"]
    out["falling_by_touches_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in F.groupby("tb")}).T
    out["falling_by_touches_h10"] = pd.DataFrame({k: stat(g, 10) for k, g in F.groupby("tb")}).T
    out["all_by_touches_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in D.groupby("tb")}).T
    out["break_rate_by_touches_falling"] = F.groupby("tb")["broke5"].agg(["mean", "count"])
    fb = base[base.trend == "falling"].copy()
    fb["dq"] = pd.qcut(fb.drop5, 3, labels=["sharp", "mid", "mild"])
    out["falling_t3_by_drop_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in fb.groupby("dq")}).T
    out["falling_t3_by_drop_h10"] = pd.DataFrame({k: stat(g, 10) for k, g in fb.groupby("dq")}).T
    out["falling_t3_by_coin_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in fb.groupby("coin")}).T
    out["falling_t3_by_year_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in fb.groupby("year")}).T
    out["falling_t3_by_agit_h10"] = pd.DataFrame({k: stat(g, 10) for k, g in fb.groupby("agit")}).T
    return out
