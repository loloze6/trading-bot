import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [5, 10, 20]
    rows = []
    for coin, wins in bars.items():
        drift = {}
        sd = {}
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[h] = np.mean(rs); sd[h] = np.std(rs, ddof=1)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            g20 = c / c.shift(20) - 1
            hi30 = c.rolling(30).max(); lo30 = c.rolling(30).min()
            pos = (c - lo30) / (hi30 - lo30)
            n = len(df)
            for h in H:
                for i in range(0, n, h):
                    if i + h >= n:
                        continue
                    rows.append({"coin": coin, "win": w, "h": h,
                                 "day": str(pd.to_datetime(df["timestamp"].iloc[i]).date()),
                                 "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i],
                                 "g20": g20.iloc[i], "pos": pos.iloc[i], "fc": df["forecast"].iloc[i],
                                 "x": c.iloc[i + h] / c.iloc[i] - 1 - drift[h],
                                 "tot": c.iloc[i + h] / c.iloc[i] - 1,
                                 "s": (c.iloc[i + h] / c.iloc[i] - 1 - drift[h]) / sd[h]})
    d = pd.DataFrame(rows)
    ca = d[(d.trend == "choppy") & (d.agit == "agitated")].dropna(subset=["g20", "x"]).copy()
    def cl(g, col="x"):
        s = g.groupby("day")[col].sum()
        n = len(g)
        m = g[col].mean()
        se = np.sqrt((s - 0).pow(2).sum() - 0) / n if n else np.nan
        dev = g[col] - m
        s2 = dev.groupby(g["day"]).sum()
        se = np.sqrt((s2 ** 2).sum()) / n
        return pd.Series({"n": n, "days": g["day"].nunique(), "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan,
                          "tot%": 100 * g["tot"].mean(), "strength": g["s"].mean()})
    out = {}
    out["gain>0_by_h"] = ca[ca.g20 > 0].groupby("h").apply(cl)
    out["fc>0_by_h"] = ca[ca.fc > 0].groupby("h").apply(cl)
    out["gain<=0_by_h"] = ca[ca.g20 <= 0].groupby("h").apply(cl)
    for h in [10, 20]:
        g = ca[(ca.h == h) & (ca.g20 > 0)]
        out[f"gain>0_by_coin_h{h}"] = g.groupby("coin").apply(cl)
        out[f"gain>0_by_win_h{h}"] = g.groupby("win").apply(cl)
        out[f"gain>0_spearman_h{h}"] = pd.Series({"g20": stats.spearmanr(g.g20, g.x)[0],
                                                  "pos": stats.spearmanr(g.pos, g.x, nan_policy="omit")[0],
                                                  "g20xpos": stats.spearmanr(g.g20 * g.pos, g.x, nan_policy="omit")[0]})
        a = ca[ca.h == h].copy()
        a["g20t"] = pd.qcut(a.g20, 3, labels=["low", "mid", "high"])
        a["post"] = pd.qcut(a.pos, 3, labels=["low", "mid", "high"])
        out[f"g20_x_pos_mean%_h{h}"] = a.groupby(["g20t", "post"])["x"].mean().unstack() * 100
        out[f"g20_tercile_h{h}"] = a.groupby("g20t").apply(cl)
    return out
