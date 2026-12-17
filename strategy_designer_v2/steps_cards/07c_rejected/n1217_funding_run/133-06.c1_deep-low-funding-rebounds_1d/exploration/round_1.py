import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"].astype(float)
            f = d["funding_rate"].astype(float)
            mean90 = f.shift(1).rolling(90, min_periods=20).mean()
            gap = mean90 - f  # positive when funding below its average
            sd = gap.rolling(90, min_periods=20).std()
            z = gap / sd
            r1 = c.pct_change()
            n = len(d)
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, pos=i, ts=d.loc[i, "timestamp"],
                                     z=z.iloc[i], fund=f.iloc[i], r1=r1.iloc[i], fwd=fwd.iloc[i],
                                     fc=d.loc[i, "forecast"], trend=d.loc[i, "regime_trend"],
                                     agit=d.loc[i, "regime_agitation"]))
    R = pd.DataFrame(rows)
    drift = R.groupby(["coin", "h"])["fwd"].transform("mean")
    R["ex"] = R["fwd"] - drift
    R = R.dropna(subset=["z", "ex"])
    out = {}
    def summ(g):
        m = g["ex"].mean(); s = g["ex"].std(ddof=1); n = len(g)
        return pd.Series({"n": n, "mean_ex_%": 100 * m, "t": m / (s / np.sqrt(n)) if n > 2 else np.nan,
                          "share_up": (g["fwd"] > 0).mean()})
    R["zb"] = pd.cut(R["z"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["by_zbin_h"] = R.groupby(["h", "zb"], observed=True).apply(summ)
    # graded: correlation of z with excess per h
    cr = []
    for h, g in R.groupby("h"):
        rr, p = stats.spearmanr(g["z"], g["ex"])
        cr.append(dict(h=h, n=len(g), spearman=rr, p=p))
    out["corr_z_ex"] = pd.DataFrame(cr)
    hi = R[(R["z"] >= 2) & (R["h"] == 3)].copy()
    hi["down"] = np.where(hi["r1"] < 0, "down day", "up day")
    out["z>=2_h3_by_down"] = hi.groupby("down").apply(summ)
    out["z>=2_h3_by_trend"] = hi.groupby("trend").apply(summ)
    out["z>=2_h3_by_coin"] = hi.groupby("coin").apply(summ)
    out["z>=2_h3_by_window"] = hi.groupby("w").apply(summ)
    lo = R[(R["z"] <= -2)]
    out["z<=-2_by_h_trend"] = lo.groupby(["h", "trend"]).apply(summ)
    hi_all = R[R["z"] >= 2]
    out["z>=2_by_h_trend"] = hi_all.groupby(["h", "trend"]).apply(summ)
    # raw funding level sign
    R["fsign"] = np.sign(R["fund"])
    out["by_funding_sign_h"] = R.groupby(["h", "fsign"]).apply(summ)
    return out
