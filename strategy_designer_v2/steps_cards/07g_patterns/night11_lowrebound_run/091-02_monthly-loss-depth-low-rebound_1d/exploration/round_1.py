import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            low30 = c.rolling(30, min_periods=30).min()
            dist = (c / low30 - 1) * 100
            prevlow = c.shift(1).rolling(29, min_periods=29).min()
            newlow = (c < prevlow).astype(float)
            r30 = (c / c.shift(30) - 1) * 100
            r7 = (c / c.shift(7) - 1) * 100
            r1 = (c / c.shift(1) - 1) * 100
            r60 = (c / c.shift(60) - 1) * 100
            dr = c.pct_change()
            vol30 = dr.rolling(30, min_periods=20).std() * 100
            rng = (h - l) / c * 100
            clv = (c - l) / (h - l).replace(0, np.nan)
            vrel = b["volume"].astype(float) / b["volume"].astype(float).rolling(30, min_periods=20).mean()
            fwd5 = c.shift(-5) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            idx = np.arange(0, len(b), 5)
            for i in idx:
                if np.isnan(fwd5.iloc[i]): continue
                rows.append(dict(coin=coin, w=w, i=i, f5=fwd5.iloc[i], f1=fwd1.iloc[i],
                                 dist=dist.iloc[i], newlow=newlow.iloc[i], r30=r30.iloc[i], r7=r7.iloc[i],
                                 r1=r1.iloc[i], r60=r60.iloc[i], vol=vol30.iloc[i], rng=rng.iloc[i],
                                 clv=clv.iloc[i], vrel=vrel.iloc[i], wd=ts.iloc[i].dayofweek,
                                 yr=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                 fc=b["forecast"].iloc[i], reg=b["regime"].iloc[i]))
    df = pd.DataFrame(rows)
    drift = df.groupby("coin")["f5"].mean()
    df["ex"] = (df["f5"] - df["coin"].map(drift)) * 100
    # vol rank within coin
    df["volrank"] = df.groupby("coin")["vol"].rank(pct=True)
    df["rngrel"] = df["rng"] / df["vol"]

    def tab(col, bins=None, q=None, sub=None):
        d = df if sub is None else df[sub]
        d = d.dropna(subset=[col, "ex"])
        if q is not None:
            g = pd.qcut(d[col], q, duplicates="drop")
        elif bins is not None:
            g = pd.cut(d[col], bins)
        else:
            g = d[col]
        def f(x):
            n = len(x); m = x.mean(); s = x.std()
            return pd.Series({"n": n, "mean_ex%": round(m, 3), "t": round(m / (s / np.sqrt(n)), 2) if n > 2 else np.nan})
        return d.groupby(g, observed=True)["ex"].apply(f).unstack()

    out = {}
    out["by_dist"] = tab("dist", bins=[-0.1, 0.001, 2, 5, 10, 20, 40, 1000])
    out["by_r30_all"] = tab("r30", q=6)
    near = df["dist"] <= 5
    out["by_r30_near_low"] = tab("r30", q=5, sub=near)
    out["by_r7"] = tab("r7", q=6)
    out["by_r1"] = tab("r1", q=8)
    out["by_r60"] = tab("r60", q=6)
    out["by_volrank"] = tab("volrank", q=5)
    out["by_clv"] = tab("clv", q=5)
    out["by_rngrel"] = tab("rngrel", q=5)
    out["by_vrel"] = tab("vrel", q=5)
    out["by_vrel_near_low"] = tab("vrel", q=4, sub=near)
    out["by_clv_near_low"] = tab("clv", q=4, sub=near)
    out["by_wd"] = tab("wd")
    out["by_year"] = tab("yr")
    out["by_window"] = tab("w")
    out["by_coin"] = tab("coin")
    # book daily
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w; bd.append(d)
    bd = pd.concat(bd)
    out["book_by_coin"] = bd.groupby("coin")[["book_return", "coin_return"]].mean() * 100
    out["book_by_window"] = bd.groupby("w")[["book_return", "coin_return"]].mean() * 100
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): t = t.copy(); t["coin"] = coin; tr.append(t)
    tr = pd.concat(tr)
    tr["dur_d"] = tr["duration_minutes"] / 1440
    out["trades_summary"] = pd.Series({"n": len(tr), "mean_net%": tr["net_profit_loss_percent"].mean(),
                                       "median_dur_d": tr["dur_d"].median(),
                                       "win_share": (tr["net_profit_loss_percent"] > 0).mean()})
    out["trades_by_dur"] = tr.groupby(pd.cut(tr["dur_d"], [0, 5, 7, 10, 20, 400]), observed=True)["net_profit_loss_percent"].agg(["count", "mean"])
    out["trades_by_entry_fc"] = tr.groupby(pd.qcut(tr["entry_forecast"], 4, duplicates="drop"), observed=True)["net_profit_loss_percent"].agg(["count", "mean"])
    return out
