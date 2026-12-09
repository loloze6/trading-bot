def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    grid = {h: {} for h in (1,2,3,4,5,7)}
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            c = b["close"].values
            for h in grid:
                idx = np.arange(0, len(b)-h, h)
                grid[h].setdefault(coin, []).extend((c[idx+h]/c[idx]-1).tolist())
            raw = b.get("debug_info.components.wkday_vol.last_history_value")
            for i in range(len(b)):
                if ts[i].day != 1: continue
                d = {"coin": coin, "win": w, "year": ts[i].year, "fc": b["forecast"].iloc[i],
                     "raw": raw.iloc[i] if raw is not None else np.nan,
                     "trend": b["regime_trend"].iloc[i], "date": ts[i].normalize(),
                     "r0": c[i]/c[i-1]-1 if i >= 1 else np.nan}
                for h in grid:
                    d[f"r{h}"] = c[i+h]/c[i]-1 if i+h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    for h in grid:
        m = {k: np.mean(v) for k, v in grid[h].items()}
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(m)
    def cl_slope(x, y, dates):
        s = pd.DataFrame({"x": x, "y": y, "d": dates}).dropna()
        xd = s["x"] - s["x"].mean()
        b = (xd*(s["y"]-s["y"].mean())).sum()/(xd**2).sum()
        res = s["y"] - s["y"].mean() - b*xd
        g = (xd*res).groupby(s["d"]).sum()
        G = len(g)
        se = np.sqrt((g**2).sum()*G/(G-1))/(xd**2).sum()
        return b, b/se, len(s), G
    out = {}
    hz = []
    for h in grid:
        b, t, n, G = cl_slope(df["fc"], df[f"x{h}"], df["date"])
        b2, t2, _, _ = cl_slope(np.log(df["raw"]), df[f"x{h}"], df["date"])
        q = df["fc"].rank(method="first")
        k = len(df)//3
        top = df.loc[q > len(df)-k, f"x{h}"].mean(); bot = df.loc[q <= k, f"x{h}"].mean()
        hz.append({"h": h, "n": n, "dates": G, "slope_t_cl": t, "logratio_slope_t_cl": t2,
                   "top-bot%": 100*(top-bot)})
    out["horizons_clustered"] = pd.DataFrame(hz)
    b, t, n, G = cl_slope(df["fc"], df["r0"], df["date"])
    out["day0_same_bar_return_vs_fc_t"] = t
    df["half"] = np.where(df["year"] <= 2019, "early", "late")
    rr = []
    for hf, s in df.groupby("half"):
        for h in (2, 5):
            b, t, n, G = cl_slope(s["fc"], s[f"x{h}"], s["date"])
            rr.append({"half": hf, "h": h, "n": n, "t": t})
    out["by_half"] = pd.DataFrame(rr)
    rr = []
    for tr, s in df.groupby("trend"):
        for h in (2, 5):
            if len(s) < 20: continue
            b, t, n, G = cl_slope(s["fc"], s[f"x{h}"], s["date"])
            rr.append({"trend": tr, "h": h, "n": n, "t": t})
    out["by_trend"] = pd.DataFrame(rr)
    return out
