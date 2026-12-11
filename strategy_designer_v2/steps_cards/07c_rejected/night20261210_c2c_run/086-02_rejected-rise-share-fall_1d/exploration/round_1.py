import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10]
    drift = {}
    usual = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            o, hi, lo, c = df["open"].values, df["high"].values, df["low"].values, df["close"].values
            n = len(df)
            rng = pd.Series(hi - lo)
            atr = (rng / pd.Series(c)).rolling(20, min_periods=10).mean().values
            rise = hi - o
            gb = np.where(rise > 0, np.clip((hi - c) / np.where(rise > 0, rise, 1), 0, 1), 0.0)
            ushadow = (hi - np.maximum(o, c)) / c / atr
            riseatr = rise / c / atr
            ret1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            reg = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, yr=yr[i], h=h, reg=bool(reg.iloc[i]),
                                     gb=gb[i], us=ushadow[i], ra=riseatr[i], r1=ret1[i],
                                     fwd=c[i + h] / c[i] - 1, ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     day=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    out = {}
    def tab(sub, key):
        g = sub.groupby(key)["ex"]
        return pd.DataFrame({"n": g.size(), "mean_ex%": g.mean() * 100,
                             "t": g.mean() / (g.std() / np.sqrt(g.size()))})
    R = d[d.reg & (d.gb > 0)].copy()
    for h in H:
        s = R[R.h == h].copy()
        s["q"] = pd.qcut(s.gb.rank(method="first"), 4, labels=False)
        out[f"gb_quart_h{h}"] = tab(s, "q")
    for h in [1, 3, 5, 10]:
        s = R[R.h == h].dropna(subset=["us"]).copy()
        s["q"] = pd.qcut(s.us.rank(method="first"), 4, labels=False)
        out[f"ushadow_quart_h{h}"] = tab(s, "q")
    # all regimes, upper shadow slope on 3d
    res = []
    for h in H:
        for name, sub in [("FA", d[d.reg]), ("other", d[~d.reg])]:
            s = sub[sub.h == h].dropna(subset=["us", "ex"])
            if len(s) > 10:
                r = stats.linregress(s.us, s.ex)
                res.append(dict(h=h, grp=name, n=len(s), slope=r.slope, t=r.slope / r.stderr,
                                mean_ex=s.ex.mean() * 100))
    out["ushadow_slope_FA_vs_other"] = pd.DataFrame(res)
    s3 = R[R.h == 3]
    out["gb_h3_by_coin"] = tab(s3, "coin")
    out["gb_h3_by_year"] = tab(s3, "yr")
    # prior day return conditioning in FA, h3
    s = d[d.reg & (d.h == 3)].dropna(subset=["r1"]).copy()
    s["q"] = pd.qcut(s.r1.rank(method="first"), 4, labels=False)
    out["FA_h3_by_r1_quart"] = tab(s, "q")
    out["FA_mean_ex_by_h"] = d[d.reg].groupby("h")["ex"].agg(["size", "mean"])
    return out
