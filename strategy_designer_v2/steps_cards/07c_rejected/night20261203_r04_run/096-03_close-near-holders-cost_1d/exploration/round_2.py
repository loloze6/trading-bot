def explore(data):
    import numpy as np, pandas as pd
    allrows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            raw = b.get("debug_info.components.vwap_near.last_history_value")
            for h in [3, 5, 10, 20]:
                for i in range(0, n - h, h):
                    allrows.append(dict(coin=coin, win=w, h=h, i=i, ret=c[i + h] / c[i] - 1,
                                        trend=b.loc[i, "regime_trend"], ag=b.loc[i, "regime_agitation"],
                                        raw=(raw.iloc[i] if raw is not None else np.nan),
                                        past5=(c[i] / c[i - 5] - 1) if i >= 5 else np.nan,
                                        past10=(c[i] / c[i - 10] - 1) if i >= 10 else np.nan,
                                        day=pd.Timestamp(b.loc[i, "timestamp"]).normalize(),
                                        year=pd.Timestamp(b.loc[i, "timestamp"]).year))
    df = pd.DataFrame(allrows)
    drift = df.groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["short_ex"] = -(df["ret"] - df["drift"])
    df["short_tot"] = -df["ret"]
    fc = df[(df.trend == "falling") & (df.ag == "calm")].copy()
    fc["D"] = np.where(fc.raw > 0, 1 / fc.raw - 1, np.nan)
    fc = fc.dropna(subset=["D"])
    out = {}

    def clslope(g, x, y):
        g = g.dropna(subset=[x, y])
        if len(g) < 10:
            return pd.Series(dict(n=len(g), days=np.nan, slope=np.nan, t=np.nan))
        X = g[x].values; Y = g[y].values
        xm = X - X.mean()
        b1 = (xm * (Y - Y.mean())).sum() / (xm ** 2).sum()
        a = Y.mean() - b1 * X.mean()
        res = Y - a - b1 * X
        s = pd.Series(xm * res).groupby(g["day"].values).sum()
        se = np.sqrt((s ** 2).sum()) / (xm ** 2).sum()
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), slope=b1, t=b1 / se))

    def cmean(g, y):
        s = g.groupby("day")[y].apply(lambda v: (v - g[y].mean()).sum())
        m = g[y].mean()
        se = np.sqrt((s ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean=m, t=m / se, mean_tot=g["short_tot"].mean()))

    out["slope_shortex_on_D_pct_by_h"] = fc.groupby("h").apply(lambda g: clslope(g, "D", "short_ex"))
    out["slope_shorttot_on_D_pct_by_h"] = fc.groupby("h").apply(lambda g: clslope(g, "D", "short_tot"))
    for h in [5, 10]:
        g = fc[fc.h == h].copy()
        g["Dh"] = np.where(g.D > g.D.median(), "far", "near")
        out[f"h{h}_far_near_by_window_counts_mean"] = g.groupby(["win", "Dh"])["short_ex"].agg(["count", "mean"]).unstack()
        out[f"h{h}_slope_by_coin"] = g.groupby("coin").apply(lambda x: clslope(x, "D", "short_ex"))
        out[f"h{h}_slope_by_year"] = g.groupby("year").apply(lambda x: clslope(x, "D", "short_ex"))
        g["rally"] = np.where(g.past5 > 0, "past5_up", "past5_down")
        out[f"h{h}_by_rally_and_D"] = g.groupby(["rally", "Dh"]).apply(lambda x: cmean(x, "short_ex"))
        out[f"h{h}_slope_D_within_rally"] = g.groupby("rally").apply(lambda x: clslope(x, "D", "short_ex"))
    # agitated falling for contrast
    fa = df[(df.trend == "falling") & (df.ag == "agitated")].copy()
    fa["D"] = np.where(fa.raw > 0, 1 / fa.raw - 1, np.nan)
    out["falling_agitated_raw_present_share"] = float(fa["raw"].notna().mean()) if len(fa) else np.nan
    return out
