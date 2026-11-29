import numpy as np, pandas as pd

def explore(data):
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(b)
            if n < 30: continue
            s = pd.Series(c)
            r1 = s.pct_change(1).values
            vol20 = pd.Series(r1).rolling(20).std().values
            ret3 = s.pct_change(3).values; ret5 = s.pct_change(5).values; ret10 = s.pct_change(10).values
            hi = b["high"].values; lo = b["low"].values
            rng = hi - lo
            loc = np.where(rng > 0, (hi - c) / np.where(rng > 0, rng, 1), np.nan)
            fwd = np.full(n, np.nan); fwd[:n-H] = c[H:] / c[:n-H] - 1
            reg = b["regime"].astype(str).values
            ts = pd.to_datetime(b["timestamp"])
            vq = pd.Series(vol20).rank(pct=True).values
            for i in range(0, n, H):
                rows.append(dict(coin=coin, w=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                 z3=ret3[i]/(vol20[i]*np.sqrt(3)) if vol20[i]>0 else np.nan,
                                 z5=ret5[i]/(vol20[i]*np.sqrt(5)) if vol20[i]>0 else np.nan,
                                 z10=ret10[i]/(vol20[i]*np.sqrt(10)) if vol20[i]>0 else np.nan,
                                 loc=loc[i], r1=r1[i], vq=vq[i], fwd=fwd[i], falling=(reg[i] != "chop")))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    df["ufwd"] = df["fwd"] - df["coin"].map(df.groupby("coin")["fwd"].mean())
    df["u"] = df["ufwd"] / df["coin"].map(df.groupby("coin")["fwd"].std())

    def slope_t(g, x):
        g = g.dropna(subset=[x, "u"])
        g = g[np.isfinite(g[x])]
        xx = (g[x] - g[x].mean()); beta = (xx * g["u"]).sum() / (xx**2).sum()
        res = g["u"] - g["u"].mean() - beta * xx
        sc = (xx * res).groupby(g["day"]).sum()
        se = np.sqrt((sc**2).sum()) / (xx**2).sum()
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), beta=beta, t=beta/se,
                              corr=np.corrcoef(g[x], g["u"])[0,1]))
    out = {}
    tab = []
    for nm, sub in [("falling", df[df.falling]), ("notfalling", df[~df.falling]), ("all", df)]:
        for x in ["z3", "z5", "z10"]:
            r = slope_t(sub, x); r["set"] = nm; r["x"] = x; tab.append(r)
    out["slope_on_past_z"] = pd.DataFrame(tab)
    F = df[df.falling].copy()
    out["falling_z5_by_window"] = F.groupby("w").apply(lambda g: slope_t(g, "z5") if len(g) > 15 else None).dropna(how="all")
    out["falling_z5_by_year"] = F.groupby("year").apply(lambda g: slope_t(g, "z5") if len(g) > 15 else None)
    out["falling_z5_by_coin"] = F.groupby("coin").apply(lambda g: slope_t(g, "z5") if len(g) > 15 else None)
    F["volhalf"] = np.where(F["vq"] > 0.5, "highvol", "lowvol")
    out["falling_z5_by_volhalf"] = F.groupby("volhalf").apply(lambda g: slope_t(g, "z5"))
    # falling: sign split
    F["z5s"] = np.where(F["z5"] < 0, "past5_down", "past5_up")
    def summ(g):
        d = g.groupby("day")["ufwd"].sum()
        return pd.Series(dict(n=len(g), days=len(d), mean_u=g["ufwd"].mean(), strength=g["u"].mean(),
                              t=d.mean()/(d.std(ddof=1)/np.sqrt(len(d)))))
    out["falling_past5_sign"] = F.groupby("z5s").apply(summ)
    # book: trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tt = t.copy(); tt["coin"] = coin; tr.append(tt)
    T = pd.concat(tr)
    T["fq"] = pd.qcut(T["entry_forecast"], 4, labels=False, duplicates="drop")
    out["trades_by_entry_forecast_q"] = T.groupby("fq")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    return out
