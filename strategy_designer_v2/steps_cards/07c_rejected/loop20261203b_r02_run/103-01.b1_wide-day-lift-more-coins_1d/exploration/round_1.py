def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs)) if rs else (np.nan, np.nan)
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            rng = (df["high"] - df["low"]).values
            mr = pd.Series(rng).rolling(20).mean().values
            ratio = rng / mr - 1
            o = df["open"].values
            loc = (df["close"] - df["low"]) / (df["high"] - df["low"]).replace(0, np.nan)
            dayret = c / o - 1
            ret20 = pd.Series(c).pct_change(20).values
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            for h in H:
                for i in range(0, len(c) - h, h):
                    if not reg.iloc[i] or np.isnan(ratio[i]):
                        continue
                    m, s = drift[(coin, h)]
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, year=yr[i], h=h, ratio=ratio[i],
                                     loc=loc.iloc[i], dayret=dayret[i], ret20=ret20[i],
                                     ex=r - m, z=(r - m) / s, fc=df["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        n = len(g)
        return pd.Series({"n": n, "mean_ex%": 100 * g.ex.mean(),
                          "t": g.ex.mean() / (g.ex.std() / np.sqrt(n)) if n > 2 else np.nan,
                          "mean_z": g.z.mean()})
    d["rq"] = d.groupby("h")["ratio"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["by_h_rangequintile"] = d.groupby(["h", "rq"]).apply(summ).reset_index()
    out["spearman_ratio_by_h"] = d.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g.ratio, g.ex), index=["rho", "p"]))
    d5 = d[d.h == 5].copy()
    d5["wide"] = d5.ratio > 0
    d5["up"] = d5.dayret > 0
    out["h5_wide_x_dir"] = d5.groupby(["wide", "up"]).apply(summ)
    d5["locq"] = pd.cut(d5["loc"], [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["h5_wide_x_closeloc"] = d5.groupby(["wide", "locq"]).apply(summ)
    d5["r20s"] = np.sign(d5.ret20)
    out["h5_wide_x_ret20sign"] = d5.groupby(["wide", "r20s"]).apply(summ)
    out["h5_by_coin_wide"] = d5.groupby(["coin", "wide"]).apply(summ)
    out["h5_by_year_wide"] = d5.groupby(["year", "wide"]).apply(summ)
    d10 = d[d.h == 10].copy()
    d10["wide"] = d10.ratio > 0
    d10["locq"] = pd.cut(d10["loc"], [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["h10_wide_x_closeloc"] = d10.groupby(["wide", "locq"]).apply(summ)
    out["spearman_loc_by_h"] = d.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["loc"], g.ex, nan_policy="omit"), index=["rho", "p"]))
    out["spearman_ret20_by_h"] = d.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["ret20"], g.ex, nan_policy="omit"), index=["rho", "p"]))
    return out
