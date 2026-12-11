import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10, 15]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(20, min_periods=20).std()
            width = ((b["high"] - b["low"]) / c) / sd
            loc = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in H:
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    if not rc.iloc[i] or np.isnan(width.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, width=width.iloc[i], loc=loc.iloc[i],
                                     dret=r.iloc[i], fr=fr, ex=fr - drift[(coin, h)],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    df["short_ex"] = -df["ex"]
    df["short_tot"] = -df["fr"]
    out = {}

    def summ(g):
        n = len(g)
        m = g["short_ex"].mean()
        s = g["short_ex"].std()
        return pd.Series(dict(n=n, short_ex=m, t=m / (s / np.sqrt(n)) if n > 1 else np.nan,
                              short_tot=g["short_tot"].mean()))

    df["wq"] = df.groupby("h")["width"].transform(lambda x: pd.qcut(x, 3, labels=["narrow", "mid", "wide"]))
    out["by_h_widthtercile"] = df.groupby(["h", "wq"]).apply(summ)
    df["down_low"] = (df["dret"] < 0) & (df["loc"] < 0.33)
    df["kind"] = np.where(df["dret"] < 0, np.where(df["loc"] < 0.33, "down_lowclose", "down_other"),
                          np.where(df["loc"] > 0.67, "up_highclose", "up_other"))
    out["by_h_kind"] = df.groupby(["h", "kind"]).apply(summ)
    dl = df[df["kind"] == "down_lowclose"].copy()
    dl["wq2"] = dl.groupby("h")["width"].transform(lambda x: pd.qcut(x, 2, labels=["lessWide", "wider"]))
    out["downlow_by_h_width"] = dl.groupby(["h", "wq2"]).apply(summ)
    # slope of short excess on width per h, all and down_low
    sl = []
    for h in H:
        for name, g in [("all", df[df.h == h]), ("down_low", dl[dl.h == h]), ("up", df[(df.h == h) & (df.dret > 0)])]:
            if len(g) > 5:
                res = stats.linregress(g["width"], g["short_ex"])
                sl.append(dict(h=h, grp=name, n=len(g), slope=res.slope, t=res.slope / res.stderr))
    out["slopes_shortex_on_width"] = pd.DataFrame(sl)
    d15 = df[df.h == 15]
    out["h15_by_coin"] = d15.groupby("coin").apply(summ)
    out["h15_by_year"] = d15.groupby("year").apply(summ)
    out["h5_by_kind_year"] = df[(df.h == 5) & (df.kind == "down_lowclose")].groupby("year").apply(summ)
    return out
