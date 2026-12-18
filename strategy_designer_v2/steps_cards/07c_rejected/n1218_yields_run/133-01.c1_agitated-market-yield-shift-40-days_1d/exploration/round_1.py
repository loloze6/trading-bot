import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    # scale of 20-day yield change, pooled
    allch = []
    for c in bars:
        for w, b in bars[c].items():
            y = b["us_2y_yield"].astype(float)
            allch.append((y - y.shift(20)).abs().dropna())
    scale = pd.concat(allch).mean()
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            y = b["us_2y_yield"].astype(float)
            d20 = (y - y.shift(20)) / scale
            d5 = (y - y.shift(5)) / scale
            cl = b["close"].astype(float)
            for h in [5, 10, 20, 40]:
                for i in range(0, len(b) - h, h):
                    rows.append(dict(coin=c, win=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     z=d20.iloc[i], z5=d5.iloc[i], fc=b["forecast"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i], trend=b["regime_trend"].iloc[i],
                                     year=str(b["timestamp"].iloc[i])[:4],
                                     ret=cl.iloc[i + h] / cl.iloc[i] - 1))
    df = pd.DataFrame(rows).dropna(subset=["z", "ret"])
    df["ex"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")
    df["bet"] = -df["z"] * df["ex"]  # idea direction: positive if idea right

    def summ(g):
        s = g.groupby("day")["bet"].sum()
        t = s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), mean_bet=g["bet"].mean(),
                              t_day=t, corr=np.corrcoef(g["z"], g["ex"])[0, 1]))
    out = {}
    out["by_h"] = df.groupby("h").apply(summ)
    out["by_h_agit"] = df.groupby(["h", "agit"]).apply(summ)
    out["by_h_trend"] = df.groupby(["h", "trend"]).apply(summ)
    df["zside"] = np.where(df["z"] > 0, "yield_up", "yield_down")
    out["by_h_zside_meanex"] = df.groupby(["h", "zside"]).agg(n=("ex", "size"), mean_ex=("ex", "mean"),
                                                             mean_ret=("ret", "mean"), mean_z=("z", "mean"))
    df["zq"] = pd.qcut(df["z"], 5, labels=False, duplicates="drop")
    out["h20_40_quintile"] = df[df.h.isin([20, 40])].groupby(["h", "zq"]).agg(n=("ex", "size"), z=("z", "mean"),
                                                                            ex=("ex", "mean"), ret=("ret", "mean"))
    out["h40_by_year"] = df[df.h == 40].groupby("year").apply(summ)
    out["h20_by_coin"] = df[df.h == 20].groupby("coin").apply(summ)
    # short-horizon change
    df["bet5"] = -df["z5"] * df["ex"]
    out["z5_corr_by_h"] = df.groupby("h").apply(lambda g: pd.Series(dict(corr=np.corrcoef(g["z5"].fillna(0), g["ex"])[0, 1], mean_bet5=g["bet5"].mean())))
    out["scale"] = float(scale)
    return out
