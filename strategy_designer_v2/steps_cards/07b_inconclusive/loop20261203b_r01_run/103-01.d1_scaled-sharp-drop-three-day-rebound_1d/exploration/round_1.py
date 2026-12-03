import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # coin drift per horizon over all windows (non-overlapping grid)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20, min_periods=20).mean()
            sf = r1 / mabs
            z = (sf - sf.rolling(60, min_periods=20).mean()) / sf.rolling(60, min_periods=20).std()
            low_loc = (df["close"] - df["low"]) / (df["high"] - df["low"]).replace(0, np.nan)
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            n = len(df)
            for i in range(n):
                d = {"coin": coin, "w": w, "pos": i, "sf": sf.iloc[i], "z": z.iloc[i],
                     "loc": low_loc.iloc[i], "reg": bool(reg.iloc[i]),
                     "fc": df["forecast"].iloc[i]}
                for h in (1, 2, 3, 5):
                    d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(d)
    X = pd.DataFrame(rows)
    out = {}
    # drift per coin, per horizon on its own grid
    for h in (1, 2, 3, 5):
        g = X[X["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        X[f"e{h}"] = X[f"f{h}"] - X["coin"].map(drift)
    def summ(df, col):
        s = df[col].dropna()
        return pd.Series({"n": len(s), "mean%": 100*s.mean(), "t": s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan})
    # by sf bucket, in regime vs out, horizon-specific grids
    res = []
    for h in (1, 2, 3, 5):
        g = X[(X["pos"] % h == 0)].dropna(subset=["sf"])
        g = g.assign(b=pd.cut(g["sf"], [-np.inf, -2.5, -1.5, -0.75, 0, np.inf], labels=["<-2.5","-2.5..-1.5","-1.5..-.75","-.75..0",">0"]))
        for regv in (True, False):
            for b, gg in g[g["reg"] == regv].groupby("b", observed=True):
                s = summ(gg, f"e{h}")
                res.append({"h": h, "reg": regv, "bucket": b, **s.to_dict()})
    out["by_bucket"] = pd.DataFrame(res).round(3)
    # slope t in regime per horizon on negative sf
    sl = []
    for h in (1, 2, 3, 5):
        g = X[(X["pos"] % h == 0) & X["reg"]].dropna(subset=["sf", f"e{h}"])
        x = (-g["sf"]).clip(lower=0)
        r = stats.linregress(x, g[f"e{h}"])
        x2 = (-g["z"]).clip(lower=0) ** 2
        m = x2.notna()
        r2 = stats.linregress(x2[m], g[f"e{h}"][m])
        sl.append({"h": h, "n": len(g), "t_lin_sf": r.slope/r.stderr, "t_zsq": r2.slope/r2.stderr})
    out["slopes_regime"] = pd.DataFrame(sl).round(2)
    g = X[(X["pos"] % 3 == 0) & X["reg"] & (X["sf"] < 0)]
    out["h3_by_coin"] = g.groupby("coin").apply(lambda d: summ(d, "e3")).round(3)
    out["h3_by_window"] = g.groupby("w").apply(lambda d: summ(d, "e3")).round(3)
    g = g.assign(deep=g["sf"] < -1.5, lowclose=g["loc"] < 0.25)
    out["h3_deep_lowclose"] = g.groupby(["deep", "lowclose"]).apply(lambda d: summ(d, "e3")).round(3)
    return out
