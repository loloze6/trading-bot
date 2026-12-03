def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 2, 3, 5, 10]
    rows = []
    drift = {}
    sd = {}
    for coin, wins in bars.items():
        for h in H:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(allr)
            sd[(coin, h)] = np.std(allr, ddof=1)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            vol = r1.rolling(20, min_periods=20).std()
            z = r1 / vol
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            cv = c.values
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not rc.iloc[i] or not np.isfinite(z.iloc[i]):
                        continue
                    fr = cv[i + h] / cv[i] - 1
                    rows.append(dict(coin=coin, win=w, year=yr.iloc[i], day=day.iloc[i], h=h,
                                     z=z.iloc[i], ex=fr - drift[(coin, h)], tot=fr,
                                     st=(fr - drift[(coin, h)]) / sd[(coin, h)]))
    R = pd.DataFrame(rows)

    def tclust(g):
        s = g.groupby("day")["ex"].sum()
        n = len(g)
        if len(s) < 3:
            return np.nan
        m = g["ex"].mean()
        se = np.sqrt(((s - g.groupby("day").size() * m) ** 2).sum()) / n
        return m / se if se > 0 else np.nan

    def summ(g):
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_ex=g["ex"].mean(),
                              mean_tot=g["tot"].mean(), strength=g["st"].mean(), t=tclust(g)))

    R["zbin"] = pd.cut(R["z"], [-np.inf, -1.5, -0.5, 0, 0.5, 1.5, np.inf])
    out = {}
    out["by_h_zbin"] = R.groupby(["h", "zbin"], observed=True).apply(summ)
    out["all_rc_by_h"] = R.groupby("h").apply(summ)
    up = R[R["z"] > 0]
    out["up_by_coin_h5"] = up[up.h == 5].groupby("coin").apply(summ)
    out["up_by_year_h5"] = up[up.h == 5].groupby("year").apply(summ)
    out["up_by_win_h5"] = up[up.h == 5].groupby("win").apply(summ)
    out["slope_ex_on_z"] = R.groupby("h").apply(lambda g: pd.Series(dict(
        slope=np.polyfit(g["z"], g["ex"], 1)[0], corr=g[["z", "ex"]].corr().iloc[0, 1], n=len(g))))
    return out
