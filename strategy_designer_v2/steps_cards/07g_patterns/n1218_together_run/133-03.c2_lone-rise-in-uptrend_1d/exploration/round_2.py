def explore(data):
    import pandas as pd, numpy as np
    def tday(df, col):
        s = df.groupby("day")[col].sum()
        D = len(s)
        if D < 3 or s.std(ddof=1) == 0:
            return pd.Series({"n": len(df), "days": D, "mean": df[col].mean(), "t": np.nan})
        return pd.Series({"n": len(df), "days": D, "mean": df[col].mean(),
                          "t": s.mean() / (s.std(ddof=1) / np.sqrt(D))})
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            O = b[[k for k in b.columns if k.startswith("other_close_")]].astype(float)
            r1 = c.pct_change(); o1 = O.pct_change().mean(axis=1)
            r3 = c / c.shift(3) - 1; o3 = (O / O.shift(3) - 1).mean(axis=1)
            vol20 = r1.rolling(20).std()
            vlvl = vol20 / vol20.rolling(120, min_periods=40).median()
            for h in (1, 3, 10):
                fwd = c.shift(-h) / c - 1
                ofwd = (O.shift(-h) / O - 1).mean(axis=1)
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({
                    "coin": coin, "win": w, "h": h,
                    "day": b["timestamp"].iloc[idx].astype(str).str[:10].values,
                    "rel3": (r3 - o3).iloc[idx].values, "relz": ((r1 - o1) / vol20).iloc[idx].values,
                    "z1": (r1 / vol20).iloc[idx].values, "vlvl": vlvl.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values, "relfwd": (fwd - ofwd).iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values}))
    df = pd.concat(rows).dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["unus"] = df["fwd"] - df["drift"]
    out = {}
    g1 = df[df.h == 1].copy()
    g1["wd"] = pd.to_datetime(g1["day"]).dt.weekday
    out["h1 weekday unusual, day-clustered"] = g1.groupby("wd").apply(lambda x: tday(x, "unus"))
    g1["half"] = np.where(g1["win"].str[1:].astype(int) <= 9, "w1-9", "w10-18")
    out["h1 weekend (Fri+Sat) vs rest by half"] = g1.groupby(["half", g1["wd"].isin([4, 5])]).apply(lambda x: tday(x, "unus"))
    for h in (3, 10):
        g = df[(df.h == h)].dropna(subset=["rel3", "relfwd"])
        out[f"h{h} relative 3d move quintile -> relative fwd"] = g.groupby(pd.qcut(g["rel3"], 5)).apply(lambda x: tday(x, "relfwd"))
        gz = df[(df.h == h)].dropna(subset=["z1"])
        out[f"h{h} own 1d z quintile -> unusual"] = gz.groupby(pd.qcut(gz["z1"], 5)).apply(lambda x: tday(x, "unus"))
        gv = df[(df.h == h)].dropna(subset=["vlvl"])
        out[f"h{h} vol level tercile -> unusual"] = gv.groupby(pd.qcut(gv["vlvl"], 3)).apply(lambda x: tday(x, "unus"))
    # book around its largest days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.reset_index(drop=True).copy()
            d["prev_coin"] = d["coin_return"].shift(1)
            d["prev3"] = d["close"] / d["close"].shift(4) - 1
            dd.append(d.assign(coin=coin))
    D = pd.concat(dd).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    q = D["book_return"].quantile([0.05, 0.95])
    D["grp"] = np.where(D.book_return <= q.iloc[0], "worst5", np.where(D.book_return >= q.iloc[1], "best5", "mid"))
    out["book extreme days: prior coin moves"] = D.groupby("grp")[["prev_coin", "prev3", "coin_return"]].mean()
    return out
