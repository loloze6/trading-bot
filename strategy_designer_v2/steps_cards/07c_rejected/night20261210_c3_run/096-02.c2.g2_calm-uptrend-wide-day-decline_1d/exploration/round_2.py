import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 2, 3, 5, 10, 15]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(20, min_periods=20).std()
            width = ((b["high"] - b["low"]) / c) / sd
            zret = r / sd
            loc = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            reg = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            r20 = c / c.shift(20) - 1
            for h in H:
                last = -10**9
                for i in range(len(b) - h):
                    if np.isnan(width.iloc[i]) or np.isnan(loc.iloc[i]):
                        continue
                    if not (r.iloc[i] < 0 and loc.iloc[i] < 0.33):
                        continue
                    if i - last < h:
                        continue
                    last = i
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, reg=reg.iloc[i], width=width.iloc[i],
                                     z=zret.iloc[i], fr=fr, ex=fr - drift[(coin, h)],
                                     r20=r20.iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    df["short_ex"] = -df["ex"]
    df["short_tot"] = -df["fr"]
    out = {}

    def summ(g):
        n = len(g)
        m = g["short_ex"].mean()
        s = g["short_ex"].std()
        sl = stats.linregress(g["width"], g["short_ex"]) if n > 5 else None
        return pd.Series(dict(n=n, short_ex=m, t=m / (s / np.sqrt(n)) if n > 1 else np.nan,
                              short_tot=g["short_tot"].mean(),
                              slope_w=sl.slope if sl else np.nan,
                              t_slope=sl.slope / sl.stderr if sl else np.nan))

    main = df[df.reg.isin(["rising_calm", "rising_agitated", "choppy_calm", "falling_calm"])]
    out["event_downlow_by_reg_h"] = main.groupby(["reg", "h"]).apply(summ)
    rc = df[df.reg == "rising_calm"].copy()
    rc["wq"] = rc.groupby("h")["width"].transform(lambda x: pd.qcut(x, 3, labels=["narrow", "mid", "wide"]))
    out["rc_downlow_by_h_widthtercile"] = rc.groupby(["h", "wq"]).apply(summ)
    rc["zq"] = rc.groupby("h")["z"].transform(lambda x: pd.qcut(x, 3, labels=["deepest", "mid", "shallow"]))
    out["rc_downlow_by_h_falltercile"] = rc.groupby(["h", "zq"]).apply(summ)
    r3 = rc[rc.h == 3]
    out["rc_h3_by_coin"] = r3.groupby("coin").apply(summ)
    out["rc_h3_by_year"] = r3.groupby("year").apply(summ)
    r10 = rc[rc.h == 10]
    out["rc_h10_by_year"] = r10.groupby("year").apply(summ)
    rc["r20q"] = rc.groupby("h")["r20"].transform(lambda x: pd.qcut(x, 2, labels=["lowRun", "highRun"]))
    out["rc_by_h_prior20run"] = rc.groupby(["h", "r20q"]).apply(summ)
    return out
