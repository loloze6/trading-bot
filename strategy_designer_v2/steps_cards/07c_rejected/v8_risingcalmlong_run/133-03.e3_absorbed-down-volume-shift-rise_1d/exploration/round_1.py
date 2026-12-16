import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in (1, 5, 10):
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rets.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rets) if rets else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            d = c.diff()
            upv = (v * (d > 0)).astype(float)
            dnv = (v * (d < 0)).astype(float)
            s10 = upv.rolling(10).sum() / v.rolling(10).sum()
            s20p = (upv.rolling(20).sum() / v.rolling(20).sum()).shift(10)
            chg = s10 - s20p
            lean10 = (upv.rolling(10).sum() - dnv.rolling(10).sum()) / v.rolling(10).sum()
            r10 = c / c.shift(10) - 1
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            for h in (1, 5, 10):
                idx = np.arange(0, len(df) - h, h)
                for i in idx:
                    if not rc.iloc[i] or np.isnan(chg.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, chg=chg.iloc[i], s10=s10.iloc[i],
                                     lean=lean10.iloc[i], r10=r10.iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     ex=fr - drift[(coin, h)], fr=fr))
    R = pd.DataFrame(rows)
    out = {}
    def qtab(var):
        res = []
        for h in (1, 5, 10):
            s = R[R.h == h].copy()
            s["q"] = pd.qcut(s[var], 5, labels=False, duplicates="drop")
            for q, g in s.groupby("q"):
                res.append(dict(h=h, q=q, n=len(g), mean_var=g[var].mean(),
                                mean_ex=g.ex.mean(), t=stats.ttest_1samp(g.ex, 0).statistic,
                                share_up=(g.fr > 0).mean()))
        return pd.DataFrame(res)
    out["chg quintiles (low = shift to down days)"] = qtab("chg")
    out["s10 level quintiles"] = qtab("s10")
    out["r10 quintiles"] = qtab("r10")
    reg = []
    for h in (1, 5, 10):
        s = R[R.h == h].dropna(subset=["chg", "r10", "ex"])
        X = np.column_stack([np.ones(len(s)), s.chg, s.r10])
        b, *_ = np.linalg.lstsq(X, s.ex.values, rcond=None)
        res = s.ex.values - X @ b
        cov = np.linalg.inv(X.T @ X) * (res @ res) / (len(s) - 3)
        reg.append(dict(h=h, n=len(s), b_chg=b[1], t_chg=b[1] / np.sqrt(cov[1, 1]),
                        b_r10=b[2], t_r10=b[2] / np.sqrt(cov[2, 2]),
                        corr_lean_ex=stats.pearsonr(s.lean, s.ex)[0]))
    out["multireg ex ~ chg + r10"] = pd.DataFrame(reg)
    pc = []
    for (coin), g in R[R.h == 5].groupby("coin"):
        if len(g) > 10:
            sl = stats.linregress(g.chg, g.ex)
            pc.append(dict(coin=coin, n=len(g), slope=sl.slope, t=sl.slope / sl.stderr,
                           mean_ex=g.ex.mean()))
    out["per coin h5 slope on chg"] = pd.DataFrame(pc)
    py = []
    for y, g in R[R.h == 5].groupby("year"):
        if len(g) > 10:
            sl = stats.linregress(g.chg, g.ex)
            py.append(dict(year=y, n=len(g), slope=sl.slope, t=sl.slope / sl.stderr, mean_ex=g.ex.mean()))
    out["per year h5 slope on chg"] = pd.DataFrame(py)
    return out
