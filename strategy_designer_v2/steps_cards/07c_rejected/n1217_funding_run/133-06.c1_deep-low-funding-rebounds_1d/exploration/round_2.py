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
            gap = mean90 - f
            z = gap / gap.rolling(90, min_periods=20).std()
            f7 = f.rolling(7, min_periods=5).mean()
            gap7 = mean90 - f7
            z7 = gap7 / gap7.rolling(90, min_periods=20).std()
            r1 = c.pct_change()
            r7 = c / c.shift(7) - 1
            n = len(d)
            for h in (3, 5):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=str(d.loc[i, "timestamp"])[:10],
                                     z=z.iloc[i], z7=z7.iloc[i], r1=r1.iloc[i], r7=r7.iloc[i],
                                     fwd=fwd.iloc[i], trend=d.loc[i, "regime_trend"],
                                     agit=d.loc[i, "regime_agitation"]))
    R = pd.DataFrame(rows)
    R["ex"] = R["fwd"] - R.groupby(["coin", "h"])["fwd"].transform("mean")
    R = R.dropna(subset=["z", "ex"])
    def summ(g):
        n = len(g); m = g["ex"].mean()
        dd = (g["ex"] - 0).groupby(g["day"]).sum()
        nd = len(dd)
        tcl = dd.mean() / (dd.std(ddof=1) / np.sqrt(nd)) if nd > 2 else np.nan
        return pd.Series({"n": n, "days": nd, "mean_ex_%": 100 * m, "t_day": tcl,
                          "share_up": (g["fwd"] > 0).mean()})
    out = {}
    hiF = R[R["z"] <= -2]  # funding far ABOVE its average
    out["fundHigh_by_h_trend_agit"] = hiF.groupby(["h", "trend", "agit"]).apply(summ)
    ch = R[(R["trend"] == "choppy")]
    out["choppy_fundHigh_h3_by_coin"] = ch[(ch["z"] <= -2) & (ch["h"] == 3)].groupby("coin").apply(summ)
    out["choppy_fundHigh_h3_by_w"] = ch[(ch["z"] <= -2) & (ch["h"] == 3)].groupby("w").apply(summ)
    ch = ch.copy(); ch["zb"] = pd.cut(ch["z"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["choppy_by_zbin_h"] = ch.groupby(["h", "zb"], observed=True).apply(summ)
    cr = []
    for (h, tr), g in R.groupby(["h", "trend"]):
        for col in ("z", "z7"):
            gg = g.dropna(subset=[col])
            rr, p = stats.spearmanr(gg[col], gg["ex"])
            cr.append(dict(h=h, trend=tr, var=col, n=len(gg), spearman=rr, p=p))
    out["spearman_by_trend"] = pd.DataFrame(cr)
    R7 = R.dropna(subset=["z7"]).copy()
    R7["zb7"] = pd.cut(R7["z7"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["z7_bins_h"] = R7.groupby(["h", "zb7"], observed=True).apply(summ)
    lowF = R[R["z"] >= 1].copy()
    lowF["dd"] = pd.cut(lowF["r1"], [-np.inf, -0.05, -0.02, 0, np.inf])
    out["fundLow_z>=1_by_dayret_h"] = lowF.groupby(["h", "dd"], observed=True).apply(summ)
    hiF2 = R[R["z"] <= -1].copy()
    hiF2["up7"] = pd.cut(hiF2["r7"], [-np.inf, 0, 0.1, np.inf])
    out["fundHigh_z<=-1_by_7dret_h"] = hiF2.groupby(["h", "up7"], observed=True).apply(summ)
    return out
