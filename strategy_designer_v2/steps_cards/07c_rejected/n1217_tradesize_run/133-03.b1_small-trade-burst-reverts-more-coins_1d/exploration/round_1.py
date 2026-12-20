import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c = b["close"].astype(float)
            tc = b["trade_count"].astype(float)
            vol = b["volume"].astype(float)
            size = vol / tc.replace(0, np.nan)
            ret1 = c.pct_change()
            sd = ret1.rolling(30).std().shift(1)
            cnt_ex = tc / tc.rolling(30).mean().shift(1) - 1
            size_ex = size / size.rolling(30).mean().shift(1) - 1
            n = len(b)
            for h in [1, 2, 5, 10]:
                fwd = c.shift(-h) / c - 1
                grid = np.arange(0, n, h)
                for i in grid:
                    if i + h >= n or pd.isna(sd.iloc[i]) or pd.isna(cnt_ex.iloc[i]) or pd.isna(size_ex.iloc[i]) or pd.isna(ret1.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, day=str(b["timestamp"].iloc[i])[:10],
                                     z=ret1.iloc[i] / sd.iloc[i], cnt=cnt_ex.iloc[i], sz=size_ex.iloc[i],
                                     fwd=fwd.iloc[i], fc=b["forecast"].iloc[i],
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - drift
    df["sgn"] = np.sign(df["z"])
    df["cont"] = df["ex"] * df["sgn"]  # positive = continuation of day's move

    def summ(g):
        if len(g) < 10: return pd.Series(dict(n=len(g), cont_mean=np.nan, t=np.nan))
        d = g.groupby("day")["cont"].sum()
        nd = len(d); m = g["cont"].mean()
        se = np.sqrt((d - d.mean()).pow(2).sum() * nd / (nd - 1)) / len(g) if nd > 1 else np.nan
        return pd.Series(dict(n=len(g), cont_mean=m, t=m / se if se else np.nan))

    df["burst"] = (df["cnt"] > 0) & (df["sz"] < 0)
    df["large"] = (df["sz"] > 0)
    df["sit"] = np.where(df["burst"], "smallburst", np.where(df["large"], "largesize", "other"))
    out = {}
    out["by_situation_h"] = df.groupby(["h", "sit"]).apply(summ)
    b = df[df.burst].copy()
    b["strength"] = b["cnt"] * (-b["sz"]) * b["z"].abs()
    b["q"] = b.groupby("h")["strength"].transform(lambda s: pd.qcut(s.rank(method="first"), 4, labels=False))
    out["burst_quartile_h"] = b.groupby(["h", "q"]).apply(summ)
    b2 = b[b.h == 2]
    out["burst_h2_side"] = b2.groupby("sgn").apply(summ)
    out["burst_h2_trend"] = b2.groupby("trend").apply(summ)
    out["burst_h2_ag"] = b2.groupby("ag").apply(summ)
    out["burst_h2_coin"] = b2.groupby("coin").apply(summ)
    l = df[df.large].copy()
    l["strength"] = l["sz"] * l["z"].abs()
    l["q"] = l.groupby("h")["strength"].transform(lambda s: pd.qcut(s.rank(method="first"), 4, labels=False))
    out["large_quartile_h"] = l.groupby(["h", "q"]).apply(summ)
    d2 = df[df.h == 2].copy()
    d2["zq"] = pd.qcut(d2["z"].abs().rank(method="first"), 4, labels=False)
    out["all_h2_absz_q_by_sit"] = d2.groupby(["sit", "zq"]).apply(summ)
    return out
