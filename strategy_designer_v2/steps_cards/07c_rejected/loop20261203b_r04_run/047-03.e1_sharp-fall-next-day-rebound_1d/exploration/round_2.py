import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l).rolling(30, min_periods=20).mean()
            move = (c - c.shift(1)) / rng
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            zr = r / sd30
            ts = pd.to_datetime(b["timestamp"])
            for H in (1, 2, 3):
                fwd = c.shift(-H) / c - 1
                idx = np.arange(0, len(b), H)
                d = pd.DataFrame({"coin": coin, "w": w, "H": H, "move": move.iloc[idx].values,
                                  "zr": zr.iloc[idx].values,
                                  "fc": b["forecast"].astype(float).iloc[idx].values,
                                  "fwd": fwd.iloc[idx].values,
                                  "fa": ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).iloc[idx].values,
                                  "year": ts.iloc[idx].dt.year.values,
                                  "day": ts.iloc[idx].dt.floor("D").values})
                rows.append(d)
    D = pd.concat(rows).dropna(subset=["fwd", "move"])
    D["ex"] = D["fwd"] - D.groupby(["coin", "H"])["fwd"].transform("mean")
    def summ(g):
        n = len(g); m = g["ex"].mean()
        dd = g.groupby("day")["ex"].apply(lambda x: (x - m).sum())
        G = len(dd)
        se = np.sqrt((dd ** 2).sum() * G / max(G - 1, 1)) / n if G > 1 else np.nan
        return pd.Series({"n": n, "days": G, "mean_ex_%": 100 * m, "t_day": m / se if se else np.nan,
                          "mean_tot_%": 100 * g["fwd"].mean()})
    FA = D[D["fa"]]
    out = {}
    mid = FA[FA["move"] <= -0.5]
    out["FA fall>=0.5rng by H, day-t"] = mid.groupby("H").apply(summ).round(3)
    out["FA fall>=0.5rng by coin H1"] = mid[mid["H"] == 1].groupby("coin").apply(summ).round(3)
    out["FA fall>=0.5rng by year H1"] = mid[mid["H"] == 1].groupby("year").apply(summ).round(3)
    out["FA fall>=0.5rng by window H2"] = mid[mid["H"] == 2].groupby("w").apply(summ).round(3)
    F1 = FA[FA["H"] == 1].copy()
    F1["fcb"] = pd.cut(F1["fc"], [-0.01, 0.001, 2, 10, 20.01])
    out["FA H1 by forecast bucket"] = F1.groupby("fcb").apply(summ).round(3)
    out["FA H1 forecast>=10: move dist"] = F1[F1["fc"] >= 10]["move"].describe().round(3)
    F1["zb"] = pd.cut(F1["zr"], [-99, -2, -1, -0.5, 0, 0.5, 1, 2, 99])
    out["FA H1 by return z (30d sd)"] = F1.groupby("zb").apply(summ).round(3)
    dn = FA[(FA["move"] < 0)]
    out["FA downdays slope ex on fall (H1,2,3)"] = dn.groupby("H").apply(
        lambda g: pd.Series(dict(zip(["slope", "int", "r", "p", "se"], stats.linregress(-g["move"], g["ex"]))))).round(4)
    return out
