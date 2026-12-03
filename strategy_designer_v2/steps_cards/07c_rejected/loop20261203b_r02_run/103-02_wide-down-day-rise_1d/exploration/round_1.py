import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    horizons = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in horizons:
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rets.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = (np.mean(rets), np.std(rets, ddof=1)) if len(rets) > 1 else (np.nan, np.nan)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            rng = (df["high"] - df["low"]) / df["close"]
            prior = rng.shift(1).rolling(20).mean()
            ratio = rng / prior
            r1 = df["close"].pct_change()
            cc = df["regime_trend"].eq("choppy") & df["regime_agitation"].eq("calm")
            c = df["close"].values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            n = len(df)
            for h in horizons:
                for i in range(0, n - h, h):
                    if not cc.iloc[i] or np.isnan(ratio.iloc[i]) or np.isnan(r1.iloc[i]):
                        continue
                    m, s = drift[(coin, h)]
                    fr = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, window=w, year=yr[i], day=day[i], h=h,
                                     ratio=ratio.iloc[i], r1=r1.iloc[i], ex=fr - m, tot=fr, z=(fr - m) / s))
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        dd = g.groupby("day")["ex"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(g), ex_mean=g["ex"].mean(), tot_mean=g["tot"].mean(), z=g["z"].mean(), t=t))
    d["rq"] = d.groupby("h")["ratio"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    d["dir"] = np.where(d["r1"] < 0, "down", "up")
    out["by_h_ratioquintile"] = d.groupby(["h", "rq"]).apply(summ)
    out["by_h_dir_wide"] = d[d["ratio"] > 1].groupby(["h", "dir"]).apply(summ)
    out["by_h_dir_narrow"] = d[d["ratio"] <= 1].groupby(["h", "dir"]).apply(summ)
    d["r1q"] = d.groupby("h")["r1"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["by_h_r1quintile"] = d.groupby(["h", "r1q"]).apply(summ)
    d5 = d[d["h"] == 5]
    out["h5_wide_down_by_coin"] = d5[(d5["ratio"] > 1) & (d5["r1"] < 0)].groupby("coin").apply(summ)
    out["h5_wide_down_by_year"] = d5[(d5["ratio"] > 1) & (d5["r1"] < 0)].groupby("year").apply(summ)
    out["h5_all_by_coin"] = d5.groupby("coin").apply(summ)
    res = {}
    for h in horizons:
        g = d[d["h"] == h]
        sl = stats.linregress(g["ratio"], g["ex"])
        sl2 = stats.linregress(g["r1"], g["ex"])
        res[h] = dict(slope_ratio=sl.slope, t_ratio=sl.slope / sl.stderr, slope_r1=sl2.slope, t_r1=sl2.slope / sl2.stderr, n=len(g))
    out["slopes"] = pd.DataFrame(res).T
    return out
